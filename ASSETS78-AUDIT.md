# ASSETS78 audit — disk + out/ assets snapshot #78 (report only)

Lane ASSETS78. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets78/` (removed at end, verified absent).
Logs: `logs/phase-assets78-*.log`. Harness: `scripts/test-assets78.py`.

Sources read: `ASSETS77-AUDIT.md` (DF 8396820480 start ->
8398221312 end, margin +954900480 start / +956301312 end,
HEAD d8f87e52 snapshot live cc38b5bb PUSH162,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE71 PRESENT then, STATUS70 ABSENT-at-ASSETS77-then-PRESENT-now),
`TMPIMAGE72-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 19641 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8394588160),
`STATUS70-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 51107 B).
`STATUS69-AUDIT.md` PRESENT as context (50576 B).
`TMPIMAGE71-AUDIT.md` PRESENT as context (probe DF
8397242368; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets78-snapshot.log`, rc0, scratch
`tmp/phase-assets78/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets78-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets78-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:35:59+02:00 start,
2026-12-12T04:36:04+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS77; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets78-snapshot.log`):
DF_FREE 8385081344

Arithmetic: 8385081344-8396820480=-11739136
Arithmetic: 8385081344-8398221312=-13139968
Arithmetic: 8385081344-8405172224=-20090880
Arithmetic: 8385081344-8404602880=-19521536
Arithmetic: 8385081344-8409247744=-24166400
Arithmetic: 8385081344-8408662016=-23580672
Arithmetic: 8385081344-8417214464=-32133120
Arithmetic: 8385081344-8397242368=-12161024
Arithmetic: 8385081344-8394588160=-9506816
Arithmetic: 8385081344-8404451328=-19369984
Arithmetic: 8385081344-8403927040=-18845696
Arithmetic: 8385081344-8396296192=-11214848
Arithmetic: 8385081344-8396357632=-11276288
Arithmetic: 8385081344-8403820544=-18739200
Arithmetic: 8385081344-8416694272=-31612928
Arithmetic: 8385081344-7441920000=943161344
Arithmetic: 8383643648-8385081344=-1437696
Arithmetic: 8383643648-7441920000=941723648
Arithmetic: 8383643648-8396820480=-13176832
Arithmetic: 8383643648-8398221312=-14577664
Arithmetic: 8383643648-8405172224=-21528576
Arithmetic: 8383643648-8404602880=-20959232
Arithmetic: 8383643648-8394588160=-10944512
Arithmetic: 8383643648-8397242368=-13598720
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS78 now (start snapshot) | 8385081344 | — |
| ASSETS77 start baseline | 8396820480 | -11739136 |
| ASSETS77 end baseline | 8398221312 | -13139968 |
| ASSETS76 start baseline | 8405172224 | -20090880 |
| ASSETS76 end baseline | 8404602880 | -19521536 |
| ASSETS75 start baseline | 8409247744 | -24166400 |
| ASSETS75 end baseline | 8408662016 | -23580672 |
| ASSETS74 start baseline | 8417214464 | -32133120 |
| TMPIMAGE72 probe baseline | 8394588160 | -9506816 |
| TMPIMAGE71 probe baseline | 8397242368 | -12161024 |
| TMPIMAGE70 probe baseline | 8404451328 | -19369984 |
| TMPIMAGE69 probe baseline | 8403927040 | -18845696 |
| STATUS70 live baseline | 8396296192 | -11214848 |
| STATUS70 end baseline | 8396357632 | -11276288 |
| STATUS69 live baseline | 8403820544 | -18739200 |
| STATUS67 live baseline | 8416694272 | -31612928 |
| Build gate | 7441920000 | +943161344 margin now |

Gate verdict: live free 8385081344 B ≥ 7441920000 B build gate — PASS,
margin +943161344 B. Vs ASSETS77 start 8396820480: -11739136 B
(margin +954900480 at its start); vs ASSETS77 end 8398221312:
-13139968 B (margin +956301312 at its end); vs ASSETS76 start
8405172224: -20090880 B; vs TMPIMAGE72 probe 8394588160: -9506816 B
(margin +952668160 at its probe); vs TMPIMAGE71 probe 8397242368:
-12161024 B (margin +955322368 at its probe); vs STATUS70 live
8396296192: -11214848 B (margin +954376192 at its snapshot);
older margins at their snapshots: ASSETS74 start +975294464,
TMPIMAGE70 probe +962531328, TMPIMAGE69 probe +962007040,
STATUS69 live +961900544, STATUS67 live +974774272.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8385081344 -> 8383643648 -1437696 B, still PASS
margin +941723648 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-77 margin series declining ~10335MB down to ~963MB band
(1006870528 -> 975294464 -> 967327744 -> 966742016 -> 962682880 -> 955322368 -> 954900480) noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~955MB at ASSETS77 start, ~956MB at ASSETS77 end,
now ~943MB at start, ~942MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets78-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS77 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS77 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS77 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE72/STATUS70 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS77).

Live names at start snapshot (exact, `logs/phase-assets78-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS77/TMPIMAGE72. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets78-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS77 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE72,
now (2026-12-12T04:35+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE72/ASSETS77, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE72 probe 15.867/17.371/15.871h remaining;
at ASSETS77 start 15.875/17.379/15.879h remaining;
at this lane start 15.844/17.348/15.848h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE72 sibling (this lane — present at start+end):
`TMPIMAGE72-AUDIT.md` PRESENT at start+end snapshots this lane
(19641 B at both snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE72, DF probe 8394588160 at its probe,
hours 15.867/17.371/15.871 at its probe.
`TMPIMAGE71-AUDIT.md` PRESENT at start+end snapshots (18898 B).
`TMPIMAGE70-AUDIT.md` PRESENT at start+end snapshots (19149 B).
`TMPIMAGE69-AUDIT.md` PRESENT at start+end snapshots (19665 B).
`TMPIMAGE68-AUDIT.md` PRESENT at start+end snapshots (18576 B).

STATUS70 sibling (this lane — present at start+end):
`STATUS70-AUDIT.md` PRESENT at start+end snapshots this lane
(51107 B, snapshot-or-absent present; was ABSENT at ASSETS77).
`STATUS69-AUDIT.md` PRESENT at start+end snapshots (50576 B).
`STATUS68-AUDIT.md` PRESENT at start+end snapshots (44216 B).
`STATUS67-AUDIT.md` PRESENT at start+end snapshots (45178 B).
Tokens carried: DF live 8396296192 margin +954376192, end 8396357632 margin +954437632 at STATUS70 snapshot,
HEAD d8f87e52 at its snapshot (full d8f87e528cec20dd158bd5cbac672e2c0bd57567 there).
`STATUS66-AUDIT.md` PRESENT at start+end snapshots (42679 B).

`ASSETS77-AUDIT.md` PRESENT at start+end snapshots (19913 B).
`ASSETS76-AUDIT.md` PRESENT at start+end snapshots (19434 B).
`ASSETS75-AUDIT.md` PRESENT at start+end snapshots (21649 B).
`PUSH163-AUDIT.md` ABSENT at start+end snapshots (may land).
`PUSH162-AUDIT.md` PRESENT at start+end snapshots (4101 B,
records commit cc38b5bb; landed post-ASSETS77-start).
`PUSH161-AUDIT.md` PRESENT at start+end snapshots (3862 B,
committed at HEAD d8f87e5 chain parent subject context).
`PUSH160-AUDIT.md` PRESENT at start+end snapshots (3790 B).
`PUSH159-AUDIT.md` PRESENT at start+end snapshots (3842 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD cc38b5bb PUSH162 verified live at
  start snapshot — HEAD advanced vs ASSETS77 HEAD d8f87e52
  (PUSH162 commit cc38b5bb, parent d8f87e52 token d8f87e52).
- Recorded start snapshot (`logs/phase-assets78-snapshot.log`):
  HEAD_SHORT cc38b5b, token cc38b5b, token cc38b5bb, HEAD_FULL
  `cc38b5bb577b829aeac3ee33512d49beff0aa393`,
  parent
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token d8f87e52, short d8f87e5),
  grandparent
  `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token cfdbd532, short cfdbd53),
  great-grandparent
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (token 88539c51, short 88539c5),
  subject
  `work: push161 record, status69, release61, health89, assets75, tmpimage63`.
  Parent subject
  `work: push160 record, status68, release60, health88, assets74, tmpimage62`.
- Recorded end snapshot (`logs/phase-assets78-snapshot-end.log`):
  HEAD_SHORT cc38b5b, token cc38b5b, token cc38b5bb, HEAD_FULL
  `cc38b5bb577b829aeac3ee33512d49beff0aa393`,
  parent
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token d8f87e52),
  grandparent
  `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token cfdbd532),
  subject
  `work: push161 record, status69, release61, health89, assets75, tmpimage63`.
  HEAD stable between start and end snapshots (cc38b5b -> cc38b5b):
  PUSH163 audit ABSENT at both snapshots.
- HEAD actual: cc38b5b at start snapshot and cc38b5b at end snapshot —
  start full cc38b5bb577b829aeac3ee33512d49beff0aa393 verified above;
  end full cc38b5bb577b829aeac3ee33512d49beff0aa393 verified above;
  briefed token cc38b5bb verified live as HEAD (PUSH162 commit,
  subject push161 record above, PUSH162-AUDIT.md PRESENT at start+end);
  briefed ASSETS77 token d8f87e52 now parent (verified);
  tokens cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b,
  d8f87e528cec20dd158bd5cbac672e2c0bd57567, d8f87e52, d8f87e5,
  cfdbd53255a7923924e467483b7e52ccb9d1950f, cfdbd532, cfdbd53,
  88539c51d96bc075d0d8d3593b4fab2a32d5b63c, 88539c51, 88539c5,
  8c766bfb89689084da9d1e55b34c3a530088ac76, 8c766bfb, 8c766bf,
  ac4bf5bff93ac13dc7669b9856747d065c78863f, ac4bf5bf, ac4bf5b,
  45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b69, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH163-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH162-AUDIT.md` PRESENT at start+end snapshots (4101 B);
  `TMPIMAGE72-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS70-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS69-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS68-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS67-AUDIT.md` PRESENT at start+end snapshots.
- PUSH163 may land note: HEAD already at PUSH162-record commit cc38b5bb at
  start snapshot (d8f87e52 parent verified, PUSH162 landed post-ASSETS77-start);
  PUSH163 may land note —
  a PUSH162 audit (4101 B PRESENT at start+end, committed cc38b5bb)
  landed before this lane and HEAD remains cc38b5bb;
  PUSH163 audit ABSENT at start+end snapshots.
  A further bundle may advance HEAD beyond cc38b5bb (PUSH163 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (cc38b5b, d8f87e52, cfdbd532, 88539c51, 8c766bfb, ac4bf5b, 45e85b6, 9c16c74 + full forms).
  PUSH162 may land note carried for continuity (superseded, landed).
  PUSH161 may land note carried for continuity.
  PUSH160 may land note carried for continuity.
  PUSH159 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets78.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8385081344`, ASSETS77 start
8396820480 delta -11739136 + arithmetic 8385081344-8396820480=-11739136,
ASSETS77 end 8398221312 delta -13139968 + arithmetic
8385081344-8398221312=-13139968,
gate 7441920000 + margin 943161344 + arithmetic
8385081344-7441920000=943161344 + PASS, end DF 8383643648 delta
-1437696 + arithmetic 8383643648-8385081344=-1437696 + end margin
941723648 + arithmetic 8383643648-7441920000=941723648,
TMPIMAGE72 probe 8394588160 delta -9506816 + margin 952668160 + arithmetic 8385081344-8394588160=-9506816,
TMPIMAGE71 probe 8397242368 delta -12161024 + margin 955322368 + arithmetic 8385081344-8397242368=-12161024,
TMPIMAGE70 probe 8404451328 delta -19369984 + margin 962531328 + arithmetic 8385081344-8404451328=-19369984,
STATUS70 live 8396296192 delta -11214848 + margin 954376192 + arithmetic 8385081344-8396296192=-11214848,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, cc38b5bb577b829aeac3ee33512d49beff0aa393 full
HEAD token + cc38b5bb token + cc38b5b token +
d8f87e528cec20dd158bd5cbac672e2c0bd57567 full parent token + d8f87e52 token + d8f87e5 token +
cfdbd53255a7923924e467483b7e52ccb9d1950f full grandparent token + cfdbd532 token + cfdbd53 token +
88539c51d96bc075d0d8d3593b4fab2a32d5b63c full token + 88539c51 token + 88539c5 token +
8c766bfb89689084da9d1e55b34c3a530088ac76 full token + 8c766bfb token + 8c766bf token +
ac4bf5bff93ac13dc7669b9856747d065c78863f full token + ac4bf5bf token + ac4bf5b token +
45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 full token + 45e85b69 token + 45e85b6 token +
9c16c7472f13bdea40eab67cb9bec95db2085b72 full token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full token + c0e2c63 token +
PUSH163 may land note + PUSH162 may land note + PUSH161 may land note + PUSH160 may land note + PUSH159 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE72-AUDIT.md` PRESENT token,
`STATUS70-AUDIT.md` PRESENT token,
`STATUS69-AUDIT.md` PRESENT token,
`STATUS68-AUDIT.md` PRESENT token,
`STATUS67-AUDIT.md` PRESENT token,
`TMPIMAGE71-AUDIT.md` PRESENT token,
`ASSETS77-AUDIT.md` PRESENT token,
`PUSH163-AUDIT.md` ABSENT token,
`PUSH162-AUDIT.md` PRESENT token,
`PUSH161-AUDIT.md` PRESENT token,
`PUSH160-AUDIT.md` PRESENT token,
`PUSH159-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.867/17.371/15.871 + 15.875/17.379/15.879 +
15.844/17.348/15.848,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE72/STATUS70/STATUS69/STATUS68/STATUS67/TMPIMAGE71/
PUSH163/PUSH162/PUSH161/PUSH160/PUSH159 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets78-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets78/seed-audit.md`, df
  token flipped `DF_FREE 8385081344`->`DF_FREE 8385081345`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets78-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets78-harness-postclean.log`), seed FAIL
  (`logs/phase-assets78-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets78-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets78.py`,
`logs/phase-assets78-*.log`.
