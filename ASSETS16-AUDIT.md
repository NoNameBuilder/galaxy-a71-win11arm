# ASSETS16 audit — disk + out/ assets snapshot #16 (report only)

Lane ASSETS16. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets16/` (removed at end, verified absent).
Logs: `logs/phase-assets16-*.log`. Harness: `scripts/test-assets16.py`.

Sources read: `ASSETS15-AUDIT.md` (DF 8877895680→8880025600, HEAD
a26d8dfe snapshot live bf52108 PUSH103, 15 imgs, feeds 2+symlink,
reclaim trio present HOLD),
`TMPIMAGE10-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
14699 B, HOLD crossings 2026-12-12T20:26:37+02:00 fd10 /
2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 18.160h/19.664h/18.164h remaining at its 02:17:01 probe,
conditional 1366644356 B, `STALE_CANDIDATE_COUNT 0` stale-0),
`STATUS25-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
32147 B, HEAD a26d8df at its snapshot, disk 8880013312).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets16-snapshot.log`, rc0, scratch
`tmp/phase-assets16/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets16-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets16-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:17:41+02:00 start,
2026-12-12T02:17:47+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS15/STATUS25; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets16-snapshot.log`):
DF_FREE 8870825984

Arithmetic: 8870825984-8877895680=-7069696
Arithmetic: 8870825984-8880025600=-9199616
Arithmetic: 8870825984-8880013312=-9187328
Arithmetic: 8870825984-8889159680=-18333696
Arithmetic: 8870825984-8894537728=-23711744
Arithmetic: 8869265408-8870825984=-1560576
Arithmetic: 8869265408-7441920000=1427345408
Arithmetic: 8870825984-7441920000=1428905984

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS16 now (start snapshot) | 8870825984 | — |
| ASSETS15 start baseline | 8877895680 | -7069696 |
| ASSETS15 end baseline | 8880025600 | -9199616 |
| STATUS25 baseline | 8880013312 | -9187328 |
| STATUS24 baseline | 8889159680 | -18333696 |
| STATUS23 baseline | 8894537728 | -23711744 |
| Build gate | 7441920000 | +1428905984 margin now |

Gate verdict: live free 8870825984 B ≥ 7441920000 B build gate — PASS,
margin +1428905984 B. Vs ASSETS15 start 8877895680: -7069696 B;
vs ASSETS15 end 8880025600: -9199616 B; vs STATUS25 8880013312:
-9187328 B; vs STATUS24 8889159680: -18333696 B (volatile band,
concurrent lanes; no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets16-snapshot-end.log`): DF_FREE
8869265408 (start→end -1560576 B, still PASS margin +1427345408 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets16-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS15 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS15 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS15 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE10/STATUS25 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS15).

Live names at start snapshot (exact, `logs/phase-assets16-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS15/STATUS25. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets16-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS15 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE10,
now (2026-12-12T02:17+02:00) still before every guard crossing, so
HOLD-not-stale timing unchanged. Depth1 sums below are immediate
regular files only — NOT the deep-tree du sizes (1366644356 B
conditional total carried from TMPIMAGE10, not re-measured this lane,
no walk >2MB sample: no depth1 file >2097152 B found).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE10 probe those were 18.160h / 19.664h / 18.164h future
(18-19h band, drivers2 ~19.7h).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE10 sibling (snapshot-or-absent, this lane):
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours remaining 18.160/19.664/18.164,
`STALE_CANDIDATE_COUNT 0` stale-0. No tmp re-census and no deletion
this lane (report only; TMPIMAGE10 owns that census).

STATUS25 sibling:
`STATUS25-AUDIT.md` PRESENT at start+end snapshots (32147 B,
snapshot log DOC token). Its disk token carried: 8880013312
(margin +1438093312 vs gate at its snapshot). No STATUS25
re-census this lane beyond listing/stat/readlink tokens above.
`ASSETS15-AUDIT.md` PRESENT at start+end snapshots (11010 B).
`PUSH103-AUDIT.md` PRESENT at start+end snapshots (6146 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH103 `bf52108b` (bf52108b token;
  full `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`).
- Recorded start snapshot (`logs/phase-assets16-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT bf52108, HEAD_FULL
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`, subject
  `work: status24, health36 guide40 edges, assets13, push102 record`.
- PUSH104 may land note: PUSH104 may land during/after this lane and
  advance HEAD beyond bf52108. End snapshot HEAD identical: bf52108.
  Live HEAD is printed snapshot-only by the harness, not hard-asserted
  (volatile under concurrent push lanes). Token bf52108b carried above.

## Harness / seed / cleanup

`scripts/test-assets16.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8870825984`, ASSETS15 start
8877895680 delta -7069696 + arithmetic 8870825984-8877895680=-7069696,
ASSETS15 end 8880025600 delta -9199616 + arithmetic
8870825984-8880025600=-9199616, STATUS25 8880013312 delta -9187328 +
arithmetic 8870825984-8880013312=-9187328, STATUS24 8889159680 delta
-18333696 + arithmetic 8870825984-8889159680=-18333696, gate 7441920000
+ margin 1428905984 + gate arithmetic 8870825984-7441920000=1428905984 +
PASS, end DF 8869265408 delta -1560576 + arithmetic
8869265408-8870825984=-1560576 + end margin 1427345408 + arithmetic
8869265408-7441920000=1427345408, mu du 356787644 delta-0 arithmetic
356787644-356787644=0, 1564672 size token, bf52108b HEAD start token +
bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82 full HEAD token + PUSH104 may
land note, PUSH103 `bf52108b` token, 5b82dc20 audit token + boot12-fd12
full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed
names + symlink readlink token, each img name, r09rev PRESENT +
boot12 PRESENT + boot12-fd12 PRESENT tokens, `TMPIMAGE10-AUDIT.md`
PRESENT token + 1366644356 HOLD reclaim token + crossings,
STALE_CANDIDATE_COUNT 0 stale-0 token, `STATUS25-AUDIT.md` PRESENT
token + 8880013312 token, `ASSETS15-AUDIT.md` PRESENT token,
`PUSH103-AUDIT.md` PRESENT token, reclaim dirs PRESENT tokens +
depth1_file_sum=16173 / depth1_file_sum=0 tokens), live checks (live
img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672
listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present
isdir). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`,
`HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets16-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets16/seed-audit.md`, df
  token flipped `DF_FREE 8870825984`->`DF_FREE 8870825985`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets16-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets16-harness-postclean.log`), seed FAIL
  (`logs/phase-assets16-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets16-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets16.py`,
`logs/phase-assets16-*.log`.
