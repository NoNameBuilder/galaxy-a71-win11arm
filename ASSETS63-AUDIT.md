# ASSETS63 audit — disk + out/ assets snapshot #63 (report only)

Lane ASSETS63. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets63/` (removed at end, verified absent).
Logs: `logs/phase-assets63-*.log`. Harness: `scripts/test-assets63.py`.

Sources read: `ASSETS62-AUDIT.md` (DF 8503005184 start ->
8503967744 end, margin +1061085184 start / +1062047744 end,
HEAD 1012d921 at its snapshots, parent 7d50c677,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
PUSH146 absent then, PUSH145 PRESENT then),
`TMPIMAGE55-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8500531200),
`STATUS59-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane — not landed at snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets63-snapshot.log`, rc0, scratch
`tmp/phase-assets63/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets63-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets63-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:03:07+02:00 start,
2026-12-12T04:03:10+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS62; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets63-snapshot.log`):
DF_FREE 8500813824

Arithmetic: 8500813824-8503005184=-2191360
Arithmetic: 8500813824-8503967744=-3153920
Arithmetic: 8500813824-8508985344=-8171520
Arithmetic: 8500813824-8504598528=-3784704
Arithmetic: 8500813824-8500531200=282624
Arithmetic: 8500813824-8503881728=-3067904
Arithmetic: 8500813824-8511963136=-11149312
Arithmetic: 8500813824-8506040320=-5226496
Arithmetic: 8500813824-7441920000=1058893824
Arithmetic: 8499716096-8500813824=-1097728
Arithmetic: 8499716096-7441920000=1057796096
Arithmetic: 8499716096-8503005184=-3289088
Arithmetic: 8499716096-8503967744=-4251648
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS63 now (start snapshot) | 8500813824 | — |
| ASSETS62 start baseline | 8503005184 | -2191360 |
| ASSETS62 end baseline | 8503967744 | -3153920 |
| ASSETS61 start baseline | 8508985344 | -8171520 |
| ASSETS61 end baseline | 8504598528 | -3784704 |
| TMPIMAGE55 probe baseline | 8500531200 | +282624 |
| TMPIMAGE54 probe baseline | 8503881728 | -3067904 |
| TMPIMAGE53 probe baseline | 8511963136 | -11149312 |
| STATUS57 start baseline | 8506040320 | -5226496 |
| Build gate | 7441920000 | +1058893824 margin now |

Gate verdict: live free 8500813824 B ≥ 7441920000 B build gate — PASS,
margin +1058893824 B. Vs ASSETS62 start 8503005184: -2191360 B
(margin +1061085184 at its start); vs ASSETS62 end 8503967744:
-3153920 B (margin +1062047744 at its end); vs ASSETS61 start
8508985344: -8171520 B (margin +1067065344 at its start); vs
ASSETS61 end 8504598528: -3784704 B (margin +1062678528 at its end);
vs TMPIMAGE55 probe 8500531200: +282624 B (margin +1058611200 at its probe);
vs TMPIMAGE54 probe 8503881728: -3067904 B (margin +1061961728 at its probe);
vs TMPIMAGE53 probe 8511963136: -11149312 B (margin +1070043136 at its probe);
vs STATUS57 start 8506040320: -5226496 B.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8500813824 -> 8499716096 -1097728 B, still PASS
margin +1057796096 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets63-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS62 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS62 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS62 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE55/STATUS59 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS62).

Live names at start snapshot (exact, `logs/phase-assets63-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS62/TMPIMAGE55. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets63-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS62 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE55,
now (2026-12-12T04:03+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE55/ASSETS62, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE55 probe 16.416/17.920/16.420h remaining;
at ASSETS62 start 16.425/17.929/16.429h remaining;
at this lane start 16.392/17.896/16.395h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE55 sibling (this lane — present at start+end):
`TMPIMAGE55-AUDIT.md` PRESENT at start+end snapshots (18706 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8500531200 margin +1058611200,
hours 16.416/17.920/16.420 at its probe.

STATUS59 sibling (this lane — absent at start+end):
`STATUS59-AUDIT.md` ABSENT at start snapshot /
`STATUS59-AUDIT.md` ABSENT at end snapshot.
Tokens carried: sibling absence at snapshots (volatile, may land
during/after this lane); no DF/HEAD tokens carried from STATUS59.

TMPIMAGE54 sibling:
`TMPIMAGE54-AUDIT.md` PRESENT at start+end snapshots (17747 B).
Tokens from TMPIMAGE54: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8503881728 margin +1061961728.

STATUS58 sibling:
`STATUS58-AUDIT.md` PRESENT at start+end snapshots (50418 B).

`ASSETS62-AUDIT.md` PRESENT at start+end snapshots (14788 B).
`PUSH147-AUDIT.md` PRESENT at start+end snapshots (3831 B).
`PUSH146-AUDIT.md` PRESENT at start+end snapshots (3718 B).
`PUSH145-AUDIT.md` PRESENT at start+end snapshots (3941 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: live HEAD 8ae011a4 PUSH146 (token 8ae011a4,
  verified as parent at snapshots; ASSETS62 recorded HEAD 1012d9218b5cd65384d8b5bf00e735eff4133cba at its snapshots, parent 7d50c6777875c35514fdb660418dac860ac672c1).
- Recorded start snapshot (`logs/phase-assets63-snapshot.log`):
  HEAD_SHORT 81c31db, token 81c31db, HEAD_FULL
  `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (token 81c31db6),
  parent
  `8ae011a4b8514125334b00d241b5fa0be702be27` (token 8ae011a4),
  grandparent
  `1012d9218b5cd65384d8b5bf00e735eff4133cba` (token 1012d921),
  subject
  `work: push146 record, status57, release48, health77, assets60, tmpimage48`.
- Recorded end snapshot (`logs/phase-assets63-snapshot-end.log`):
  HEAD_SHORT 81c31db, token 81c31db, HEAD_FULL
  `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (token 81c31db6),
  parent
  `8ae011a4b8514125334b00d241b5fa0be702be27` (token 8ae011a4),
  grandparent
  `1012d9218b5cd65384d8b5bf00e735eff4133cba` (token 1012d921),
  subject
  `work: push146 record, status57, release48, health77, assets60, tmpimage48`.
  HEAD unchanged between start and end snapshots (81c31db both).
- HEAD actual: 81c31db at start snapshot and 81c31db at end snapshot —
  start full 81c31db69e1547977e41dd4fb9ef935fbd3b32f3 verified above;
  end full 81c31db69e1547977e41dd4fb9ef935fbd3b32f3 verified above;
  briefed token 8ae011a4 verified as parent (token 8ae011a4,
  HEADshort-as-found token 81c31db);
  tokens 81c31db69e1547977e41dd4fb9ef935fbd3b32f3, 81c31db, 81c31db6,
  8ae011a4b8514125334b00d241b5fa0be702be27, 8ae011a4 carried;
  `PUSH147-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 81c31db);
  `PUSH146-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE55-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS59-AUDIT.md` ABSENT at start snapshot /
  `STATUS59-AUDIT.md` ABSENT at end snapshot.
- PUSH147 may land note: HEAD unchanged during snapshots (81c31db both);
  PUSH147 may land note — a PUSH147 bundle recording PUSH146 (3718 B
  PRESENT) landed as HEAD 81c31db69e1547977e41dd4fb9ef935fbd3b32f3
  (parent 8ae011a4b8514125334b00d241b5fa0be702be27 verified) before this
  lane snapshots; a PUSH148 bundle may land during/after this lane and
  advance HEAD beyond 81c31db. Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (81c31db, 8ae011a4, 1012d921 + full forms).
  PUSH146 may land note carried for continuity (PUSH146 audit PRESENT,
  committed at parent 8ae011a4).
  PUSH145 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets63.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8500813824`, ASSETS62 start
8503005184 delta -2191360 + arithmetic 8500813824-8503005184=-2191360,
ASSETS62 end 8503967744 delta -3153920 + arithmetic
8500813824-8503967744=-3153920,
gate 7441920000 + margin 1058893824 + arithmetic
8500813824-7441920000=1058893824 + PASS, end DF 8499716096 delta
-1097728 + arithmetic 8499716096-8500813824=-1097728 + end margin
1057796096 + arithmetic 8499716096-7441920000=1057796096,
TMPIMAGE55 probe 8500531200 delta +282624 + margin 1058611200 + arithmetic 8500813824-8500531200=282624,
STATUS57 start 8506040320 + arithmetic 8500813824-8506040320=-5226496,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 81c31db69e1547977e41dd4fb9ef935fbd3b32f3 full
HEAD token + 81c31db token + 81c31db6 token +
8ae011a4b8514125334b00d241b5fa0be702be27 full parent token + 8ae011a4 token +
1012d921 token +
PUSH147 may land note + PUSH146 may land note + PUSH145 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE55-AUDIT.md` PRESENT token,
`STATUS59-AUDIT.md` ABSENT token,
`TMPIMAGE54-AUDIT.md` PRESENT token,
`ASSETS62-AUDIT.md` PRESENT token,
`PUSH147-AUDIT.md` PRESENT token,
`PUSH146-AUDIT.md` PRESENT token,
`PUSH145-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.416/17.920/16.420 +
16.425/17.929/16.429 + 16.392/17.896/16.395,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE55/STATUS59/
PUSH146/PUSH147 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets63-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets63/seed-audit.md`, df
  token flipped `DF_FREE 8500813824`->`DF_FREE 8500813825`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets63-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets63-harness-postclean.log`), seed FAIL
  (`logs/phase-assets63-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets63-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets63.py`,
`logs/phase-assets63-*.log`.
