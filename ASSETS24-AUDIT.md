# ASSETS24 audit — disk + out/ assets snapshot #24 (report only)

Lane ASSETS24. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets24/` (removed at end, verified absent).
Logs: `logs/phase-assets24-*.log`. Harness: `scripts/test-assets24.py`.

Sources read: `ASSETS23-AUDIT.md` (DF 8841973760→8839720960 start→end,
HEAD a44c0df1 PUSH108, 15 imgs, feeds 2+symlink, reclaim trio present
HOLD, mu du 356787644),
`TMPIMAGE12-AUDIT.md` sibling snapshot-or-absent (ABSENT this lane at
start+end snapshots; HOLD crossings carried from TMPIMAGE11/ASSETS23:
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00 drivers2 /
2026-12-12T20:26:51+02:00 pack10, conditional 1366644356 B,
`STALE_CANDIDATE_COUNT 0` stale-0),
`STATUS30-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
31346 B at start snapshot → 31420 B at end snapshot (sibling in flight),
HEAD a44c0df1 at its freeze, disk 8838713344, margin +1396793344).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets24-snapshot.log`, rc0, scratch
`tmp/phase-assets24/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets24-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets24-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:30:54+02:00 start,
2026-12-12T02:31:02+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS23/STATUS30; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets24-snapshot.log`):
DF_FREE 8833503232

Arithmetic: 8833503232-8841973760=-8470528
Arithmetic: 8833503232-8839720960=-6217728
Arithmetic: 8833503232-8843567104=-10063872
Arithmetic: 8833503232-8843415552=-9912320
Arithmetic: 8833503232-8838713344=-5210112
Arithmetic: 8833503232-8842424320=-8921088
Arithmetic: 8833503232-8831356928=2146304
Arithmetic: 8833503232-8863768576=-30265344
Arithmetic: 8833503232-8769126400=64376832
Arithmetic: 8836542464-8833503232=3039232
Arithmetic: 8833503232-7441920000=1391583232
Arithmetic: 8836542464-7441920000=1394622464

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS24 now (start snapshot) | 8833503232 | — |
| ASSETS23 start baseline | 8841973760 | -8470528 |
| ASSETS23 end baseline | 8839720960 | -6217728 |
| ASSETS22 start baseline | 8843567104 | -10063872 |
| ASSETS22 end baseline | 8843415552 | -9912320 |
| STATUS30 baseline | 8838713344 | -5210112 |
| STATUS29 baseline | 8842424320 | -8921088 |
| STATUS28 baseline | 8831356928 | +2146304 |
| STATUS27 baseline | 8863768576 | -30265344 |
| STATUS26 baseline | 8769126400 | +64376832 |
| Build gate | 7441920000 | +1391583232 margin now |

Gate verdict: live free 8833503232 B ≥ 7441920000 B build gate — PASS,
margin +1391583232 B. Vs ASSETS23 start 8841973760: -8470528 B;
vs ASSETS23 end 8839720960: -6217728 B; vs ASSETS22 start
8843567104: -10063872 B; vs ASSETS22 end 8843415552: -9912320 B;
vs STATUS30 8838713344: -5210112 B; vs STATUS29 8842424320:
-8921088 B; vs STATUS28 8831356928: +2146304 B; vs STATUS27
8863768576: -30265344 B; vs STATUS26 8769126400: +64376832 B
(volatile band, concurrent lanes; no per-lane attribution beyond
recorded snapshots).
End snapshot (`logs/phase-assets24-snapshot-end.log`): DF_FREE
8836542464 (start→end +3039232 B, still PASS margin +1394622464 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets24-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS23 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS23 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS23 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE11/12/STATUS30 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS23).

Live names at start snapshot (exact, `logs/phase-assets24-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS23/STATUS30. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets24-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS23 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE11,
now (2026-12-12T02:30+02:00) still before every guard crossing, so
HOLD-not-stale timing unchanged. Depth1 sums below are immediate
regular files only — NOT the deep-tree du sizes (1366644356 B
conditional total carried from TMPIMAGE11, not re-measured this lane,
no walk >2MB sample: no depth1 file >2097152 B found).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE11 probe those were 18.047h / 19.551h / 18.051h future;
at this lane start 17.928h / 19.433h / 17.932h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE12 sibling (snapshot-or-absent, this lane):
`TMPIMAGE12-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token). Carried tokens from TMPIMAGE11/ASSETS23: HOLD reclaim
1366644356 B conditional total, crossings above, hours remaining at
this lane 17.928/19.433/17.932, `STALE_CANDIDATE_COUNT 0` stale-0.
No tmp re-census and no deletion this lane (report only;
TMPIMAGE12 lane owns that census when it lands).

TMPIMAGE11 sibling:
`TMPIMAGE11-AUDIT.md` PRESENT at start+end snapshots (15724 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours 18.047/19.551/18.051 at its
probe, `STALE_CANDIDATE_COUNT 0` stale-0.

STATUS30 sibling:
`STATUS30-AUDIT.md` PRESENT at start+end snapshots (31346 B at start,
31420 B at end — sibling still writing between snapshots; presence
only asserted). Its disk token carried: 8838713344
(margin +1396793344 vs gate at its snapshot, HEAD a44c0df1 at its
freeze). No STATUS30 re-census this lane beyond listing/stat/readlink
tokens above.
`ASSETS23-AUDIT.md` PRESENT at start+end snapshots (15010 B).
`ASSETS22-AUDIT.md` PRESENT at start+end snapshots (14428 B).
`ASSETS21-AUDIT.md` PRESENT at start+end snapshots (13766 B).
`ASSETS20-AUDIT.md` PRESENT at start+end snapshots (12600 B).
`ASSETS19-AUDIT.md` PRESENT at start+end snapshots (11731 B).
`ASSETS18-AUDIT.md` PRESENT at start+end snapshots (11869 B).
`STATUS29-AUDIT.md` PRESENT at start+end snapshots (42577 B).
`STATUS28-AUDIT.md` PRESENT at start+end snapshots (35132 B).
`STATUS27-AUDIT.md` PRESENT at start+end snapshots (34483 B).
`STATUS26-AUDIT.md` PRESENT at start+end snapshots (32013 B).
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B).
`PUSH109-AUDIT.md` PRESENT at start+end snapshots (6038 B — baseline
flipped since ASSETS23 where it was ABSENT; its commit cf0de379 landed
before this lane's snapshots).
`PUSH108-AUDIT.md` PRESENT at start+end snapshots (6028 B).
`PUSH107-AUDIT.md` PRESENT at start+end snapshots (6085 B).
`PUSH106-AUDIT.md` PRESENT at start+end snapshots (6421 B).
`PUSH105-AUDIT.md` PRESENT at start+end snapshots (5906 B).
`PUSH104-AUDIT.md` PRESENT at start+end snapshots (6267 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS23 recorded PUSH108 `a44c0df`
  (token a44c0df; a44c0df1 token also carried).
- Recorded start snapshot (`logs/phase-assets24-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT cf0de379, HEAD_FULL
  `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`, parent
  `a44c0df1e006649f9793c61c4b75dedd2299fe07` (token a44c0df1,
  token a44c0df), subject
  `work: status29, health43 clean, assets21, stockzip1 CP/CSC absent, hangsynth25, push108 record`.
- Recorded end snapshot (`logs/phase-assets24-snapshot-end.log`):
  HEAD_SHORT cf0de379, HEAD_FULL
  `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`, parent
  `a44c0df1e006649f9793c61c4b75dedd2299fe07` (token a44c0df1), subject
  `work: status29, health43 clean, assets21, stockzip1 CP/CSC absent, hangsynth25, push108 record`.
- HEAD actual: cf0de379 at start and end snapshots — PUSH109 commit
  already landed before this lane (parent a44c0df1 PUSH108;
  PUSH109 may land was the ASSETS23-era note, superseded here:
  it landed as cf0de379 between ASSETS23 snapshots);
  `PUSH109-AUDIT.md` itself PRESENT this lane (6038 B, was ABSENT
  in ASSETS23), while `TMPIMAGE12-AUDIT.md` ABSENT at snapshots.
- PUSH109 may land note: PUSH109 may land during/after a lane
  and advance HEAD beyond a44c0df — that landing is now recorded
  above as cf0de379. Successor note: PUSH110 may land during/after
  this lane and advance HEAD beyond cf0de379. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens cf0de379 + a44c0df1 (parent) +
  049529e (grandparent, full
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500`) +
  9fec3005707ef52f2b2e74ff91ef5d7262f15b67 +
  cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  at first harness run HEAD_SHORT_LIVE may advance beyond cf0de379
  if PUSH110 lands after the end snapshot; later live HEAD may
  advance further. Start-snapshot tokens above unchanged
  (TMPIMAGE12-AUDIT.md ABSENT at snapshots); live HEAD printed, not
  hard-asserted. PUSH108 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets24.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8833503232`, ASSETS23 start
8841973760 delta -8470528 + arithmetic 8833503232-8841973760=-8470528,
ASSETS23 end 8839720960 delta -6217728 + arithmetic
8833503232-8839720960=-6217728, ASSETS22 start 8843567104 delta
-10063872 + arithmetic 8833503232-8843567104=-10063872, ASSETS22 end
8843415552 delta -9912320 + arithmetic 8833503232-8843415552=-9912320,
STATUS30 8838713344 delta -5210112 + arithmetic
8833503232-8838713344=-5210112 + margin 1396793344, STATUS29
8842424320 delta -8921088 + arithmetic 8833503232-8842424320=-8921088,
STATUS28 8831356928 delta +2146304 + arithmetic
8833503232-8831356928=2146304, STATUS27 8863768576 delta -30265344 +
arithmetic 8833503232-8863768576=-30265344, STATUS26 8769126400 delta
+64376832 + arithmetic 8833503232-8769126400=64376832, gate 7441920000
+ margin 1391583232 + gate arithmetic 8833503232-7441920000=1391583232
+ PASS, end DF 8836542464 delta +3039232 + arithmetic
8836542464-8833503232=3039232 + end margin 1394622464 + arithmetic
8836542464-7441920000=1394622464, mu du 356787644 delta-0 arithmetic
356787644-356787644=0, 1564672 size token, cf0de379 HEAD token +
cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd full token +
a44c0df1 token + a44c0df token +
a44c0df1e006649f9793c61c4b75dedd2299fe07 full parent token +
049529e grandparent token +
049529e9523938a8b7847abbaa2f2c5e4d8ab500 full grandparent token +
9fec3005707ef52f2b2e74ff91ef5d7262f15b67 token +
cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 token +
PUSH108 may land note + PUSH109 may land note + PUSH110 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token,
each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT
tokens, `TMPIMAGE12-AUDIT.md` ABSENT token,
`TMPIMAGE11-AUDIT.md` PRESENT token + 1366644356 HOLD reclaim token +
crossings + hours 18.047/19.551/18.051 + 17.928/19.433/17.932,
STALE_CANDIDATE_COUNT 0 stale-0 token, `STATUS30-AUDIT.md` PRESENT
token + 8838713344 token + 1396793344 token,
`STATUS29-AUDIT.md` PRESENT token, `STATUS28-AUDIT.md` PRESENT token,
`STATUS27-AUDIT.md` PRESENT token, `STATUS26-AUDIT.md` PRESENT token,
`ASSETS23-AUDIT.md` PRESENT token, `ASSETS22-AUDIT.md` PRESENT token,
`ASSETS21-AUDIT.md` PRESENT token, `ASSETS20-AUDIT.md` PRESENT token,
`ASSETS19-AUDIT.md` PRESENT token, `ASSETS18-AUDIT.md` PRESENT token,
`TMPIMAGE10-AUDIT.md` PRESENT token, `PUSH109-AUDIT.md` PRESENT token,
`PUSH108-AUDIT.md` PRESENT token, `PUSH107-AUDIT.md` PRESENT token,
`PUSH106-AUDIT.md` PRESENT token, `PUSH105-AUDIT.md` PRESENT token,
`PUSH104-AUDIT.md` PRESENT token, reclaim dirs PRESENT tokens +
depth1_file_sum=16173 / depth1_file_sum=0 tokens), live checks
(live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes
==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present
isdir; TMPIMAGE12/STATUS30/TMPIMAGE11/PUSH109 live presence printed
snapshot-only, not hard-asserted). Live DF and live HEAD printed
snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted
vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets24-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets24/seed-audit.md`, df
  token flipped `DF_FREE 8833503232`->`DF_FREE 8833503233`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets24-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets24-harness-postclean.log`), seed FAIL
  (`logs/phase-assets24-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets24-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets24.py`,
`logs/phase-assets24-*.log`.
