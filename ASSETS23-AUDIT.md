# ASSETS23 audit — disk + out/ assets snapshot #23 (report only)

Lane ASSETS23. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets23/` (removed at end, verified absent).
Logs: `logs/phase-assets23-*.log`. Harness: `scripts/test-assets23.py`.

Sources read: `ASSETS22-AUDIT.md` (DF 8843567104→8843415552 start→end,
HEAD 049529e→a44c0df PUSH108 landed after its snapshots, 15 imgs,
feeds 2+symlink, reclaim trio present HOLD, mu du 356787644),
`TMPIMAGE11-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
15724 B, HOLD crossings 2026-12-12T20:26:37+02:00 fd10 /
2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 18.047h/19.551h/18.051h remaining at its 02:23:46 probe,
conditional 1366644356 B, `STALE_CANDIDATE_COUNT 0` stale-0),
`STATUS29-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
42577 B at snapshot, HEAD 049529e at its freeze, disk 8842424320,
margin +1400504320).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets23-snapshot.log`, rc0, scratch
`tmp/phase-assets23/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets23-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets23-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:29:07+02:00 start,
2026-12-12T02:29:13+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS22/STATUS29; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets23-snapshot.log`):
DF_FREE 8841973760

Arithmetic: 8841973760-8843567104=-1593344
Arithmetic: 8841973760-8843415552=-1441792
Arithmetic: 8841973760-8843517952=-1544192
Arithmetic: 8841973760-8843284480=-1310720
Arithmetic: 8841973760-8848261120=-6287360
Arithmetic: 8841973760-8847491072=-5517312
Arithmetic: 8841973760-8842424320=-450560
Arithmetic: 8841973760-8831356928=10616832
Arithmetic: 8841973760-8863768576=-21794816
Arithmetic: 8841973760-8769126400=72847360
Arithmetic: 8839720960-8841973760=-2252800
Arithmetic: 8841973760-7441920000=1400053760
Arithmetic: 8839720960-7441920000=1397800960

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS23 now (start snapshot) | 8841973760 | — |
| ASSETS22 start baseline | 8843567104 | -1593344 |
| ASSETS22 end baseline | 8843415552 | -1441792 |
| ASSETS21 start baseline | 8843517952 | -1544192 |
| ASSETS21 end baseline | 8843284480 | -1310720 |
| ASSETS20 start baseline | 8848261120 | -6287360 |
| ASSETS20 end baseline | 8847491072 | -5517312 |
| STATUS29 baseline | 8842424320 | -450560 |
| STATUS28 baseline | 8831356928 | +10616832 |
| STATUS27 baseline | 8863768576 | -21794816 |
| STATUS26 baseline | 8769126400 | +72847360 |
| Build gate | 7441920000 | +1400053760 margin now |

Gate verdict: live free 8841973760 B ≥ 7441920000 B build gate — PASS,
margin +1400053760 B. Vs ASSETS22 start 8843567104: -1593344 B;
vs ASSETS22 end 8843415552: -1441792 B; vs ASSETS21 start
8843517952: -1544192 B; vs ASSETS21 end 8843284480: -1310720 B;
vs ASSETS20 start 8848261120: -6287360 B; vs ASSETS20 end
8847491072: -5517312 B; vs STATUS29 8842424320: -450560 B;
vs STATUS28 8831356928: +10616832 B; vs STATUS27 8863768576:
-21794816 B; vs STATUS26 8769126400: +72847360 B (volatile band,
concurrent lanes; no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets23-snapshot-end.log`): DF_FREE
8839720960 (start→end -2252800 B, still PASS margin +1397800960 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets23-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS22 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS22 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS22 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE11/STATUS29 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS22).

Live names at start snapshot (exact, `logs/phase-assets23-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS22/STATUS29. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets23-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS22 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE11,
now (2026-12-12T02:29+02:00) still before every guard crossing, so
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

STATUS29 sibling:
`STATUS29-AUDIT.md` PRESENT at start+end snapshots (42577 B,
snapshot log DOC token). Its disk token carried: 8842424320
(margin +1400504320 vs gate at its snapshot, HEAD 049529e at its
freeze). No STATUS29 re-census this lane beyond listing/stat/readlink
tokens above.
`ASSETS22-AUDIT.md` PRESENT at start+end snapshots (14428 B).
`ASSETS21-AUDIT.md` PRESENT at start+end snapshots (13766 B).
`ASSETS20-AUDIT.md` PRESENT at start+end snapshots (12600 B).
`ASSETS19-AUDIT.md` PRESENT at start+end snapshots (11731 B).
`ASSETS18-AUDIT.md` PRESENT at start+end snapshots (11869 B).
`STATUS28-AUDIT.md` PRESENT at start+end snapshots (35132 B).
`STATUS27-AUDIT.md` PRESENT at start+end snapshots (34483 B).
`STATUS26-AUDIT.md` PRESENT at start+end snapshots (32013 B).
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B).
`PUSH109-AUDIT.md` ABSENT at start+end snapshots (none, snapshot log).
`PUSH108-AUDIT.md` PRESENT at start+end snapshots (6028 B).
`PUSH107-AUDIT.md` PRESENT at start+end snapshots (6085 B).
`PUSH106-AUDIT.md` PRESENT at start+end snapshots (6421 B).
`PUSH105-AUDIT.md` PRESENT at start+end snapshots (5906 B).
`PUSH104-AUDIT.md` PRESENT at start+end snapshots (6267 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH108 `a44c0df` (token a44c0df;
  full `a44c0df1e006649f9793c61c4b75dedd2299fe07` token below).
- Recorded start snapshot (`logs/phase-assets23-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT a44c0df, HEAD_FULL
  `a44c0df1e006649f9793c61c4b75dedd2299fe07`, parent
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500` (token 049529e), subject
  `work: status28, health41/42 clean, devsess1 sequence spec, assets17, push107 record`.
- Recorded end snapshot (`logs/phase-assets23-snapshot-end.log`):
  HEAD_SHORT a44c0df, HEAD_FULL
  `a44c0df1e006649f9793c61c4b75dedd2299fe07`, parent
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500` (token 049529e), subject
  `work: status28, health41/42 clean, devsess1 sequence spec, assets17, push107 record`.
- HEAD actual: a44c0df at start and end snapshots — PUSH108 commit
  already landed before this lane (parent 049529e PUSH107;
  `PUSH108 may land` was the ASSETS22-era note, superseded here:
  it landed as a44c0df between ASSETS22 snapshots);
  `PUSH108-AUDIT.md` itself PRESENT this lane (6028 B, was ABSENT
  in ASSETS22), while `PUSH109-AUDIT.md` ABSENT at snapshots.
- PUSH109 may land note: PUSH109 may land during/after this lane
  and advance HEAD beyond a44c0df. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens a44c0df + 049529e (parent) +
  9fec3005 (grandparent, full
  `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`) +
  cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  at first harness run HEAD_SHORT_LIVE may advance beyond a44c0df
  if PUSH109 lands after the end snapshot; later live HEAD may
  advance further. Start-snapshot tokens above unchanged
  (PUSH109-AUDIT.md ABSENT at snapshots); live HEAD printed, not
  hard-asserted.

## Harness / seed / cleanup

`scripts/test-assets23.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8841973760`, ASSETS22 start
8843567104 delta -1593344 + arithmetic 8841973760-8843567104=-1593344,
ASSETS22 end 8843415552 delta -1441792 + arithmetic
8841973760-8843415552=-1441792, ASSETS21 start 8843517952 delta
-1544192 + arithmetic 8841973760-8843517952=-1544192, ASSETS21 end
8843284480 delta -1310720 + arithmetic 8841973760-8843284480=-1310720,
ASSETS20 start 8848261120 delta -6287360 + arithmetic
8841973760-8848261120=-6287360, ASSETS20 end 8847491072 delta
-5517312 + arithmetic 8841973760-8847491072=-5517312, STATUS29
8842424320 delta -450560 + arithmetic 8841973760-8842424320=-450560,
STATUS28 8831356928 delta +10616832 + arithmetic
8841973760-8831356928=10616832, STATUS27 8863768576 delta
-21794816 + arithmetic 8841973760-8863768576=-21794816, STATUS26
8769126400 delta +72847360 + arithmetic 8841973760-8769126400=72847360,
gate 7441920000 + margin 1400053760 + gate arithmetic
8841973760-7441920000=1400053760 + PASS, end DF 8839720960 delta
-2252800 + arithmetic 8839720960-8841973760=-2252800 + end margin
1397800960 + arithmetic 8839720960-7441920000=1397800960,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0, 1564672 size
token, a44c0df HEAD token + a44c0df1e006649f9793c61c4b75dedd2299fe07
full token + 049529e parent token +
049529e9523938a8b7847abbaa2f2c5e4d8ab500 full parent token +
9fec3005707ef52f2b2e74ff91ef5d7262f15b67 grandparent token +
cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 token +
PUSH108 may land note + PUSH109 may land note,
PUSH108 `a44c0df` token, 5b82dc20 audit token + boot12-fd12 full sha,
r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names +
symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT +
boot12-fd12 PRESENT tokens, `TMPIMAGE11-AUDIT.md` PRESENT token +
1366644356 HOLD reclaim token + crossings + hours 18.047/19.551/18.051,
STALE_CANDIDATE_COUNT 0 stale-0 token, `STATUS29-AUDIT.md` PRESENT token +
8842424320 token + 1400504320 token, `STATUS28-AUDIT.md` PRESENT token,
`STATUS27-AUDIT.md` PRESENT token, `STATUS26-AUDIT.md` PRESENT token,
`ASSETS22-AUDIT.md` PRESENT token, `ASSETS21-AUDIT.md` PRESENT token,
`ASSETS20-AUDIT.md` PRESENT token, `ASSETS19-AUDIT.md` PRESENT token,
`ASSETS18-AUDIT.md` PRESENT token, `TMPIMAGE10-AUDIT.md` PRESENT token,
`PUSH109-AUDIT.md` ABSENT token, `PUSH108-AUDIT.md` PRESENT token,
`PUSH107-AUDIT.md` PRESENT token, `PUSH106-AUDIT.md` PRESENT token,
`PUSH105-AUDIT.md` PRESENT token, `PUSH104-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0
tokens), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12
stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present
isdir). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`,
`HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets23-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets23/seed-audit.md`, df
  token flipped `DF_FREE 8841973760`->`DF_FREE 8841973761`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets23-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets23-harness-postclean.log`), seed FAIL
  (`logs/phase-assets23-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets23-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets23.py`,
`logs/phase-assets23-*.log`.
