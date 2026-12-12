# ASSETS45 audit — disk + out/ assets snapshot #45 (report only)

Lane ASSETS45. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets45/` (removed at end, verified absent).
Logs: `logs/phase-assets45-*.log`. Harness: `scripts/test-assets45.py`.

Sources read: `ASSETS44-AUDIT.md` (DF 9015201792→9014599680,
margin +1573281792 start / +1572679680 end, HEAD ff56483 PUSH129
pending at its snapshot, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE34-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 18442 B; HOLD crossings TODAY
2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B, stale-0,
probe DF_FREE_LIVE 9014657024 at 2026-12-12T03:14:10+02:00),
`STATUS45-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 39467 B; live DF 9012002816 at
its snapshot 2026-12-12T03:16:04+02:00, HEAD db1a2cbd at its freeze).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets45-snapshot.log`, rc0, scratch
`tmp/phase-assets45/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets45-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets45-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:18:02+02:00 start,
2026-12-12T03:18:05+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS44; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets45-snapshot.log`):
DF_FREE 9004843008

Arithmetic: 9004843008-9015201792=-10358784
Arithmetic: 9004843008-9014599680=-9756672
Arithmetic: 9004843008-9014657024=-9814016
Arithmetic: 9004843008-9017929728=-13086720
Arithmetic: 9004843008-9012002816=-7159808
Arithmetic: 9004843008-9020731392=-15888384
Arithmetic: 9004843008-9020936192=-16093184
Arithmetic: 9004843008-9020645376=-15802368
Arithmetic: 9004843008-9029259264=-24416256
Arithmetic: 9004843008-9022808064=-17965056
Arithmetic: 9004843008-9022689280=-17846272
Arithmetic: 9004843008-9031389184=-26546176
Arithmetic: 9004843008-9055846400=-51003392
Arithmetic: 9004843008-7441920000=1562923008
Arithmetic: 9005064192-9004843008=221184
Arithmetic: 9005064192-9015201792=-10137600
Arithmetic: 9005064192-9014657024=-9592832
Arithmetic: 9005064192-7441920000=1563144192
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS45 now (start snapshot) | 9004843008 | — |
| ASSETS44 start baseline | 9015201792 | -10358784 |
| ASSETS44 end baseline | 9014599680 | -9756672 |
| TMPIMAGE34 probe baseline | 9014657024 | -9814016 |
| TMPIMAGE33 probe baseline | 9017929728 | -13086720 |
| STATUS45 live baseline | 9012002816 | -7159808 |
| ASSETS43 start baseline | 9020731392 | -15888384 |
| ASSETS43 end baseline | 9020936192 | -16093184 |
| TMPIMAGE32 probe baseline | 9020645376 | -15802368 |
| TMPIMAGE31 probe baseline | 9029259264 | -24416256 |
| STATUS44 live baseline | 9022808064 | -17965056 |
| STATUS44 end baseline | 9022689280 | -17846272 |
| ASSETS42 start baseline | 9031389184 | -26546176 |
| ASSETS38 start baseline | 9055846400 | -51003392 |
| Build gate | 7441920000 | +1562923008 margin now |

Gate verdict: live free 9004843008 B ≥ 7441920000 B build gate — PASS,
margin +1562923008 B. Vs ASSETS44 start 9015201792: -10358784 B
(margin +1573281792 at its start); vs ASSETS44 end 9014599680:
-9756672 B (margin +1572679680 at its end); vs TMPIMAGE34 probe
9014657024: -9814016 B (margin +1572737024 at its probe); vs
TMPIMAGE33 probe 9017929728: -13086720 B (margin +1576009728 at its
probe); vs STATUS45 live 9012002816: -7159808 B (margin +1570082816
at its snapshot); vs ASSETS43 start 9020731392: -15888384 B
(margin +1578811392 at its start); vs TMPIMAGE32 probe 9020645376:
-15802368 B (margin +1578725376 at its probe); vs STATUS44 live
9022808064: -17965056 B (margin +1580888064 at its snapshot); vs
ASSETS42 start 9031389184: -26546176 B (margin +1589469184 at its
start); vs ASSETS38 start 9055846400: -51003392 B (margin
+1613926400 at its start).

Volatile note: start free is below ASSETS44 start 9015201792 by
10358784 B and below ASSETS44 end 9014599680 by 9756672 B; numbers
only, volatile, concurrent lanes; no per-lane attribution beyond
recorded snapshots.
End snapshot (`logs/phase-assets45-snapshot-end.log`): DF_FREE
9005064192 (start→end +221184 B, still PASS margin +1563144192 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets45-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS44 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS44 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS44 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE34/STATUS45 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS44).

Live names at start snapshot (exact, `logs/phase-assets45-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS44/STATUS45. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets45-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS44 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE34,
now (2026-12-12T03:18+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE34, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE33 probe those were 17.236/18.740/17.240h remaining;
at ASSETS44 lane they were 17.228/18.732/17.232h remaining;
at TMPIMAGE34 probe they were 17.207/18.712/17.211h remaining;
at this lane start 17.143/18.647/17.147h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE34 sibling (this lane — present at snapshots):
`TMPIMAGE34-AUDIT.md` PRESENT at start+end snapshots (18442 B).
Tokens from TMPIMAGE34: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 9014657024 margin +1572737024 at
2026-12-12T03:14:10+02:00, hours 17.207/18.712/17.211 remaining.

TMPIMAGE33 sibling:
`TMPIMAGE33-AUDIT.md` PRESENT at start+end snapshots (18686 B).

STATUS45 sibling (this lane — present at snapshots;
was ABSENT at TMPIMAGE34 census probe snapshot):
`STATUS45-AUDIT.md` PRESENT at start+end snapshots (39467 B).
Tokens from STATUS45: live DF 9012002816 margin +1570082816,
HEAD db1a2cbd at its freeze (2026-12-12T03:16:04+02:00).

STATUS44 sibling:
`STATUS44-AUDIT.md` PRESENT at start+end snapshots (35904 B).

`ASSETS44-AUDIT.md` PRESENT at start+end snapshots (18931 B).
`PUSH130-AUDIT.md` PRESENT at start+end snapshots (3963 B).
`PUSH129-AUDIT.md` PRESENT at start+end snapshots (3917 B).
`PUSH128-AUDIT.md` PRESENT at start+end snapshots (3628 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS44 recorded `ff56483`
  (token ff56483, full ff56483d7290681bc24d6e169fa31a1ce10124b4),
  PUSH129 pending at its snapshot.
- Recorded start snapshot (`logs/phase-assets45-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT db1a2cb, token db1a2cb,
  HEAD_FULL
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (token db1a2cbd),
  parent
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` (token ff56483d),
  grandparent
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (token 18c2c157),
  subject
  `work: guide46 outcome fold, outcome3 current, push129 record, health62 clean, assets42`.
  Attribution verified via log subject: subject contains
  `push129 record`, so db1a2cb is the PUSH130 bundle; parent
  ff56483d subject is push128 record. HEAD advanced vs ASSETS44
  snapshot (ff56483d token as found; db1a2cb token actual).
- Recorded end snapshot (`logs/phase-assets45-snapshot-end.log`):
  HEAD_SHORT db1a2cb, HEAD_FULL
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`, parent
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` (token ff56483d),
  subject as above.
- HEAD actual: db1a2cb at start and end snapshots —
  verified db1a2cbd… full above;
  `PUSH130-AUDIT.md` PRESENT at start snapshot and
  `PUSH130-AUDIT.md` PRESENT at end snapshot (bundle landed, is HEAD);
  `PUSH129-AUDIT.md` PRESENT at snapshots and in parent ff56483d;
  `TMPIMAGE34-AUDIT.md` PRESENT at start snapshot and
  `STATUS45-AUDIT.md` PRESENT at start snapshot.
- PUSH130 may land note: PUSH130 bundle landed before this lane
  (HEAD db1a2cb); PUSH131 may land note — a PUSH131 bundle may land
  during/after this lane and advance HEAD beyond db1a2cb. Live HEAD
  is printed snapshot-only by the harness, not hard-asserted
  (volatile under concurrent push lanes). Tokens carried above
  (18c2c157, ff56483d, db1a2cb + full forms).
  PUSH130 may land note + PUSH129 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets45.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9004843008`, ASSETS44 start
9015201792 delta -10358784 + arithmetic 9004843008-9015201792=-10358784,
ASSETS44 end 9014599680 delta -9756672 + arithmetic
9004843008-9014599680=-9756672,
TMPIMAGE34 probe 9014657024 delta -9814016 + arithmetic
9004843008-9014657024=-9814016 + margin 1572737024,
TMPIMAGE33 probe 9017929728 delta -13086720 + arithmetic
9004843008-9017929728=-13086720 + margin 1576009728,
STATUS45 live 9012002816 delta -7159808 + arithmetic
9004843008-9012002816=-7159808 + margin 1570082816,
ASSETS43 start 9020731392 delta -15888384 + arithmetic
9004843008-9020731392=-15888384,
TMPIMAGE32 probe 9020645376 delta -15802368 + arithmetic
9004843008-9020645376=-15802368 + margin 1578725376,
STATUS44 live 9022808064 delta -17965056 + arithmetic
9004843008-9022808064=-17965056 + margin 1580888064,
ASSETS42 start 9031389184 delta -26546176 + arithmetic
9004843008-9031389184=-26546176,
ASSETS38 start 9055846400 delta -51003392 + arithmetic
9004843008-9055846400=-51003392,
gate 7441920000 + margin 1562923008 + arithmetic
9004843008-7441920000=1562923008 + PASS, end DF 9005064192 delta
+221184 + arithmetic 9005064192-9004843008=221184 + end margin
1563144192 + arithmetic 9005064192-7441920000=1563144192,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, ff56483d HEAD-parent token +
ff56483d7290681bc24d6e169fa31a1ce10124b4 full parent token +
db1a2cb token + db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe full token +
18c2c157 grandparent token +
18c2c157e88fc3a32bead2d06fbc8dc8801627df grandparent full token +
PUSH130 may land note + PUSH131 may land note + PUSH129 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE34-AUDIT.md` PRESENT token,
`TMPIMAGE33-AUDIT.md` PRESENT token,
`STATUS45-AUDIT.md` PRESENT token,
`STATUS44-AUDIT.md` PRESENT token,
`ASSETS44-AUDIT.md` PRESENT token,
`PUSH130-AUDIT.md` PRESENT token,
`PUSH129-AUDIT.md` PRESENT token, `PUSH128-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.236/18.740/17.240 + 17.228/18.732/17.232 +
17.207/18.712/17.211 + 17.143/18.647/17.147,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE34/STATUS45/
PUSH130/PUSH129 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets45-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets45/seed-audit.md`, df
  token flipped `DF_FREE 9004843008`->`DF_FREE 9004843009`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets45-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets45-harness-postclean.log`), seed FAIL
  (`logs/phase-assets45-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets45-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets45.py`,
`logs/phase-assets45-*.log`.
