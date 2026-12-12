# ASSETS21 audit — disk + out/ assets snapshot #21 (report only)

Lane ASSETS21. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets21/` (removed at end, verified absent).
Logs: `logs/phase-assets21-*.log`. Harness: `scripts/test-assets21.py`.

Sources read: `ASSETS20-AUDIT.md` (DF 8848261120→8847491072 start→end,
HEAD 9fec300 PUSH106 start snapshot, 15 imgs, feeds 2+symlink,
reclaim trio present HOLD, mu du 356787644),
`TMPIMAGE11-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
15724 B, HOLD crossings 2026-12-12T20:26:37+02:00 fd10 /
2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 18.047h/19.551h/18.051h remaining at its 02:23:46 probe,
conditional 1366644356 B, `STALE_CANDIDATE_COUNT 0` stale-0),
`STATUS28-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
35132 B at snapshot, HEAD cfaed56c at its freeze, disk 8831356928,
margin +1389436928).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets21-snapshot.log`, rc0, scratch
`tmp/phase-assets21/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets21-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets21-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:25:59+02:00 start,
2026-12-12T02:26:04+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS20/STATUS28; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets21-snapshot.log`):
DF_FREE 8843517952

Arithmetic: 8843517952-8848261120=-4743168
Arithmetic: 8843517952-8847491072=-3973120
Arithmetic: 8843517952-8854929408=-11411456
Arithmetic: 8843517952-8856010752=-12492800
Arithmetic: 8843517952-8831356928=12161024
Arithmetic: 8843517952-8863768576=-20250624
Arithmetic: 8843517952-8769126400=74391552
Arithmetic: 8843284480-8843517952=-233472
Arithmetic: 8843517952-7441920000=1401597952
Arithmetic: 8843284480-7441920000=1401364480

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS21 now (start snapshot) | 8843517952 | — |
| ASSETS20 start baseline | 8848261120 | -4743168 |
| ASSETS20 end baseline | 8847491072 | -3973120 |
| ASSETS19 start baseline | 8854929408 | -11411456 |
| ASSETS19 end baseline | 8856010752 | -12492800 |
| STATUS28 baseline | 8831356928 | +12161024 |
| STATUS27 baseline | 8863768576 | -20250624 |
| STATUS26 baseline | 8769126400 | +74391552 |
| Build gate | 7441920000 | +1401597952 margin now |

Gate verdict: live free 8843517952 B ≥ 7441920000 B build gate — PASS,
margin +1401597952 B. Vs ASSETS20 start 8848261120: -4743168 B;
vs ASSETS20 end 8847491072: -3973120 B; vs ASSETS19 start
8854929408: -11411456 B; vs ASSETS19 end 8856010752: -12492800 B;
vs STATUS28 8831356928: +12161024 B; vs STATUS27 8863768576:
-20250624 B; vs STATUS26 8769126400: +74391552 B (volatile band,
concurrent lanes; no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets21-snapshot-end.log`): DF_FREE
8843284480 (start→end -233472 B, still PASS margin +1401364480 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets21-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS20 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS20 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS20 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE11/STATUS28 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS20).

Live names at start snapshot (exact, `logs/phase-assets21-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS20/STATUS28. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets21-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS20 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE11,
now (2026-12-12T02:25+02:00) still before every guard crossing, so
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
At TMPIMAGE11 probe those were 18.047h / 19.551h / 18.051h future
(18-19h band, drivers2 ~19.6h).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE11 sibling (snapshot-or-absent, this lane):
`TMPIMAGE11-AUDIT.md` PRESENT at start+end snapshots (15724 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours remaining 18.047/19.551/18.051,
`STALE_CANDIDATE_COUNT 0` stale-0. No tmp re-census and no deletion
this lane (report only; TMPIMAGE11 owns that census).

STATUS28 sibling:
`STATUS28-AUDIT.md` PRESENT at start+end snapshots (35132 B,
snapshot log DOC token). Its disk token carried: 8831356928
(margin +1389436928 vs gate at its snapshot). No STATUS28
re-census this lane beyond listing/stat/readlink tokens above.
`ASSETS20-AUDIT.md` PRESENT at start+end snapshots (12600 B).
`ASSETS19-AUDIT.md` PRESENT at start+end snapshots (11731 B).
`ASSETS18-AUDIT.md` PRESENT at start+end snapshots (11869 B).
`STATUS27-AUDIT.md` PRESENT at start+end snapshots (34483 B).
`STATUS26-AUDIT.md` PRESENT at start+end snapshots (32013 B).
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B).
`PUSH107-AUDIT.md` ABSENT at start+end snapshots (none, snapshot log).
`PUSH106-AUDIT.md` PRESENT at start+end snapshots (6421 B).
`PUSH105-AUDIT.md` PRESENT at start+end snapshots (5906 B).
`PUSH104-AUDIT.md` PRESENT at start+end snapshots (6267 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH106 `9fec3005` (token 9fec3005;
  full `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` token below).
- Recorded start snapshot (`logs/phase-assets21-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 9fec300, HEAD_FULL
  `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`, parent
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (token cfaed56c), subject
  `work: webstock1 slot-order proven, status26/27, health38 clean, assets15/16, push105 record`.
- Recorded end snapshot (`logs/phase-assets21-snapshot-end.log`):
  HEAD_SHORT 049529e, HEAD_FULL
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500`, parent
  `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` (token 9fec3005), subject
  `work: guide41 stock slot map, release22 webstock, hangsynth24, health40/41 clean, push106 record`.
- HEAD actual: 9fec300 at start snapshot, 049529e at end snapshot —
  PUSH107 commit has landed between start and end snapshots since
  ASSETS20 (parent 9fec3005 PUSH106); `PUSH107-AUDIT.md` itself
  ABSENT at snapshots (audit file not yet in tree), while
  `PUSH106-AUDIT.md` PRESENT this lane (was ABSENT in ASSETS20).
- PUSH107 may land note (ASSETS20 form, superseded here): PUSH107 may land
  was the ASSETS20-era note; this lane it has landed as 049529e above.
  Successor note: PUSH108 may land during/after this lane and advance
  HEAD beyond 049529e. Live HEAD is printed snapshot-only by the
  harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens 9fec3005 + 049529e + cfaed56 (grandparent) carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  printed at harness run; if it differs from 049529e that is a successor
  push landing after the end snapshot, parent
  049529e9523938a8b7847abbaa2f2c5e4d8ab500 or later. Start-snapshot
  tokens above unchanged; live HEAD printed, not hard-asserted.

## Harness / seed / cleanup

`scripts/test-assets21.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8843517952`, ASSETS20 start
8848261120 delta -4743168 + arithmetic 8843517952-8848261120=-4743168,
ASSETS20 end 8847491072 delta -3973120 + arithmetic
8843517952-8847491072=-3973120, ASSETS19 start 8854929408 delta
-11411456 + arithmetic 8843517952-8854929408=-11411456, ASSETS19 end
8856010752 delta -12492800 + arithmetic
8843517952-8856010752=-12492800, STATUS28 8831356928 delta +12161024 +
arithmetic 8843517952-8831356928=12161024, STATUS27 8863768576 delta
-20250624 + arithmetic 8843517952-8863768576=-20250624, STATUS26
8769126400 delta +74391552 + arithmetic
8843517952-8769126400=74391552, gate 7441920000 + margin 1401597952 +
gate arithmetic 8843517952-7441920000=1401597952 + PASS, end DF
8843284480 delta -233472 + arithmetic 8843284480-8843517952=-233472 +
end margin 1401364480 + arithmetic 8843284480-7441920000=1401364480,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0, 1564672 size
token, 9fec3005 HEAD token + 9fec300 full token +
9fec3005707ef52f2b2e74ff91ef5d7262f15b67 full token + 049529e end HEAD
token + 049529e9523938a8b7847abbaa2f2c5e4d8ab500 full end token +
cfaed56 parent/grandparent token + PUSH107 may land note + PUSH108 may land note,
PUSH106 `9fec3005` token, 5b82dc20 audit token + boot12-fd12 full sha,
r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names +
symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT +
boot12-fd12 PRESENT tokens, `TMPIMAGE11-AUDIT.md` PRESENT token +
1366644356 HOLD reclaim token + crossings + hours 18.047/19.551/18.051,
STALE_CANDIDATE_COUNT 0 stale-0 token, `STATUS28-AUDIT.md` PRESENT token +
8831356928 token, `STATUS27-AUDIT.md` PRESENT token, `STATUS26-AUDIT.md` PRESENT token,
`ASSETS20-AUDIT.md` PRESENT token, `ASSETS19-AUDIT.md` PRESENT token,
`ASSETS18-AUDIT.md` PRESENT token, `TMPIMAGE10-AUDIT.md` PRESENT token,
`PUSH107-AUDIT.md` ABSENT token, `PUSH106-AUDIT.md` PRESENT token,
`PUSH105-AUDIT.md` PRESENT token, `PUSH104-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0
tokens), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12
stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present
isdir). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`,
`HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets21-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets21/seed-audit.md`, df
  token flipped `DF_FREE 8843517952`->`DF_FREE 8843517953`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets21-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets21-harness-postclean.log`), seed FAIL
  (`logs/phase-assets21-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets21-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets21.py`,
`logs/phase-assets21-*.log`.
