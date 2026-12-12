# ASSETS62 audit — disk + out/ assets snapshot #62 (report only)

Lane ASSETS62. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets62/` (removed at end, verified absent).
Logs: `logs/phase-assets62-*.log`. Harness: `scripts/test-assets62.py`.

Sources read: `ASSETS61-AUDIT.md` (DF 8508985344 start ->
8504598528 end, margin +1067065344 start / +1062678528 end,
HEAD 7d50c677 at its end snapshot, parent 4b9aa4e6,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
PUSH145 absent then, PUSH144 PRESENT then),
`TMPIMAGE54-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8503881728),
`STATUS58-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane — not landed at snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets62-snapshot.log`, rc0, scratch
`tmp/phase-assets62/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets62-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets62-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:01:06+02:00 start,
2026-12-12T04:01:10+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS61; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets62-snapshot.log`):
DF_FREE 8503005184

Arithmetic: 8503005184-8508985344=-5980160
Arithmetic: 8503005184-8504598528=-1593344
Arithmetic: 8503005184-8511623168=-8617984
Arithmetic: 8503005184-8510844928=-7839744
Arithmetic: 8503005184-8503881728=-876544
Arithmetic: 8503005184-8511963136=-8957952
Arithmetic: 8503005184-8513777664=-10772480
Arithmetic: 8503005184-8518135808=-15130624
Arithmetic: 8503005184-8506040320=-3035136
Arithmetic: 8503005184-7441920000=1061085184
Arithmetic: 8503967744-8503005184=962560
Arithmetic: 8503967744-7441920000=1062047744
Arithmetic: 8503967744-8508985344=-5017600
Arithmetic: 8503967744-8504598528=-630784
Arithmetic: 8503967744-8511623168=-7655424
Arithmetic: 8503967744-8510844928=-6877184
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS62 now (start snapshot) | 8503005184 | — |
| ASSETS61 start baseline | 8508985344 | -5980160 |
| ASSETS61 end baseline | 8504598528 | -1593344 |
| ASSETS60 start baseline | 8511623168 | -8617984 |
| ASSETS60 end baseline | 8510844928 | -7839744 |
| TMPIMAGE54 probe baseline | 8503881728 | -876544 |
| TMPIMAGE53 probe baseline | 8511963136 | -8957952 |
| TMPIMAGE52 probe baseline | 8513777664 | -10772480 |
| TMPIMAGE51 probe baseline | 8518135808 | -15130624 |
| STATUS57 start baseline | 8506040320 | -3035136 |
| Build gate | 7441920000 | +1061085184 margin now |

Gate verdict: live free 8503005184 B ≥ 7441920000 B build gate — PASS,
margin +1061085184 B. Vs ASSETS61 start 8508985344: -5980160 B
(margin +1067065344 at its start); vs ASSETS61 end 8504598528:
-1593344 B (margin +1062678528 at its end); vs ASSETS60 start
8511623168: -8617984 B (margin +1069703168 at its start); vs
ASSETS60 end 8510844928: -7839744 B (margin +1068924928 at its end);
vs TMPIMAGE54 probe 8503881728: -876544 B (margin +1061961728 at its probe);
vs TMPIMAGE53 probe 8511963136: -8957952 B (margin +1070043136 at its probe);
vs TMPIMAGE52 probe 8513777664: -10772480 B (margin +1071857664 at its probe);
vs TMPIMAGE51 probe 8518135808: -15130624 B (margin +1076215808 at its probe);
vs STATUS57 start 8506040320: -3035136 B.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8503005184 -> 8503967744 +962560 B, still PASS
margin +1062047744 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets62-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS61 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS61 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS61 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE54/STATUS58 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS61).

Live names at start snapshot (exact, `logs/phase-assets62-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS61/TMPIMAGE54. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets62-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS61 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE54,
now (2026-12-12T04:01+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE54/ASSETS61, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE54 probe 16.445/17.949/16.449h remaining;
at TMPIMAGE53 probe 16.474/17.978/16.478h remaining;
at this lane start 16.425/17.929/16.429h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE54 sibling (this lane — present at start+end):
`TMPIMAGE54-AUDIT.md` PRESENT at start+end snapshots (17747 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8503881728 margin +1061961728,
hours 16.445/17.949/16.449 at its probe.

STATUS58 sibling (this lane — absent at start+end):
`STATUS58-AUDIT.md` ABSENT at start snapshot /
`STATUS58-AUDIT.md` ABSENT at end snapshot.
Tokens carried: sibling absence at snapshots (volatile, may land
during/after this lane); no DF/HEAD tokens carried from STATUS58.

TMPIMAGE53 sibling:
`TMPIMAGE53-AUDIT.md` PRESENT at start+end snapshots (18335 B).
Tokens from TMPIMAGE53: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8511963136 margin +1070043136.

STATUS57 sibling:
`STATUS57-AUDIT.md` PRESENT at start+end snapshots (48149 B).

`ASSETS61-AUDIT.md` PRESENT at start+end snapshots (14675 B).
`PUSH146-AUDIT.md` ABSENT at start+end snapshots.
`PUSH145-AUDIT.md` PRESENT at start+end snapshots (3941 B).
`PUSH144-AUDIT.md` PRESENT at start+end snapshots.

## 4. Git HEAD (read-only)

- Lane-start briefed token: live HEAD 1012d92 PUSH145 (token 1012d92,
  verified; ASSETS61 recorded HEAD 7d50c677 at its end, parent 4b9aa4e6).
- Recorded start snapshot (`logs/phase-assets62-snapshot.log`):
  HEAD_SHORT 1012d92, token 1012d92, HEAD_FULL
  `1012d9218b5cd65384d8b5bf00e735eff4133cba` (token 1012d921),
  parent
  `7d50c6777875c35514fdb660418dac860ac672c1` (token 7d50c677),
  grandparent
  `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (token 4b9aa4e6),
  subject
  `work: push144 record, status55, release46, health76 clean, assets56/57`.
- Recorded end snapshot (`logs/phase-assets62-snapshot-end.log`):
  HEAD_SHORT 1012d92, token 1012d92, HEAD_FULL
  `1012d9218b5cd65384d8b5bf00e735eff4133cba` (token 1012d921),
  parent
  `7d50c6777875c35514fdb660418dac860ac672c1` (token 7d50c677),
  grandparent
  `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (token 4b9aa4e6),
  subject
  `work: push144 record, status55, release46, health76 clean, assets56/57`.
  HEAD unchanged between start and end snapshots (1012d92 both).
- HEAD actual: 1012d92 at start snapshot and 1012d92 at end snapshot —
  start full 1012d9218b5cd65384d8b5bf00e735eff4133cba verified above;
  end full 1012d9218b5cd65384d8b5bf00e735eff4133cba verified above;
  briefed token 1012d92 is HEAD at start+end (token 1012d92,
  HEADshort-as-found token 1012d92);
  tokens 1012d9218b5cd65384d8b5bf00e735eff4133cba, 1012d92, 1012d921 carried;
  `PUSH146-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH145-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE54-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS58-AUDIT.md` ABSENT at start snapshot /
  `STATUS58-AUDIT.md` ABSENT at end snapshot.
- PUSH146 may land note: HEAD unchanged during snapshots (1012d92 both);
  PUSH146 may land note — a PUSH146 bundle recording PUSH145 (3941 B
  PRESENT) may land during/after this lane and advance HEAD beyond
  1012d92. Live HEAD is printed snapshot-only by the harness, not
  hard-asserted (volatile under concurrent push lanes). Tokens carried
  above (1012d92, 1012d921, 7d50c677, 4b9aa4e6 + full forms).
  PUSH145 may land note carried for continuity (PUSH145 audit PRESENT,
  committed at HEAD 1012d92).
  PUSH144 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets62.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8503005184`, ASSETS61 start
8508985344 delta -5980160 + arithmetic 8503005184-8508985344=-5980160,
ASSETS61 end 8504598528 delta -1593344 + arithmetic
8503005184-8504598528=-1593344,
gate 7441920000 + margin 1061085184 + arithmetic
8503005184-7441920000=1061085184 + PASS, end DF 8503967744 delta
+962560 + arithmetic 8503967744-8503005184=962560 + end margin
1062047744 + arithmetic 8503967744-7441920000=1062047744,
TMPIMAGE54 probe 8503881728 delta -876544 + margin 1061961728 + arithmetic 8503005184-8503881728=-876544,
TMPIMAGE53 probe 8511963136 delta -8957952 + margin 1070043136,
STATUS57 start 8506040320 + arithmetic 8503005184-8506040320=-3035136,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 1012d9218b5cd65384d8b5bf00e735eff4133cba full
HEAD token + 1012d92 token + 1012d921 token +
7d50c6777875c35514fdb660418dac860ac672c1 full parent token +
7d50c677 token + 4b9aa4e6 token +
PUSH146 may land note + PUSH145 may land note + PUSH144 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE54-AUDIT.md` PRESENT token,
`STATUS58-AUDIT.md` ABSENT token,
`TMPIMAGE53-AUDIT.md` PRESENT token,
`ASSETS61-AUDIT.md` PRESENT token,
`PUSH146-AUDIT.md` ABSENT token,
`PUSH145-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.445/17.949/16.449 +
16.474/17.978/16.478 + 16.425/17.929/16.429,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE54/STATUS58/
PUSH145/PUSH146 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets62-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets62/seed-audit.md`, df
  token flipped `DF_FREE 8503005184`->`DF_FREE 8503005185`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets62-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets62-harness-postclean.log`), seed FAIL
  (`logs/phase-assets62-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets62-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets62.py`,
`logs/phase-assets62-*.log`.
