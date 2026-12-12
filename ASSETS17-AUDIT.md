# ASSETS17 audit — disk + out/ assets snapshot #17 (report only)

Lane ASSETS17. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets17/` (removed at end, verified absent).
Logs: `logs/phase-assets17-*.log`. Harness: `scripts/test-assets17.py`.

Sources read: `ASSETS16-AUDIT.md` (DF 8870825984→8869265408, HEAD
bf52108b snapshot live 47a4417 PUSH104, 15 imgs, feeds 2+symlink,
reclaim trio present HOLD),
`TMPIMAGE10-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
14699 B, HOLD crossings 2026-12-12T20:26:37+02:00 fd10 /
2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00
pack10, 18.160h/19.664h/18.164h remaining at its 02:17:01 probe,
conditional 1366644356 B, `STALE_CANDIDATE_COUNT 0` stale-0),
`STATUS26-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
32013 B, HEAD bf52108 at its snapshot, disk 8769126400).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets17-snapshot.log`, rc0, scratch
`tmp/phase-assets17/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets17-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets17-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:20:04+02:00 start,
2026-12-12T02:20:10+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS16/STATUS26; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets17-snapshot.log`):
DF_FREE 8862298112

Arithmetic: 8862298112-8870825984=-8527872
Arithmetic: 8862298112-8869265408=-6967296
Arithmetic: 8862298112-8769126400=93171712
Arithmetic: 8862298112-8880013312=-17715200
Arithmetic: 8864305152-8862298112=2007040
Arithmetic: 8862298112-7441920000=1420378112
Arithmetic: 8864305152-7441920000=1422385152

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS17 now (start snapshot) | 8862298112 | — |
| ASSETS16 start baseline | 8870825984 | -8527872 |
| ASSETS16 end baseline | 8869265408 | -6967296 |
| STATUS26 baseline | 8769126400 | +93171712 |
| STATUS25 baseline | 8880013312 | -17715200 |
| Build gate | 7441920000 | +1420378112 margin now |

Gate verdict: live free 8862298112 B ≥ 7441920000 B build gate — PASS,
margin +1420378112 B. Vs ASSETS16 start 8870825984: -8527872 B;
vs ASSETS16 end 8869265408: -6967296 B; vs STATUS26 8769126400:
+93171712 B; vs STATUS25 8880013312: -17715200 B (volatile band,
concurrent lanes; no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets17-snapshot-end.log`): DF_FREE
8864305152 (start→end +2007040 B, still PASS margin +1422385152 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets17-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS16 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS16 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS16 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE10/STATUS26 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS16).

Live names at start snapshot (exact, `logs/phase-assets17-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS16/STATUS26. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets17-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS16 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE10,
now (2026-12-12T02:20+02:00) still before every guard crossing, so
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

STATUS26 sibling:
`STATUS26-AUDIT.md` PRESENT at start+end snapshots (32013 B,
snapshot log DOC token). Its disk token carried: 8769126400
(margin +1327206400 vs gate at its snapshot). No STATUS26
re-census this lane beyond listing/stat/readlink tokens above.
`ASSETS16-AUDIT.md` PRESENT at start+end snapshots (10977 B).
`STATUS25-AUDIT.md` PRESENT at start+end snapshots (32147 B).
`PUSH103-AUDIT.md` PRESENT at start+end snapshots (6146 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH104 `47a4417` (47a4417 token;
  full `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` verified below).
- Recorded start snapshot (`logs/phase-assets17-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 47a4417, HEAD_FULL
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`, subject
  `work: shafix47 census204 guide39 fix, shafix48 status22 hangsynth20 fixes, hangsynth21, status25, push103 record`.
- PUSH105 may land note: PUSH105 may land during/after this lane and
  advance HEAD beyond 47a4417. End snapshot HEAD identical: 47a4417.
  Live HEAD is printed snapshot-only by the harness, not hard-asserted
  (volatile under concurrent push lanes). Token 47a4417 carried above.

## Harness / seed / cleanup

`scripts/test-assets17.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8862298112`, ASSETS16 start
8870825984 delta -8527872 + arithmetic 8862298112-8870825984=-8527872,
ASSETS16 end 8869265408 delta -6967296 + arithmetic
8862298112-8869265408=-6967296, STATUS26 8769126400 delta +93171712 +
arithmetic 8862298112-8769126400=93171712, STATUS25 8880013312 delta
-17715200 + arithmetic 8862298112-8880013312=-17715200, gate 7441920000
+ margin 1420378112 + gate arithmetic 8862298112-7441920000=1420378112 +
PASS, end DF 8864305152 delta +2007040 + arithmetic
8864305152-8862298112=2007040 + end margin 1422385152 + arithmetic
8864305152-7441920000=1422385152, mu du 356787644 delta-0 arithmetic
356787644-356787644=0, 1564672 size token, 47a4417 HEAD start token +
47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e full HEAD token + PUSH105 may
land note, PUSH104 `47a4417` token, 5b82dc20 audit token + boot12-fd12
full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed
names + symlink readlink token, each img name, r09rev PRESENT +
boot12 PRESENT + boot12-fd12 PRESENT tokens, `TMPIMAGE10-AUDIT.md`
PRESENT token + 1366644356 HOLD reclaim token + crossings,
STALE_CANDIDATE_COUNT 0 stale-0 token, `STATUS26-AUDIT.md` PRESENT
token + 8769126400 token, `ASSETS16-AUDIT.md` PRESENT token,
`STATUS25-AUDIT.md` PRESENT token, `PUSH103-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0
tokens), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12
stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present
isdir). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`,
`HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets17-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets17/seed-audit.md`, df
  token flipped `DF_FREE 8862298112`->`DF_FREE 8862298113`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets17-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets17-harness-postclean.log`), seed FAIL
  (`logs/phase-assets17-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets17-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets17.py`,
`logs/phase-assets17-*.log`.
