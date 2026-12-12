# ASSETS14 audit — disk + out/ assets snapshot #14 (report only)

Lane ASSETS14. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets14/` (removed at end, verified absent).
Logs: `logs/phase-assets14-*.log`. Harness: `scripts/test-assets14.py`.

Sources read: `ASSETS13-AUDIT.md` (DF start 8891854848 -> end/rebound
8895447040, 15 imgs, feeds symlink, HEAD snapshot 4957a0e2,
PUSH101 c33cb63 snapshot-only note predecessor),
`TMPIMAGE9-AUDIT.md` sibling snapshot-or-absent (HOLD reclaim crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00 drivers2 /
2026-12-12T20:26:51+02:00 pack10, conditional 1366644356 B,
`STALE_CANDIDATE_COUNT 0` stale-0),
`STATUS23-AUDIT.md` sibling snapshot-or-absent (HEAD 4957a0e2,
disk 8894537728).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets14-snapshot.log`, rc0, scratch
`tmp/phase-assets14/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets14-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets14-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:11:05+02:00 start,
2026-12-12T02:11:41+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS13/STATUS23; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets14-snapshot.log`):
DF_FREE 8882987008

Arithmetic: 8882987008-8891854848=-8867840
Arithmetic: 8882987008-8895447040=-12460032
Arithmetic: 8882987008-8894537728=-11550720
Arithmetic: 8882987008-8535220224=347766784
Arithmetic: 8882987008-8531476480=351510528
Arithmetic: 8882987008-7441920000=1441067008
Arithmetic: 8883576832-8882987008=589824
Arithmetic: 8883576832-7441920000=1441656832
Arithmetic: 8883576832-8895447040=-11870208
Arithmetic: 8883576832-8894537728=-10960896

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS14 now (start snapshot) | 8882987008 | — |
| ASSETS13 start baseline | 8891854848 | -8867840 |
| ASSETS13 end/rebound baseline | 8895447040 | -12460032 |
| STATUS23 baseline | 8894537728 | -11550720 |
| ASSETS12 start baseline | 8535220224 | 347766784 |
| Build gate | 7441920000 | +1441067008 margin now |

Gate verdict: live free 8882987008 B ≥ 7441920000 B build gate — PASS,
margin +1441067008 B. Vs ASSETS13 start 8891854848: -8867840 B;
vs ASSETS13 end/rebound 8895447040: -12460032 B; vs STATUS23 8894537728:
-11550720 B (volatile band, concurrent lanes; no per-lane
attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets14-snapshot-end.log`): DF_FREE
8883576832 (start→end 589824 B, still PASS margin +1441656832 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets14-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS13 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS13 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS13 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE9/STATUS23 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS13).

Live names at start snapshot (exact, `logs/phase-assets14-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS13/STATUS23. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets14-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS13 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE9,
now (2026-12-12T02:11+02:00) still before every guard crossing, so
HOLD-not-stale timing unchanged. Depth1 sums below are immediate
regular files only — NOT the deep-tree du sizes (1366644356 B
conditional total carried from TMPIMAGE9, not re-measured this lane,
no walk >2MB sample: no depth1 file >2097152 B found).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE9 probe those were 18.317h / 19.821h / 18.321h future
(18-19h band, drivers2 ~19.8h).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE9 sibling (snapshot-or-absent, this lane):
`TMPIMAGE9-AUDIT.md` PRESENT at start+end snapshots (14604 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours remaining 18.317/19.821/18.321,
`STALE_CANDIDATE_COUNT 0` stale-0. No tmp re-census and no deletion
this lane (report only; TMPIMAGE9 owns that census).

STATUS23 sibling:
`STATUS23-AUDIT.md` PRESENT at start+end snapshots (28906 B,
snapshot log DOC token). Its disk token carried: 8894537728
(margin +1452617728 vs gate at its snapshot). No STATUS23
re-census this lane beyond listing/stat/readlink tokens above.
`ASSETS13-AUDIT.md` PRESENT at start+end snapshots (10461 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH101 `c33cb63` (c33cb63 token;
  full `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`).
- Recorded start snapshot (`logs/phase-assets14-snapshot.log`):
  HEAD_SHORT c33cb63, HEAD_FULL
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`, subject
  `work: webpit1 exact PIT, hangsynth20, status22, health34 clean, push100 record`.
- PUSH102 may land note: PUSH102 may land during/after this lane and
  advance HEAD beyond c33cb63. End snapshot HEAD identical: c33cb63.
  Live HEAD is printed snapshot-only by the harness, not hard-asserted
  (volatile under concurrent push lanes). Token c33cb63 carried above.

## Harness / seed / cleanup

`scripts/test-assets14.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8882987008`, ASSETS13 start
8891854848 delta -8867840 + arithmetic 8882987008-8891854848=-8867840,
ASSETS13 end/rebound 8895447040 delta -12460032 + arithmetic
8882987008-8895447040=-12460032, STATUS23 8894537728 delta -11550720 +
arithmetic 8882987008-8894537728=-11550720, gate 7441920000 + margin
1441067008 + gate arithmetic 8882987008-7441920000=1441067008 + PASS,
end DF 8883576832 delta 589824 + arithmetic 8883576832-8882987008=589824 +
end margin 1441656832 + arithmetic 8883576832-7441920000=1441656832,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0, 1564672 size
token, c33cb63 HEAD start token + c33cb634b9b46a817c299c46d4bbd1c5ae936d6d
full HEAD token + PUSH102 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token,
each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT
tokens, `TMPIMAGE9-AUDIT.md` PRESENT token + 1366644356 HOLD reclaim
token + crossings, STALE_CANDIDATE_COUNT 0 stale-0 token,
`STATUS23-AUDIT.md` PRESENT token + 8894537728 token,
`ASSETS13-AUDIT.md` PRESENT token, reclaim dirs PRESENT tokens +
depth1_file_sum=16173 / depth1_file_sum=0 tokens),
live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12
stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c
symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs
present isdir). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets14-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets14/seed-audit.md`, df
  token flipped `DF_FREE 8882987008`->`DF_FREE 8882987009`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets14-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets14-harness-postclean.log`), seed FAIL
  (`logs/phase-assets14-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets14-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets14.py`,
`logs/phase-assets14-*.log`.
