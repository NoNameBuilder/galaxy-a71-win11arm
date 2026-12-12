# ASSETS61 audit — disk + out/ assets snapshot #61 (report only)

Lane ASSETS61. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets61/` (removed at end, verified absent).
Logs: `logs/phase-assets61-*.log`. Harness: `scripts/test-assets61.py`.

Sources read: `ASSETS60-AUDIT.md` (DF 8511623168 start / 8510844928 end,
margin +1069703168 start / +1068924928 end,
HEAD 4b9aa4e6 at its end snapshot, parent a1ac6c99,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD, PUSH144 absent then,
PUSH143 PRESENT then; its live was 7d50c67 PUSH144 per brief),
`TMPIMAGE53-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8511963136),
`STATUS57-AUDIT.md` sibling snapshot-or-absent (ABSENT at start snapshot,
PRESENT at end snapshot this lane — volatile, landed during lane;
its start DF_FREE 8506040320, HEAD 7d50c67).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets61-snapshot.log`, rc0, scratch
`tmp/phase-assets61/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets61-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets61-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:59:09+02:00 start,
2026-12-12T03:59:49+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS60; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets61-snapshot.log`):
DF_FREE 8508985344

Arithmetic: 8508985344-8511623168=-2637824
Arithmetic: 8508985344-8510844928=-1859584
Arithmetic: 8508985344-8511963136=-2977792
Arithmetic: 8508985344-8513777664=-4792320
Arithmetic: 8508985344-8518135808=-9150464
Arithmetic: 8508985344-8516841472=-7856128
Arithmetic: 8508985344-8519208960=-10223616
Arithmetic: 8508985344-8506040320=2945024
Arithmetic: 8508985344-7441920000=1067065344
Arithmetic: 8504598528-8508985344=-4386816
Arithmetic: 8504598528-7441920000=1062678528
Arithmetic: 8504598528-8511623168=-7024640
Arithmetic: 8504598528-8510844928=-6246400
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS61 now (start snapshot) | 8508985344 | — |
| ASSETS60 start baseline | 8511623168 | -2637824 |
| ASSETS60 end baseline | 8510844928 | -1859584 |
| TMPIMAGE53 probe baseline | 8511963136 | -2977792 |
| TMPIMAGE52 probe baseline | 8513777664 | -4792320 |
| TMPIMAGE51 probe baseline | 8518135808 | -9150464 |
| ASSETS59 start baseline | 8516841472 | -7856128 |
| ASSETS59 end baseline | 8519208960 | -10223616 |
| STATUS57 start baseline | 8506040320 | +2945024 |
| Build gate | 7441920000 | +1067065344 margin now |

Gate verdict: live free 8508985344 B ≥ 7441920000 B build gate — PASS,
margin +1067065344 B. Vs ASSETS60 start 8511623168: -2637824 B
(margin +1069703168 at its start); vs ASSETS60 end 8510844928:
-1859584 B (margin +1068924928 at its end); vs TMPIMAGE53 probe
8511963136: -2977792 B (margin +1070043136 at its probe); vs
TMPIMAGE52 probe 8513777664: -4792320 B (margin +1071857664 at its probe);
vs TMPIMAGE51 probe 8518135808: -9150464 B (margin +1076215808 at its probe);
vs ASSETS59 start 8516841472: -7856128 B (margin +1074921472 at its start);
vs ASSETS59 end 8519208960: -10223616 B (margin +1077288960 at its end);
vs STATUS57 start 8506040320: +2945024 B.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8508985344 -> 8504598528 -4386816 B, still PASS
margin +1062678528 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets61-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS60 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS60 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS60 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE53/STATUS57 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS60).

Live names at start snapshot (exact, `logs/phase-assets61-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS60/TMPIMAGE53. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets61-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS60 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE53,
now (2026-12-12T03:59+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE53/ASSETS60, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE53 probe 16.474/17.978/16.478h remaining;
at TMPIMAGE52 probe 16.506/18.010/16.510h remaining;
at this lane start 16.458/17.962/16.462h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE53 sibling (this lane — present at start+end):
`TMPIMAGE53-AUDIT.md` PRESENT at start+end snapshots (18335 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8511963136 margin +1070043136,
hours 16.474/17.978/16.478 at its probe.

STATUS57 sibling (this lane — absent at start, present at end):
`STATUS57-AUDIT.md` ABSENT at start snapshot /
`STATUS57-AUDIT.md` PRESENT at end snapshot (48149 B stat).
Tokens carried: HEAD 7d50c67 at its freeze (carried below),
its start DF_FREE 8506040320.

TMPIMAGE52 sibling:
`TMPIMAGE52-AUDIT.md` PRESENT at start+end snapshots (18255 B).
Tokens from TMPIMAGE52: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8513777664 margin +1071857664.

STATUS56 sibling:
`STATUS56-AUDIT.md` PRESENT at start+end snapshots (48536 B).

`ASSETS60-AUDIT.md` PRESENT at start+end snapshots (14947 B).
`PUSH145-AUDIT.md` ABSENT at start+end snapshots.
`PUSH144-AUDIT.md` PRESENT at start+end snapshots (3899 B).
`PUSH143-AUDIT.md` PRESENT at start+end snapshots (3824 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: live HEAD 7d50c67 PUSH144 (token 7d50c67,
  verified; ASSETS60 recorded HEAD 4b9aa4e6 at its end, parent a1ac6c99).
- Recorded start snapshot (`logs/phase-assets61-snapshot.log`):
  HEAD_SHORT 7d50c67, token 7d50c67, HEAD_FULL
  `7d50c6777875c35514fdb660418dac860ac672c1` (token 7d50c677),
  parent
  `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (token 4b9aa4e6),
  grandparent
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  subject
  `work: push143 record, status54, release45, health74/75, phoneready6 current`.
- Recorded end snapshot (`logs/phase-assets61-snapshot-end.log`):
  HEAD_SHORT 7d50c67, token 7d50c67, HEAD_FULL
  `7d50c6777875c35514fdb660418dac860ac672c1` (token 7d50c677),
  parent
  `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (token 4b9aa4e6),
  grandparent
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  subject
  `work: push143 record, status54, release45, health74/75, phoneready6 current`.
  HEAD unchanged between start and end snapshots (7d50c67 both).
- HEAD actual: 7d50c67 at start snapshot and 7d50c67 at end snapshot —
  start full 7d50c6777875c35514fdb660418dac860ac672c1 verified above;
  end full 7d50c6777875c35514fdb660418dac860ac672c1 verified above;
  briefed token 7d50c67 is HEAD at start+end (token 7d50c67,
  HEADshort-as-found token 7d50c67);
  tokens 7d50c6777875c35514fdb660418dac860ac672c1, 7d50c67, 7d50c677 carried;
  `PUSH145-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH144-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE53-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS57-AUDIT.md` ABSENT at start snapshot /
  `STATUS57-AUDIT.md` PRESENT at end snapshot.
- PUSH145 may land note: HEAD unchanged during snapshots (7d50c67 both);
  PUSH145 may land note — a PUSH145 bundle recording PUSH144 (3899 B
  PRESENT) may land during/after this lane and advance HEAD beyond
  7d50c67. Live HEAD is printed snapshot-only by the harness, not
  hard-asserted (volatile under concurrent push lanes). Tokens carried
  above (7d50c67, 7d50c677, 4b9aa4e6, a1ac6c99 + full forms).
  PUSH144 may land note carried for continuity (PUSH144 audit PRESENT,
  committed at HEAD 7d50c67).
  PUSH143 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets61.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8508985344`, ASSETS60 start
8511623168 delta -2637824 + arithmetic 8508985344-8511623168=-2637824,
ASSETS60 end 8510844928 delta -1859584 + arithmetic
8508985344-8510844928=-1859584,
gate 7441920000 + margin 1067065344 + arithmetic
8508985344-7441920000=1067065344 + PASS, end DF 8504598528 delta
-4386816 + arithmetic 8504598528-8508985344=-4386816 + end margin
1062678528 + arithmetic 8504598528-7441920000=1062678528,
TMPIMAGE53 probe 8511963136 delta -2977792 + margin 1070043136,
TMPIMAGE52 probe 8513777664 delta -4792320 + margin 1071857664,
STATUS57 start 8506040320 + arithmetic 8508985344-8506040320=2945024,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 7d50c6777875c35514fdb660418dac860ac672c1 full
HEAD token + 7d50c67 token + 7d50c677 token +
4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 full parent token +
4b9aa4e6 token + a1ac6c99 token +
PUSH145 may land note + PUSH144 may land note + PUSH143 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE53-AUDIT.md` PRESENT token,
`STATUS57-AUDIT.md` PRESENT token + `STATUS57-AUDIT.md` ABSENT token,
`TMPIMAGE52-AUDIT.md` PRESENT token,
`ASSETS60-AUDIT.md` PRESENT token,
`PUSH145-AUDIT.md` ABSENT token,
`PUSH144-AUDIT.md` PRESENT token,
`PUSH143-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.474/17.978/16.478 +
16.506/18.010/16.510 + 16.458/17.962/16.462,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE53/STATUS57/
PUSH144/PUSH145 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets61-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets61/seed-audit.md`, df
  token flipped `DF_FREE 8508985344`->`DF_FREE 8508985345`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets61-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets61-harness-postclean.log`), seed FAIL
  (`logs/phase-assets61-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets61-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets61.py`,
`logs/phase-assets61-*.log`.
