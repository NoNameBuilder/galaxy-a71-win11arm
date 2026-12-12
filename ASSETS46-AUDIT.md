# ASSETS46 audit — disk + out/ assets snapshot #46 (report only)

Lane ASSETS46. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets46/` (removed at end, verified absent).
Logs: `logs/phase-assets46-*.log`. Harness: `scripts/test-assets46.py`.

Sources read: `ASSETS45-AUDIT.md` (DF 9004843008→9005064192,
margin +1562923008 start / +1563144192 end, HEAD db1a2cbd at its
snapshot, live HEAD 6fddf1f briefed to this lane, 15 imgs, feeds
2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE36-AUDIT.md` sibling snapshot-or-absent (PRESENT at
recorded start+end snapshots this lane, 17553 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B,
stale-0, probe DF_FREE_LIVE 9004142592 at
2026-12-12T03:19:44+02:00),
`STATUS45-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 39727 B; live DF 9012002816 at
its snapshot 2026-12-12T03:16:04+02:00, HEAD db1a2cbd at its freeze).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets46-snapshot.log`, rc0, scratch
`tmp/phase-assets46/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets46-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets46-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:20:23+02:00 start,
2026-12-12T03:20:28+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS45; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets46-snapshot.log`):
DF_FREE 9002307584

Arithmetic: 9002307584-9004843008=-2535424
Arithmetic: 9002307584-9005064192=-2756608
Arithmetic: 9002307584-9004142592=-1835008
Arithmetic: 9002307584-9011712000=-9404416
Arithmetic: 9002307584-9014657024=-12349440
Arithmetic: 9002307584-9017929728=-15622144
Arithmetic: 9002307584-9012002816=-9695232
Arithmetic: 9002307584-9015201792=-12894208
Arithmetic: 9002307584-9014599680=-12292096
Arithmetic: 9002307584-9020731392=-18423808
Arithmetic: 9002307584-9022808064=-20500480
Arithmetic: 9002307584-9031389184=-29081600
Arithmetic: 9002307584-9055846400=-53538816
Arithmetic: 9002307584-7441920000=1560387584
Arithmetic: 9001795584-9002307584=-512000
Arithmetic: 9001795584-9004843008=-3047424
Arithmetic: 9001795584-9005064192=-3268608
Arithmetic: 9001795584-9004142592=-2347008
Arithmetic: 9001795584-7441920000=1559875584
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS46 now (start snapshot) | 9002307584 | — |
| ASSETS45 start baseline | 9004843008 | -2535424 |
| ASSETS45 end baseline | 9005064192 | -2756608 |
| TMPIMAGE36 probe baseline | 9004142592 | -1835008 |
| TMPIMAGE35 probe baseline | 9011712000 | -9404416 |
| TMPIMAGE34 probe baseline | 9014657024 | -12349440 |
| TMPIMAGE33 probe baseline | 9017929728 | -15622144 |
| STATUS45 live baseline | 9012002816 | -9695232 |
| ASSETS44 start baseline | 9015201792 | -12894208 |
| ASSETS44 end baseline | 9014599680 | -12292096 |
| ASSETS43 start baseline | 9020731392 | -18423808 |
| STATUS44 live baseline | 9022808064 | -20500480 |
| ASSETS42 start baseline | 9031389184 | -29081600 |
| ASSETS38 start baseline | 9055846400 | -53538816 |
| Build gate | 7441920000 | +1560387584 margin now |

Gate verdict: live free 9002307584 B ≥ 7441920000 B build gate — PASS,
margin +1560387584 B. Vs ASSETS45 start 9004843008: -2535424 B
(margin +1562923008 at its start); vs ASSETS45 end 9005064192:
-2756608 B (margin +1563144192 at its end); vs TMPIMAGE36 probe
9004142592: -1835008 B (margin +1562222592 at its probe); vs
TMPIMAGE35 probe 9011712000: -9404416 B (margin +1569792000 at its
probe); vs TMPIMAGE34 probe 9014657024: -12349440 B (margin
+1572737024 at its probe); vs STATUS45 live 9012002816: -9695232 B
(margin +1570082816 at its snapshot); vs ASSETS44 start 9015201792:
-12894208 B (margin +1573281792 at its start); vs ASSETS43 start
9020731392: -18423808 B (margin +1578811392 at its start); vs
STATUS44 live 9022808064: -20500480 B (margin +1580888064 at its
snapshot); vs ASSETS42 start 9031389184: -29081600 B (margin
+1589469184 at its start); vs ASSETS38 start 9055846400: -53538816 B
(margin +1613926400 at its start).

Volatile note: start free is below ASSETS45 start 9004843008 by
2535424 B and below ASSETS45 end 9005064192 by 2756608 B; numbers
only, volatile, concurrent lanes; no per-lane attribution beyond
recorded snapshots.
End snapshot (`logs/phase-assets46-snapshot-end.log`): DF_FREE
9001795584 (start→end -512000 B, still PASS margin +1559875584 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets46-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS45 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS45 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS45 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE36/STATUS45 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS45).

Live names at start snapshot (exact, `logs/phase-assets46-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS45/STATUS45. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets46-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS45 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE36,
now (2026-12-12T03:20+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE36, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE35 probe those were 17.148/18.652/17.151h remaining;
at ASSETS45 lane they were 17.143/18.647/17.147h remaining;
at TMPIMAGE36 probe they were 17.115/18.619/17.119h remaining;
at this lane start 17.104/18.608/17.108h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE36 sibling (this lane — present at recorded snapshots):
`TMPIMAGE36-AUDIT.md` PRESENT at start+end snapshots (17553 B).
Tokens from TMPIMAGE36: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 9004142592 margin +1562222592 at
2026-12-12T03:19:44+02:00, hours 17.115/18.619/17.119 remaining.

TMPIMAGE35 sibling:
`TMPIMAGE35-AUDIT.md` PRESENT at start+end snapshots (18013 B).

STATUS45 sibling (this lane — present at snapshots):
`STATUS45-AUDIT.md` PRESENT at start+end snapshots (39727 B).
Tokens from STATUS45: live DF 9012002816 margin +1570082816,
HEAD db1a2cbd at its freeze (2026-12-12T03:16:04+02:00).

`ASSETS45-AUDIT.md` PRESENT at start+end snapshots (15492 B).
`PUSH131-AUDIT.md` PRESENT at start+end snapshots (3711 B).
`PUSH130-AUDIT.md` PRESENT at start+end snapshots (3963 B).
`PUSH129-AUDIT.md` PRESENT at start+end snapshots (3917 B).
`PUSH128-AUDIT.md` PRESENT at start+end snapshots (3628 B).
`PUSH132-AUDIT.md` ABSENT at start+end snapshots.

## 4. Git HEAD (read-only)

- Lane-start briefed token: live HEAD 6fddf1f (token 6fddf1f),
  ASSETS45 recorded HEAD db1a2cbd (token db1a2cbd, full
  db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe).
- Recorded start snapshot (`logs/phase-assets46-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 79b8ffe, token 79b8ffe,
  HEAD_FULL
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (token 79b8ffe599),
  parent
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (token 6fddf1f),
  grandparent
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (token db1a2cbd),
  subject
  `work: push131 record, status45, health63, assets44, hangsynth38/39`.
  Attribution verified via log subject: subject contains
  `push131 record`, so 79b8ffe is the push131-record commit;
  parent 6fddf1f subject is
  `work: push130 record, status44, release35 guide46, health63 clean, assets43/44`
  (token 6fddf1ff), so the briefed live 6fddf1f attribution is
  verified as parent (push130 record), now advanced by one commit.
  HEAD advanced vs ASSETS45 snapshot (db1a2cbd token as found;
  79b8ffe token actual).
- Recorded end snapshot (`logs/phase-assets46-snapshot-end.log`):
  HEAD_SHORT 79b8ffe, HEAD_FULL
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd`, parent
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (token 6fddf1ff),
  subject as above.
- HEAD actual: 79b8ffe at start and end snapshots —
  verified 79b8ffe5996e591fda3bd304638d98c3d291a3cd full above;
  `PUSH131-AUDIT.md` PRESENT at start snapshot and
  `PUSH131-AUDIT.md` PRESENT at end snapshot;
  `PUSH130-AUDIT.md` PRESENT at snapshots and in parent 6fddf1f;
  `PUSH129-AUDIT.md` PRESENT at snapshots;
  `TMPIMAGE36-AUDIT.md` PRESENT at start snapshot and
  `STATUS45-AUDIT.md` PRESENT at start snapshot.
- PUSH131 may land note: PUSH131 record landed before the recorded
  snapshots this lane (HEAD 79b8ffe, parent 6fddf1f); PUSH132 may
  land note — a PUSH132 bundle may land during/after this lane and
  advance HEAD beyond 79b8ffe. Live HEAD is printed snapshot-only
  by the harness, not hard-asserted (volatile under concurrent
  push lanes). Tokens carried above (db1a2cbd, 6fddf1ff, 79b8ffe +
  full forms).
  PUSH131 may land note + PUSH132 may land note + PUSH130 may land
  note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets46.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9002307584`, ASSETS45 start
9004843008 delta -2535424 + arithmetic 9002307584-9004843008=-2535424,
ASSETS45 end 9005064192 delta -2756608 + arithmetic
9002307584-9005064192=-2756608,
TMPIMAGE36 probe 9004142592 delta -1835008 + arithmetic
9002307584-9004142592=-1835008 + margin 1562222592,
TMPIMAGE35 probe 9011712000 delta -9404416 + arithmetic
9002307584-9011712000=-9404416 + margin 1569792000,
TMPIMAGE34 probe 9014657024 delta -12349440 + arithmetic
9002307584-9014657024=-12349440,
TMPIMAGE33 probe 9017929728 delta -15622144 + arithmetic
9002307584-9017929728=-15622144,
STATUS45 live 9012002816 delta -9695232 + arithmetic
9002307584-9012002816=-9695232 + margin 1570082816,
ASSETS44 start 9015201792 delta -12894208 + arithmetic
9002307584-9015201792=-12894208,
ASSETS44 end 9014599680 delta -12292096 + arithmetic
9002307584-9014599680=-12292096,
ASSETS43 start 9020731392 delta -18423808 + arithmetic
9002307584-9020731392=-18423808,
STATUS44 live 9022808064 delta -20500480 + arithmetic
9002307584-9022808064=-20500480,
ASSETS42 start 9031389184 delta -29081600 + arithmetic
9002307584-9031389184=-29081600,
ASSETS38 start 9055846400 delta -53538816 + arithmetic
9002307584-9055846400=-53538816,
gate 7441920000 + margin 1560387584 + arithmetic
9002307584-7441920000=1560387584 + PASS, end DF 9001795584 delta
-512000 + arithmetic 9001795584-9002307584=-512000 + end margin
1559875584 + arithmetic 9001795584-7441920000=1559875584,
end vs ASSETS45 start arithmetic 9001795584-9004843008=-3047424,
end vs ASSETS45 end arithmetic 9001795584-9005064192=-3268608,
end vs TMPIMAGE36 arithmetic 9001795584-9004142592=-2347008,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 6fddf1ff67c655cfd2b5851734c6d0db7f347e01 full
parent token + 6fddf1f token + db1a2cbd token +
db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe full grandparent token +
79b8ffe token (HEADshort-as-found token) +
79b8ffe5996e591fda3bd304638d98c3d291a3cd full token +
PUSH132 may land note + PUSH131 may land note + PUSH130 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE36-AUDIT.md` PRESENT token,
`TMPIMAGE35-AUDIT.md` PRESENT token,
`TMPIMAGE34-AUDIT.md` PRESENT token,
`STATUS45-AUDIT.md` PRESENT token,
`ASSETS45-AUDIT.md` PRESENT token,
`PUSH131-AUDIT.md` PRESENT token,
`PUSH130-AUDIT.md` PRESENT token,
`PUSH129-AUDIT.md` PRESENT token, `PUSH128-AUDIT.md` PRESENT token,
`PUSH132-AUDIT.md` ABSENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.148/18.652/17.151 + 17.143/18.647/17.147 +
17.115/18.619/17.119 + 17.104/18.608/17.108,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE36/STATUS45/
PUSH131/PUSH132 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets46-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets46/seed-audit.md`, df
  token flipped `DF_FREE 9002307584`->`DF_FREE 9002307585`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets46-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets46-harness-postclean.log`), seed FAIL
  (`logs/phase-assets46-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets46-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets46.py`,
`logs/phase-assets46-*.log`.
