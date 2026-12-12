# ASSETS65 audit — disk + out/ assets snapshot #65 (report only)

Lane ASSETS65. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets65/` (removed at end, verified absent).
Logs: `logs/phase-assets65-*.log`. Harness: `scripts/test-assets65.py`.

Sources read: `ASSETS64-AUDIT.md` (DF 8485138432 start ->
8452988928 end, margin +1043218432 start / +1011068928 end,
HEAD f729b9ca at its snapshots, parent 81c31db6,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
PUSH148 absent then, PUSH147 PRESENT then),
`TMPIMAGE57-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8487600128),
`STATUS60-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane — not landed at snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets65-snapshot.log`, rc0, scratch
`tmp/phase-assets65/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets65-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets65-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:06:17+02:00 start,
2026-12-12T04:06:28+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS64; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets65-snapshot.log`):
DF_FREE 8477016064

Arithmetic: 8477016064-8485138432=-8122368
Arithmetic: 8477016064-8452988928=24027136
Arithmetic: 8477016064-8500813824=-23797760
Arithmetic: 8477016064-8499716096=-22700032
Arithmetic: 8477016064-8503005184=-25989120
Arithmetic: 8477016064-8503967744=-26951680
Arithmetic: 8477016064-8495206400=-18190336
Arithmetic: 8477016064-8487600128=-10584064
Arithmetic: 8477016064-8500531200=-23515136
Arithmetic: 8477016064-8508985344=-31969280
Arithmetic: 8477016064-8504598528=-27582464
Arithmetic: 8477016064-8503881728=-26865664
Arithmetic: 8477016064-8511963136=-34947072
Arithmetic: 8477016064-8506040320=-29024256
Arithmetic: 8477016064-7441920000=1035096064
Arithmetic: 8476454912-8477016064=-561152
Arithmetic: 8476454912-7441920000=1034534912
Arithmetic: 8476454912-8485138432=-8683520
Arithmetic: 8476454912-8452988928=23465984
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS65 now (start snapshot) | 8477016064 | — |
| ASSETS64 start baseline | 8485138432 | -8122368 |
| ASSETS64 end baseline | 8452988928 | 24027136 |
| ASSETS63 start baseline | 8500813824 | -23797760 |
| ASSETS63 end baseline | 8499716096 | -22700032 |
| ASSETS62 start baseline | 8503005184 | -25989120 |
| ASSETS62 end baseline | 8503967744 | -26951680 |
| TMPIMAGE57 probe baseline | 8487600128 | -10584064 |
| TMPIMAGE56 probe baseline | 8495206400 | -18190336 |
| TMPIMAGE55 probe baseline | 8500531200 | -23515136 |
| ASSETS61 start baseline | 8508985344 | -31969280 |
| ASSETS61 end baseline | 8504598528 | -27582464 |
| TMPIMAGE54 probe baseline | 8503881728 | -26865664 |
| TMPIMAGE53 probe baseline | 8511963136 | -34947072 |
| STATUS57 start baseline | 8506040320 | -29024256 |
| Build gate | 7441920000 | +1035096064 margin now |

Gate verdict: live free 8477016064 B ≥ 7441920000 B build gate — PASS,
margin +1035096064 B. Vs ASSETS64 start 8485138432: -8122368 B
(margin +1043218432 at its start); vs ASSETS64 end 8452988928:
24027136 B (margin +1011068928 at its end); vs ASSETS63 start
8500813824: -23797760 B (margin +1058893824 at its start); vs
ASSETS63 end 8499716096: -22700032 B (margin +1057796096 at its end);
vs ASSETS62 start 8503005184: -25989120 B (margin +1061085184 at its start); vs
ASSETS62 end 8503967744: -26951680 B (margin +1062047744 at its end);
vs TMPIMAGE57 probe 8487600128: -10584064 B (margin +1045680128 at its probe);
vs TMPIMAGE56 probe 8495206400: -18190336 B (margin +1053286400 at its probe);
vs TMPIMAGE55 probe 8500531200: -23515136 B (margin +1058611200 at its probe);
vs ASSETS61 start 8508985344: -31969280 B (margin +1067065344 at its start); vs
ASSETS61 end 8504598528: -27582464 B (margin +1062678528 at its end);
vs TMPIMAGE54 probe 8503881728: -26865664 B (margin +1061961728 at its probe);
vs TMPIMAGE53 probe 8511963136: -34947072 B (margin +1070043136 at its probe);
vs STATUS57 start 8506040320: -29024256 B.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8477016064 -> 8476454912 -561152 B, still PASS
margin +1034534912 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS63-64 dip series noted — 64 start/end dip then partial recovery
here vs 64 end (+24027136), single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets65-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS64 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS64 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS64 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE57/STATUS60 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS64).

Live names at start snapshot (exact, `logs/phase-assets65-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS64/TMPIMAGE57. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets65-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS64 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE57,
now (2026-12-12T04:06+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE57/ASSETS64, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE57 probe 16.358/17.863/16.362h remaining;
at TMPIMAGE56 probe 16.381/17.886/16.385h remaining;
at ASSETS64 start 16.360/17.864/16.364h remaining;
at this lane start 16.339/17.843/16.343h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE57 sibling (this lane — present at start+end):
`TMPIMAGE57-AUDIT.md` PRESENT at start+end snapshots (18646 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8487600128 margin +1045680128,
hours 16.358/17.863/16.362 at its probe.

STATUS60 sibling (this lane — absent at start+end):
`STATUS60-AUDIT.md` ABSENT at start snapshot /
`STATUS60-AUDIT.md` ABSENT at end snapshot.
Tokens carried: sibling absence at snapshots (volatile, may land
during/after this lane); no DF/HEAD tokens carried from STATUS60.

TMPIMAGE56 sibling:
`TMPIMAGE56-AUDIT.md` PRESENT at start+end snapshots (18795 B).
Tokens from TMPIMAGE56: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8495206400 margin +1053286400.

STATUS59 sibling:
`STATUS59-AUDIT.md` PRESENT at start+end snapshots (53066 B).

`ASSETS64-AUDIT.md` PRESENT at start+end snapshots (15761 B).
`PUSH148-AUDIT.md` PRESENT at start+end snapshots (4046 B).
`PUSH147-AUDIT.md` PRESENT at start+end snapshots (3831 B).
`PUSH149-AUDIT.md` ABSENT at start+end snapshots.
`PUSH146-AUDIT.md` PRESENT at start+end snapshots (3718 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS64 HEAD f729b9ca PUSH148 (token f729b9ca,
  verified as HEAD at snapshots; ASSETS64 recorded HEAD f729b9ca40d202533dd0dbd9f7f6de445833b8fd at its snapshots, parent 81c31db69e1547977e41dd4fb9ef935fbd3b32f3).
- Recorded start snapshot (`logs/phase-assets65-snapshot.log`):
  HEAD_SHORT f729b9c, token f729b9c, HEAD_FULL
  `f729b9ca40d202533dd0dbd9f7f6de445833b8fd` (token f729b9ca),
  parent
  `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (token 81c31db6),
  grandparent
  `8ae011a4b8514125334b00d241b5fa0be702be27` (token 8ae011a4),
  subject
  `work: push147 record, status58, release49, health78 release49fail noted, assets61, tmpimage49`.
- Recorded end snapshot (`logs/phase-assets65-snapshot-end.log`):
  HEAD_SHORT f729b9c, token f729b9c, HEAD_FULL
  `f729b9ca40d202533dd0dbd9f7f6de445833b8fd` (token f729b9ca),
  parent
  `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (token 81c31db6),
  grandparent
  `8ae011a4b8514125334b00d241b5fa0be702be27` (token 8ae011a4),
  subject
  `work: push147 record, status58, release49, health78 release49fail noted, assets61, tmpimage49`.
  HEAD unchanged between start and end snapshots (f729b9c both).
- HEAD actual: f729b9c at start snapshot and f729b9c at end snapshot —
  start full f729b9ca40d202533dd0dbd9f7f6de445833b8fd verified above;
  end full f729b9ca40d202533dd0dbd9f7f6de445833b8fd verified above;
  briefed token f729b9ca verified as HEAD (token f729b9ca,
  HEADshort-as-found token f729b9c);
  tokens f729b9ca40d202533dd0dbd9f7f6de445833b8fd, f729b9c, f729b9ca,
  81c31db69e1547977e41dd4fb9ef935fbd3b32f3, 81c31db6,
  8ae011a4b8514125334b00d241b5fa0be702be27, 8ae011a4 carried;
  `PUSH148-AUDIT.md` PRESENT at start+end snapshots (not yet committed at HEAD f729b9c);
  `PUSH147-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD f729b9c);
  `PUSH149-AUDIT.md` ABSENT at start+end snapshots (not yet landed);
  `PUSH146-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE57-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS60-AUDIT.md` ABSENT at start snapshot /
  `STATUS60-AUDIT.md` ABSENT at end snapshot.
- PUSH149 may land note: HEAD unchanged during snapshots (f729b9c both);
  PUSH149 may land note — a PUSH148 audit (4046 B PRESENT, uncommitted at
  snapshots) may land as a PUSH148 bundle during/after this lane and
  advance HEAD beyond f729b9c; a PUSH149 bundle may land thereafter.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (f729b9c, 81c31db6, 8ae011a4 + full forms).
  PUSH148 may land note carried for continuity (PUSH148 audit PRESENT,
  uncommitted at HEAD f729b9c).
  PUSH147 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets65.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8477016064`, ASSETS64 start
8485138432 delta -8122368 + arithmetic 8477016064-8485138432=-8122368,
ASSETS64 end 8452988928 delta 24027136 + arithmetic
8477016064-8452988928=24027136,
gate 7441920000 + margin 1035096064 + arithmetic
8477016064-7441920000=1035096064 + PASS, end DF 8476454912 delta
-561152 + arithmetic 8476454912-8477016064=-561152 + end margin
1034534912 + arithmetic 8476454912-7441920000=1034534912,
TMPIMAGE57 probe 8487600128 delta -10584064 + margin 1045680128 + arithmetic 8477016064-8487600128=-10584064,
TMPIMAGE56 probe 8495206400 + arithmetic 8477016064-8495206400=-18190336,
STATUS57 start 8506040320 + arithmetic 8477016064-8506040320=-29024256,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, f729b9ca40d202533dd0dbd9f7f6de445833b8fd full
HEAD token + f729b9c token + f729b9ca token +
81c31db69e1547977e41dd4fb9ef935fbd3b32f3 full parent token + 81c31db6 token +
8ae011a4 token +
PUSH149 may land note + PUSH148 may land note + PUSH147 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE57-AUDIT.md` PRESENT token,
`STATUS60-AUDIT.md` ABSENT token,
`TMPIMAGE56-AUDIT.md` PRESENT token,
`STATUS59-AUDIT.md` PRESENT token,
`ASSETS64-AUDIT.md` PRESENT token,
`PUSH148-AUDIT.md` PRESENT token,
`PUSH149-AUDIT.md` ABSENT token,
`PUSH147-AUDIT.md` PRESENT token,
`PUSH146-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.381/17.886/16.385 +
16.360/17.864/16.364 + 16.358/17.863/16.362 + 16.339/17.843/16.343,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE57/STATUS60/
PUSH148/PUSH149 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets65-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets65/seed-audit.md`, df
  token flipped `DF_FREE 8477016064`->`DF_FREE 8477016065`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets65-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets65-harness-postclean.log`), seed FAIL
  (`logs/phase-assets65-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets65-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets65.py`,
`logs/phase-assets65-*.log`.
