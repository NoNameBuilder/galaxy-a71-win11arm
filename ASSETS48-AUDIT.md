# ASSETS48 audit — disk + out/ assets snapshot #48 (report only)

Lane ASSETS48. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets48/` (removed at end, verified absent).
Logs: `logs/phase-assets48-*.log`. Harness: `scripts/test-assets48.py`.

Sources read: `ASSETS47-AUDIT.md` (DF 8999919616 start / 8961613824 end,
volatile dip, margin +1557999616 start / +1519693824 end,
HEAD 67ce7cfc PUSH133 snapshot, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE38-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 18103 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B,
stale-0, probe DF_FREE_LIVE 8993738752 at
2026-12-12T03:24:13+02:00, margin +1551818752),
`STATUS47-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets48-snapshot.log`, rc0, scratch
`tmp/phase-assets48/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets48-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets48-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:25:54+02:00 start,
2026-12-12T03:25:56+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS47; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets47-snapshot.log` successor
`logs/phase-assets48-snapshot.log`):
DF_FREE 8990584832

Arithmetic: 8990584832-8999919616=-9334784
Arithmetic: 8990584832-8961613824=28971008
Arithmetic: 8990584832-8993738752=-3153920
Arithmetic: 8990584832-8996335616=-5750784
Arithmetic: 8990584832-9004142592=-13557760
Arithmetic: 8990584832-9014657024=-24072192
Arithmetic: 8990584832-9002307584=-11722752
Arithmetic: 8990584832-9001795584=-11210752
Arithmetic: 8990584832-9000046592=-9461760
Arithmetic: 8990584832-9012002816=-21417984
Arithmetic: 8990584832-9004843008=-14258176
Arithmetic: 8990584832-9005064192=-14479360
Arithmetic: 8990584832-9015201792=-24616960
Arithmetic: 8990584832-7441920000=1548664832
Arithmetic: 8990281728-8990584832=-303104
Arithmetic: 8990281728-8999919616=-9637888
Arithmetic: 8990281728-8961613824=28667904
Arithmetic: 8990281728-8993738752=-3457024
Arithmetic: 8990281728-7441920000=1548361728
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS48 now (start snapshot) | 8990584832 | — |
| ASSETS47 start baseline | 8999919616 | -9334784 |
| ASSETS47 end baseline | 8961613824 | +28971008 |
| TMPIMAGE38 probe baseline | 8993738752 | -3153920 |
| TMPIMAGE37 probe baseline | 8996335616 | -5750784 |
| TMPIMAGE36 probe baseline | 9004142592 | -13557760 |
| ASSETS46 start baseline | 9002307584 | -11722752 |
| ASSETS46 end baseline | 9001795584 | -11210752 |
| STATUS46 live baseline | 9000046592 | -9461760 |
| STATUS45 live baseline | 9012002816 | -21417984 |
| ASSETS45 start baseline | 9004843008 | -14258176 |
| ASSETS45 end baseline | 9005064192 | -14479360 |
| ASSETS44 start baseline | 9015201792 | -24616960 |
| Build gate | 7441920000 | +1548664832 margin now |

Gate verdict: live free 8990584832 B ≥ 7441920000 B build gate — PASS,
margin +1548664832 B. Vs ASSETS47 start 8999919616: -9334784 B
(margin +1557999616 at its start); vs ASSETS47 end 8961613824:
+28971008 B (margin +1519693824 at its end); vs TMPIMAGE38 probe
8993738752: -3153920 B (margin +1551818752 at its probe); vs
TMPIMAGE37 probe 8996335616: -5750784 B (margin +1554415616 at its
probe); vs STATUS46 live 9000046592: -9461760 B (margin +1558126592
at its snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8990584832 -> 8990281728 -303104 B, still PASS
margin +1548361728 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip 8999919616->8961613824 then
recovery by TMPIMAGE38 probe 8993738752; this lane snapshots sit
between those — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets48-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS47 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS47 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS47 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE38/STATUS47 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS47).

Live names at start snapshot (exact, `logs/phase-assets48-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS47/STATUS46. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets48-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS47 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE38,
now (2026-12-12T03:25+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE38, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE37 probe those were 17.081/18.586/17.085h remaining;
at ASSETS47 lane they were 17.075/18.579/17.078h remaining;
at TMPIMAGE38 probe 17.040/18.544/17.044h remaining;
at this lane start 17.012/18.516/17.016h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE38 sibling (this lane — present at recorded snapshots):
`TMPIMAGE38-AUDIT.md` PRESENT at start+end snapshots (18103 B).
Tokens from TMPIMAGE38: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8993738752 margin +1551818752 at
2026-12-12T03:24:13+02:00.

TMPIMAGE37 sibling:
`TMPIMAGE37-AUDIT.md` PRESENT at start+end snapshots (18083 B).

STATUS47 sibling (this lane — absent at recorded snapshots):
`STATUS47-AUDIT.md` ABSENT at start+end snapshots.
No STATUS47 tokens available at snapshots (absent); prior STATUS46
live DF 9000046592 margin +1558126592 carried above only.

`ASSETS47-AUDIT.md` PRESENT at start+end snapshots (15474 B).
`STATUS46-AUDIT.md` PRESENT at start+end snapshots (40355 B).
`STATUS45-AUDIT.md` PRESENT at start+end snapshots (39727 B).
`PUSH133-AUDIT.md` PRESENT at start+end snapshots (4020 B).
`PUSH134-AUDIT.md` PRESENT at start+end snapshots (3953 B).
`PUSH132-AUDIT.md` PRESENT at start+end snapshots (3724 B).
`PUSH131-AUDIT.md` PRESENT at start+end snapshots (3711 B).
`PUSH130-AUDIT.md` PRESENT at start+end snapshots (3963 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS47 recorded HEAD 67ce7cfc (token
  67ce7cfc, full 67ce7cfc66987afd50232f12793205ddcb69a432).
- Recorded start snapshot (`logs/phase-assets48-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT ce99d7d, token ce99d7d,
  HEAD_FULL
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (token ce99d7d2),
  parent
  `67ce7cfc66987afd50232f12793205ddcb69a432` (token 67ce7cfc),
  grandparent
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (token 79b8ffe5),
  subject
  `work: push133 record, shafix54 status45 race, statusrc2, phoneready4+stockready2 current, stocksess4, hangsynth40`.
  Attribution verified via log subject: subject contains
  `push133 record`, so ce99d7d is the push133-record commit;
  parent 67ce7cfc subject is
  `work: push132 record, status45, release35, health64 status45fail noted, photorec3 current, assets45`
  (token 67ce7cf), so the briefed 67ce7cfc attribution is
  verified as parent (push132 record), now advanced by one commit.
  HEAD advanced vs ASSETS47 snapshot (67ce7cfc token as found;
  ce99d7d token actual).
- Recorded end snapshot (`logs/phase-assets48-snapshot-end.log`):
  HEAD_SHORT ce99d7d, HEAD_FULL
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`, parent
  `67ce7cfc66987afd50232f12793205ddcb69a432` (token 67ce7cfc),
  subject as above.
- HEAD actual: ce99d7d at start and end snapshots —
  verified ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 full above;
  `PUSH133-AUDIT.md` PRESENT at start snapshot and
  `PUSH133-AUDIT.md` PRESENT at end snapshot;
  `PUSH134-AUDIT.md` PRESENT at snapshots (pre-commit file, HEAD
  still push133 record ce99d7d);
  `PUSH132-AUDIT.md` PRESENT at snapshots and in parent 67ce7cfc;
  `PUSH131-AUDIT.md` PRESENT at snapshots;
  `PUSH130-AUDIT.md` PRESENT at snapshots;
  `TMPIMAGE38-AUDIT.md` PRESENT at start snapshot and
  `STATUS47-AUDIT.md` ABSENT at start+end snapshots.
- PUSH134 may land note: PUSH133 record landed before the recorded
  snapshots this lane (HEAD ce99d7d, parent 67ce7cfc); PUSH134 may
  land note — a PUSH134 bundle may land during/after this lane and
  advance HEAD beyond ce99d7d (PUSH134-AUDIT.md already PRESENT
  pre-commit at snapshots). Live HEAD is printed snapshot-only
  by the harness, not hard-asserted (volatile under concurrent
  push lanes). Tokens carried above (67ce7cfc, 79b8ffe5, ce99d7d +
  full forms).
  PUSH134 may land note + PUSH133 may land note + PUSH132 may land
  note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets48.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8990584832`, ASSETS47 start
8999919616 delta -9334784 + arithmetic 8990584832-8999919616=-9334784,
ASSETS47 end 8961613824 delta +28971008 + arithmetic
8990584832-8961613824=28971008,
TMPIMAGE38 probe 8993738752 delta -3153920 + arithmetic
8990584832-8993738752=-3153920 + margin 1551818752,
TMPIMAGE37 probe 8996335616 delta -5750784 + arithmetic
8990584832-8996335616=-5750784 + margin 1554415616,
TMPIMAGE36 probe 9004142592 delta -13557760 + arithmetic
8990584832-9004142592=-13557760 + margin 1562222592,
ASSETS46 start 9002307584 delta -11722752 + arithmetic
8990584832-9002307584=-11722752,
ASSETS46 end 9001795584 delta -11210752 + arithmetic
8990584832-9001795584=-11210752,
STATUS46 live 9000046592 delta -9461760 + arithmetic
8990584832-9000046592=-9461760 + margin 1558126592,
STATUS45 live 9012002816 delta -21417984 + arithmetic
8990584832-9012002816=-21417984 + margin 1570082816,
ASSETS45 start 9004843008 delta -14258176 + arithmetic
8990584832-9004843008=-14258176,
ASSETS45 end 9005064192 delta -14479360 + arithmetic
8990584832-9005064192=-14479360,
ASSETS44 start 9015201792 delta -24616960 + arithmetic
8990584832-9015201792=-24616960,
gate 7441920000 + margin 1548664832 + arithmetic
8990584832-7441920000=1548664832 + PASS, end DF 8990281728 delta
-303104 + arithmetic 8990281728-8990584832=-303104 + end margin
1548361728 + arithmetic 8990281728-7441920000=1548361728,
end vs ASSETS47 start arithmetic 8990281728-8999919616=-9637888,
end vs ASSETS47 end arithmetic 8990281728-8961613824=28667904,
end vs TMPIMAGE38 arithmetic 8990281728-8993738752=-3457024,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 67ce7cfc66987afd50232f12793205ddcb69a432 full
parent token + 67ce7cfc token + 79b8ffe5 token +
79b8ffe5996e591fda3bd304638d98c3d291a3cd full grandparent token +
ce99d7d token (HEADshort-as-found token) +
ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 full token +
PUSH134 may land note + PUSH133 may land note + PUSH132 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE38-AUDIT.md` PRESENT token,
`TMPIMAGE37-AUDIT.md` PRESENT token,
`STATUS47-AUDIT.md` ABSENT token,
`STATUS46-AUDIT.md` PRESENT token,
`STATUS45-AUDIT.md` PRESENT token,
`ASSETS47-AUDIT.md` PRESENT token,
`PUSH133-AUDIT.md` PRESENT token,
`PUSH134-AUDIT.md` PRESENT token,
`PUSH132-AUDIT.md` PRESENT token,
`PUSH131-AUDIT.md` PRESENT token,
`PUSH130-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.081/18.586/17.085 +
17.075/18.579/17.078 + 17.040/18.544/17.044 + 17.012/18.516/17.016,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE38/STATUS47/
PUSH133/PUSH134 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets48-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets48/seed-audit.md`, df
  token flipped `DF_FREE 8990584832`->`DF_FREE 8990584833`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets48-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets48-harness-postclean.log`), seed FAIL
  (`logs/phase-assets48-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets48-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets48.py`,
`logs/phase-assets48-*.log`.
