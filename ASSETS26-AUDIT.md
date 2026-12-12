# ASSETS26 audit — disk + out/ assets snapshot #26 (report only)

Lane ASSETS26. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets26/` (removed at end, verified absent).
Logs: `logs/phase-assets26-*.log`. Harness: `scripts/test-assets26.py`.

Sources read: `ASSETS25-AUDIT.md` (DF 8832724992→8828764160 start→end,
HEAD d70cea05 PUSH110, 15 imgs, feeds 2+symlink, reclaim trio present
HOLD, mu du 356787644),
`TMPIMAGE13-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane —
landed since ASSETS25; HOLD crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00 drivers2 /
2026-12-12T20:26:51+02:00 pack10, conditional 1366644356 B,
`STALE_CANDIDATE_COUNT 0` stale-0, probe 2026-12-12T02:33:24+02:00
17.887/19.391/17.891h remaining),
`STATUS31-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane —
landed since ASSETS25 where it was ABSENT).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets26-snapshot.log`, rc0, scratch
`tmp/phase-assets26/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets26-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets26-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:34:23+02:00 start,
2026-12-12T02:34:29+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS25/STATUS31; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets26-snapshot.log`):
DF_FREE 8823496704

Arithmetic: 8823496704-8832724992=-9228288
Arithmetic: 8823496704-8828764160=-5267456
Arithmetic: 8823496704-8833503232=-10006528
Arithmetic: 8823496704-8836542464=-13045760
Arithmetic: 8823496704-8841973760=-18477056
Arithmetic: 8823496704-8839720960=-16224256
Arithmetic: 8823496704-8832253952=-8757248
Arithmetic: 8823496704-8838713344=-15216640
Arithmetic: 8823496704-8842424320=-18927616
Arithmetic: 8823496704-8831356928=-7860224
Arithmetic: 8823496704-8863768576=-40271872
Arithmetic: 8823496704-8769126400=54370304
Arithmetic: 8822689792-8823496704=-806912
Arithmetic: 8823496704-7441920000=1381576704
Arithmetic: 8822689792-7441920000=1380769792

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS26 now (start snapshot) | 8823496704 | — |
| ASSETS25 start baseline | 8832724992 | -9228288 |
| ASSETS25 end baseline | 8828764160 | -5267456 |
| ASSETS24 start baseline | 8833503232 | -10006528 |
| ASSETS24 end baseline | 8836542464 | -13045760 |
| ASSETS23 start baseline | 8841973760 | -18477056 |
| ASSETS23 end baseline | 8839720960 | -16224256 |
| STATUS31 baseline | 8832253952 | -8757248 |
| STATUS30 baseline | 8838713344 | -15216640 |
| STATUS29 baseline | 8842424320 | -18927616 |
| STATUS28 baseline | 8831356928 | -7860224 |
| STATUS27 baseline | 8863768576 | -40271872 |
| STATUS26 baseline | 8769126400 | +54370304 |
| Build gate | 7441920000 | +1381576704 margin now |

Gate verdict: live free 8823496704 B ≥ 7441920000 B build gate — PASS,
margin +1381576704 B. Vs ASSETS25 start 8832724992: -9228288 B;
vs ASSETS25 end 8828764160: -5267456 B; vs ASSETS24 start
8833503232: -10006528 B; vs ASSETS24 end 8836542464: -13045760 B;
vs ASSETS23 start 8841973760: -18477056 B; vs ASSETS23 end
8839720960: -16224256 B; vs STATUS31 8832253952: -8757248 B;
vs STATUS30 8838713344: -15216640 B; vs STATUS29 8842424320:
-18927616 B; vs STATUS28 8831356928: -7860224 B; vs STATUS27
8863768576: -40271872 B; vs STATUS26 8769126400: +54370304 B
(volatile band, concurrent lanes; no per-lane attribution beyond
recorded snapshots).
End snapshot (`logs/phase-assets26-snapshot-end.log`): DF_FREE
8822689792 (start→end -806912 B, still PASS margin +1380769792 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets26-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS25 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS25 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS25 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE13/STATUS31 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS25).

Live names at start snapshot (exact, `logs/phase-assets26-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS25/STATUS31. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets26-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS25 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE13,
now (2026-12-12T02:34+02:00) still before every guard crossing, so
HOLD-not-stale timing unchanged. Depth1 sums below are immediate
regular files only — NOT the deep-tree du sizes (1366644356 B
conditional total carried from TMPIMAGE13, not re-measured this lane,
no walk >2MB sample: no depth1 file >2097152 B found).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE13 probe those were 17.887h / 19.391h / 17.891h future;
at ASSETS25 lane they were 17.907h / 19.412h / 17.911h future;
at this lane start 17.870h / 19.375h / 17.874h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE13 sibling (snapshot-or-absent, this lane — landed):
`TMPIMAGE13-AUDIT.md` PRESENT at start+end snapshots (15224 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours remaining at its probe
17.887/19.391/17.891, at this lane 17.870/19.375/17.874,
`STALE_CANDIDATE_COUNT 0` stale-0. No tmp re-census and no deletion
this lane (report only; TMPIMAGE13 lane owns that census).

TMPIMAGE12 sibling:
`TMPIMAGE12-AUDIT.md` PRESENT at start+end snapshots (15546 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours 17.925/19.429/17.929 at its
probe, `STALE_CANDIDATE_COUNT 0` stale-0.

STATUS31 sibling (snapshot-or-absent, this lane — landed):
`STATUS31-AUDIT.md` PRESENT at start+end snapshots (35427 B,
snapshot log DOC token; was ABSENT in ASSETS25, landed before this
lane). Its disk token carried: 8832253952 (margin +1390333952 vs
gate at its snapshot, HEAD d70cea05 at its freeze). No STATUS31
re-census this lane beyond listing/stat/readlink tokens above.
STATUS30 sibling:
`STATUS30-AUDIT.md` PRESENT at start+end snapshots (31524 B).
Its disk token carried: 8838713344 (margin +1396793344 vs gate at
its snapshot, HEAD a44c0df1 at its freeze). No STATUS30 re-census
this lane beyond listing/stat/readlink tokens above.
`ASSETS25-AUDIT.md` PRESENT at start+end snapshots (17176 B).
`ASSETS24-AUDIT.md` PRESENT at start+end snapshots (16044 B).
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
`TMPIMAGE11-AUDIT.md` PRESENT at start+end snapshots (15724 B).
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B).
`PUSH111-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; HEAD may advance — see §4).
`PUSH110-AUDIT.md` PRESENT at start+end snapshots (5932 B; was
ABSENT in ASSETS25).
`PUSH109-AUDIT.md` PRESENT at start+end snapshots (6038 B).
`PUSH108-AUDIT.md` PRESENT at start+end snapshots (6028 B).
`PUSH107-AUDIT.md` PRESENT at start+end snapshots (6085 B).
`PUSH106-AUDIT.md` PRESENT at start+end snapshots (6421 B).
`PUSH105-AUDIT.md` PRESENT at start+end snapshots (5906 B).
`PUSH104-AUDIT.md` PRESENT at start+end snapshots (6267 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS25 recorded `d70cea05`
  (token d70cea05; `d70cea05a5043b663fe39578218da6fc434b43ac` full).
- Recorded start snapshot (`logs/phase-assets26-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT b604238, HEAD_FULL
  `b6042383062a6455b8b85cbc05b0f2b918824f1a`, parent
  `d70cea05a5043b663fe39578218da6fc434b43ac` (token d70cea05,
  token d70cea05a5043b663fe39578218da6fc434b43ac), grandparent
  `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` (token cf0de379),
  subject
  `work: push110 record, status30, assets23/24, tmpimage12, hangsynth27 guide42`.
- Recorded end snapshot (`logs/phase-assets26-snapshot-end.log`):
  HEAD_SHORT b604238, HEAD_FULL
  `b6042383062a6455b8b85cbc05b0f2b918824f1a`, parent
  `d70cea05a5043b663fe39578218da6fc434b43ac` (token d70cea05),
  subject
  `work: push110 record, status30, assets23/24, tmpimage12, hangsynth27 guide42`.
- HEAD actual: b604238 at start and end snapshots — advanced
  beyond d70cea05 before this lane (parent d70cea05 PUSH110);
  `PUSH110-AUDIT.md` itself PRESENT at snapshots, while
  `TMPIMAGE13-AUDIT.md` PRESENT this lane (landed, was absent in
  ASSETS25 scope) and `STATUS31-AUDIT.md` PRESENT at snapshots
  (landed, was ABSENT in ASSETS25).
- PUSH111 may land note: PUSH111 may land during/after this lane
  and advance HEAD beyond b604238. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens b604238 +
  b6042383062a6455b8b85cbc05b0f2b918824f1a +
  d70cea05 + d70cea05a5043b663fe39578218da6fc434b43ac (parent) +
  cf0de379 + cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd (grandparent) +
  a44c0df1 + a44c0df +
  049529e9523938a8b7847abbaa2f2c5e4d8ab500 +
  9fec3005707ef52f2b2e74ff91ef5d7262f15b67 +
  cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  at first harness run HEAD_SHORT_LIVE may advance beyond b604238
  if PUSH111 lands after the end snapshot; later live HEAD may
  advance further. Start-snapshot tokens above unchanged
  (TMPIMAGE13-AUDIT.md PRESENT, STATUS31-AUDIT.md PRESENT at
  snapshots); live HEAD printed, not hard-asserted.
  PUSH110 may land note + PUSH109 may land note + PUSH108 may land
  note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets26.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8823496704`, ASSETS25 start
8832724992 delta -9228288 + arithmetic 8823496704-8832724992=-9228288,
ASSETS25 end 8828764160 delta -5267456 + arithmetic
8823496704-8828764160=-5267456, ASSETS24 start 8833503232 delta
-10006528 + arithmetic 8823496704-8833503232=-10006528, ASSETS24 end
8836542464 delta -13045760 + arithmetic 8823496704-8836542464=-13045760,
ASSETS23 start 8841973760 delta -18477056 + arithmetic
8823496704-8841973760=-18477056, ASSETS23 end 8839720960 delta
-16224256 + arithmetic 8823496704-8839720960=-16224256, STATUS31
8832253952 delta -8757248 + arithmetic 8823496704-8832253952=-8757248
+ margin 1390333952, STATUS30 8838713344 delta -15216640 + arithmetic
8823496704-8838713344=-15216640 + margin 1396793344, STATUS29
8842424320 delta -18927616 + arithmetic 8823496704-8842424320=-18927616,
STATUS28 8831356928 delta -7860224 + arithmetic
8823496704-8831356928=-7860224, STATUS27 8863768576 delta -40271872 +
arithmetic 8823496704-8863768576=-40271872, STATUS26 8769126400 delta
+54370304 + arithmetic 8823496704-8769126400=54370304, gate
7441920000 + margin 1381576704 + gate arithmetic
8823496704-7441920000=1381576704 + PASS, end DF 8822689792 delta
-806912 + arithmetic 8822689792-8823496704=-806912 + end margin
1380769792 + arithmetic 8822689792-7441920000=1380769792, mu du
356787644 delta-0 arithmetic 356787644-356787644=0, 1564672 size
token, d70cea05 HEAD token +
d70cea05a5043b663fe39578218da6fc434b43ac full parent token +
b604238 token + b6042383062a6455b8b85cbc05b0f2b918824f1a full token +
cf0de379 token + cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd full grandparent
token + a44c0df1 token + a44c0df token +
049529e9523938a8b7847abbaa2f2c5e4d8ab500 full token +
9fec3005707ef52f2b2e74ff91ef5d7262f15b67 token +
cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 token +
PUSH108 may land note + PUSH109 may land note + PUSH110 may land note
+ PUSH111 may land note, 5b82dc20 audit token + boot12-fd12 full sha,
r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names +
symlink readlink token, each img name, r09rev PRESENT + boot12
PRESENT + boot12-fd12 PRESENT tokens, `TMPIMAGE13-AUDIT.md` PRESENT
token, `STATUS31-AUDIT.md` PRESENT token,
`TMPIMAGE12-AUDIT.md` PRESENT token + `TMPIMAGE11-AUDIT.md` PRESENT
token + 1366644356 HOLD reclaim token + crossings + hours
17.925/19.429/17.929 + 17.907/19.412/17.911 + 17.887/19.391/17.891 +
17.870/19.375/17.874, STALE_CANDIDATE_COUNT 0 stale-0 token,
`STATUS30-AUDIT.md` PRESENT token + 8838713344 token + 1396793344
token, `STATUS29-AUDIT.md` PRESENT token, `STATUS28-AUDIT.md`
PRESENT token, `STATUS27-AUDIT.md` PRESENT token,
`STATUS26-AUDIT.md` PRESENT token, `ASSETS25-AUDIT.md` PRESENT token,
`ASSETS24-AUDIT.md` PRESENT token, `ASSETS23-AUDIT.md` PRESENT token,
`ASSETS22-AUDIT.md` PRESENT token, `ASSETS21-AUDIT.md` PRESENT token,
`ASSETS20-AUDIT.md` PRESENT token, `ASSETS19-AUDIT.md` PRESENT token,
`ASSETS18-AUDIT.md` PRESENT token, `TMPIMAGE10-AUDIT.md` PRESENT token,
`PUSH111-AUDIT.md` ABSENT token, `PUSH110-AUDIT.md` PRESENT token,
`PUSH109-AUDIT.md` PRESENT token, `PUSH108-AUDIT.md` PRESENT token,
`PUSH107-AUDIT.md` PRESENT token, `PUSH106-AUDIT.md` PRESENT token,
`PUSH105-AUDIT.md` PRESENT token, `PUSH104-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE13/STATUS31/
STATUS30/TMPIMAGE12/PUSH111/PUSH110 live presence printed
snapshot-only, not hard-asserted). Live DF and live HEAD printed
snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted
vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets26-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets26/seed-audit.md`, df
  token flipped `DF_FREE 8823496704`->`DF_FREE 8823496705`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets26-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets26-harness-postclean.log`), seed FAIL
  (`logs/phase-assets26-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets26-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets26.py`,
`logs/phase-assets26-*.log`.
