# ASSETS49 audit — disk + out/ assets snapshot #49 (report only)

Lane ASSETS49. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets49/` (removed at end, verified absent).
Logs: `logs/phase-assets49-*.log`. Harness: `scripts/test-assets49.py`.

Sources read: `ASSETS48-AUDIT.md` (DF 8990584832 start / 8990281728 end,
margin +1548664832 start / +1548361728 end,
HEAD ce99d7d2 PUSH135 snapshot live 21f5222, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE39-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 18181 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B,
stale-0, probe DF_FREE_LIVE 8989331456 at
2026-12-12T03:26:14+02:00, margin +1547411456),
`STATUS47-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 44156 B; live DF 8989274112 margin +1547354112,
HEAD ce99d7d2 at its freeze).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets49-snapshot.log`, rc0, scratch
`tmp/phase-assets49/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets49-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets49-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:27:42+02:00 start,
2026-12-12T03:27:47+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS48; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets49-snapshot.log`):
DF_FREE 8992010240

Arithmetic: 8992010240-8990584832=1425408
Arithmetic: 8992010240-8990281728=1728512
Arithmetic: 8992010240-8989331456=2678784
Arithmetic: 8992010240-8993738752=-1728512
Arithmetic: 8992010240-8996335616=-4325376
Arithmetic: 8992010240-9004142592=-12132352
Arithmetic: 8992010240-8999919616=-7909376
Arithmetic: 8992010240-8961613824=30396416
Arithmetic: 8992010240-8989274112=2736128
Arithmetic: 8992010240-8989257728=2752512
Arithmetic: 8992010240-9000046592=-8036352
Arithmetic: 8992010240-9012002816=-19992576
Arithmetic: 8992010240-9002307584=-10297344
Arithmetic: 8992010240-9001795584=-9785344
Arithmetic: 8992010240-9004843008=-12832768
Arithmetic: 8992010240-9005064192=-13053952
Arithmetic: 8992010240-9015201792=-23191552
Arithmetic: 8992010240-7441920000=1550090240
Arithmetic: 8991600640-8992010240=-409600
Arithmetic: 8991600640-8990584832=1015808
Arithmetic: 8991600640-8990281728=1318912
Arithmetic: 8991600640-8989331456=2269184
Arithmetic: 8991600640-8993738752=-2138112
Arithmetic: 8991600640-7441920000=1549680640
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS49 now (start snapshot) | 8992010240 | — |
| ASSETS48 start baseline | 8990584832 | +1425408 |
| ASSETS48 end baseline | 8990281728 | +1728512 |
| TMPIMAGE39 probe baseline | 8989331456 | +2678784 |
| TMPIMAGE38 probe baseline | 8993738752 | -1728512 |
| TMPIMAGE37 probe baseline | 8996335616 | -4325376 |
| TMPIMAGE36 probe baseline | 9004142592 | -12132352 |
| ASSETS47 start baseline | 8999919616 | -7909376 |
| ASSETS47 end baseline | 8961613824 | +30396416 |
| STATUS47 live baseline | 8989274112 | +2736128 |
| STATUS47 end baseline | 8989257728 | +2752512 |
| STATUS46 live baseline | 9000046592 | -8036352 |
| STATUS45 live baseline | 9012002816 | -19992576 |
| ASSETS46 start baseline | 9002307584 | -10297344 |
| ASSETS46 end baseline | 9001795584 | -9785344 |
| ASSETS45 start baseline | 9004843008 | -12832768 |
| ASSETS45 end baseline | 9005064192 | -13053952 |
| ASSETS44 start baseline | 9015201792 | -23191552 |
| Build gate | 7441920000 | +1550090240 margin now |

Gate verdict: live free 8992010240 B ≥ 7441920000 B build gate — PASS,
margin +1550090240 B. Vs ASSETS48 start 8990584832: +1425408 B
(margin +1548664832 at its start); vs ASSETS48 end 8990281728:
+1728512 B (margin +1548361728 at its end); vs TMPIMAGE39 probe
8989331456: +2678784 B (margin +1547411456 at its probe); vs
TMPIMAGE38 probe 8993738752: -1728512 B (margin +1551818752 at its
probe); vs ASSETS47 end 8961613824: +30396416 B (margin +1519693824
at its end); vs STATUS47 live 8989274112: +2736128 B (margin +1547354112
at its snapshot); vs STATUS46 live 9000046592: -8036352 B (margin
+1558126592 at its snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8992010240 -> 8991600640 -409600 B, still PASS
margin +1549680640 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip 8999919616->8961613824 then
recovery by TMPIMAGE38 probe 8993738752 / ASSETS48 snapshots; this lane
snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets49-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS48 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS48 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS48 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE39/STATUS47 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS48).

Live names at start snapshot (exact, `logs/phase-assets49-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS48/STATUS47. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets49-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS48 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE39,
now (2026-12-12T03:27+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE39, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE38 probe those were 17.040/18.544/17.044h remaining;
at ASSETS48 lane they were 17.012/18.516/17.016h remaining;
at TMPIMAGE39 probe 17.006/18.511/17.010h remaining;
at this lane start 16.982/18.486/16.986h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE39 sibling (this lane — present at recorded snapshots):
`TMPIMAGE39-AUDIT.md` PRESENT at start+end snapshots (18181 B).
Tokens from TMPIMAGE39: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8989331456 margin +1547411456 at
2026-12-12T03:26:14+02:00.

TMPIMAGE38 sibling:
`TMPIMAGE38-AUDIT.md` PRESENT at start+end snapshots (18103 B).

STATUS47 sibling (this lane — present at recorded snapshots):
`STATUS47-AUDIT.md` PRESENT at start+end snapshots (44156 B).
Tokens from STATUS47: live DF 8989274112 margin +1547354112,
end DF 8989257728 margin +1547337728, HEAD ce99d7d2 at its freeze
(carried below).

`ASSETS48-AUDIT.md` PRESENT at start+end snapshots (16291 B).
`ASSETS47-AUDIT.md` PRESENT at start+end snapshots (15474 B).
`STATUS46-AUDIT.md` PRESENT at start+end snapshots (40355 B).
`STATUS45-AUDIT.md` PRESENT at start+end snapshots (39727 B).
`PUSH135-AUDIT.md` PRESENT at start+end snapshots (3890 B).
`PUSH134-AUDIT.md` PRESENT at start+end snapshots (3953 B).
`PUSH133-AUDIT.md` PRESENT at start+end snapshots (4020 B).
`PUSH132-AUDIT.md` PRESENT at start+end snapshots (3724 B).
`PUSH131-AUDIT.md` PRESENT at start+end snapshots (3711 B).
`PUSH130-AUDIT.md` PRESENT at start+end snapshots (3963 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS48 recorded HEAD ce99d7d (token
  ce99d7d, full ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618); live
  snapshot briefed as 21f5222 PUSH135.
- Recorded start snapshot (`logs/phase-assets49-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 21f5222, token 21f5222,
  HEAD_FULL
  `21f52228c47fe68576884334584304d372cc4968` (token 21f52228),
  parent
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (token ce99d7d2),
  grandparent
  `67ce7cfc66987afd50232f12793205ddcb69a432` (token 67ce7cfc),
  subject
  `work: push134 record, status46, release36, assets46/47, tmpimage36`.
  Attribution verified via log subject: subject contains
  `push134 record`, so 21f5222 is the push134-record commit;
  parent ce99d7d2 subject is
  `work: push133 record, shafix54 status45 race, statusrc2, phoneready4+stockready2 current, stocksess4, hangsynth40`
  (token ce99d7d), so the briefed ce99d7d attribution is
  verified as parent (push133 record), now advanced by one commit.
  HEAD advanced vs ASSETS48 snapshot (ce99d7d token as found;
  21f5222 token actual). Verified 21f52228… prefix matches brief.
- Recorded end snapshot (`logs/phase-assets49-snapshot-end.log`):
  HEAD_SHORT 21f5222, HEAD_FULL
  `21f52228c47fe68576884334584304d372cc4968`, parent
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (token ce99d7d2),
  subject as above.
- HEAD actual: 21f5222 at start and end snapshots —
  verified 21f52228c47fe68576884334584304d372cc4968 full above;
  `PUSH135-AUDIT.md` PRESENT at start snapshot and
  `PUSH135-AUDIT.md` PRESENT at end snapshot;
  `PUSH134-AUDIT.md` PRESENT at snapshots and in HEAD 21f5222;
  `PUSH133-AUDIT.md` PRESENT at snapshots and in parent ce99d7d2;
  `PUSH132-AUDIT.md` PRESENT at snapshots;
  `TMPIMAGE39-AUDIT.md` PRESENT at start snapshot and
  `STATUS47-AUDIT.md` PRESENT at start+end snapshots.
- PUSH136 may land note: PUSH134 record landed before the recorded
  snapshots this lane (HEAD 21f5222, parent ce99d7d2); PUSH136 may
  land note — a PUSH136 bundle may land during/after this lane and
  advance HEAD beyond 21f5222 (PUSH135-AUDIT.md already PRESENT
  pre-commit at snapshots). Live HEAD is printed snapshot-only
  by the harness, not hard-asserted (volatile under concurrent
  push lanes). Tokens carried above (ce99d7d2, 67ce7cfc, 21f5222 +
  full forms).
  PUSH135 may land note + PUSH134 may land note + PUSH133 may land
  note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets49.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8992010240`, ASSETS48 start
8990584832 delta +1425408 + arithmetic 8992010240-8990584832=1425408,
ASSETS48 end 8990281728 delta +1728512 + arithmetic
8992010240-8990281728=1728512,
TMPIMAGE39 probe 8989331456 delta +2678784 + arithmetic
8992010240-8989331456=2678784 + margin 1547411456,
TMPIMAGE38 probe 8993738752 delta -1728512 + arithmetic
8992010240-8993738752=-1728512 + margin 1551818752,
TMPIMAGE37 probe 8996335616 delta -4325376 + arithmetic
8992010240-8996335616=-4325376 + margin 1554415616,
TMPIMAGE36 probe 9004142592 delta -12132352 + arithmetic
8992010240-9004142592=-12132352 + margin 1562222592,
ASSETS47 start 8999919616 delta -7909376 + arithmetic
8992010240-8999919616=-7909376,
ASSETS47 end 8961613824 delta +30396416 + arithmetic
8992010240-8961613824=30396416,
STATUS47 live 8989274112 delta +2736128 + arithmetic
8992010240-8989274112=2736128 + margin 1547354112,
STATUS47 end 8989257728 delta +2752512 + arithmetic
8992010240-8989257728=2752512 + margin 1547337728,
STATUS46 live 9000046592 delta -8036352 + arithmetic
8992010240-9000046592=-8036352 + margin 1558126592,
STATUS45 live 9012002816 delta -19992576 + arithmetic
8992010240-9012002816=-19992576 + margin 1570082816,
ASSETS46 start 9002307584 delta -10297344 + arithmetic
8992010240-9002307584=-10297344,
ASSETS46 end 9001795584 delta -9785344 + arithmetic
8992010240-9001795584=-9785344,
ASSETS45 start 9004843008 delta -12832768 + arithmetic
8992010240-9004843008=-12832768,
ASSETS45 end 9005064192 delta -13053952 + arithmetic
8992010240-9005064192=-13053952,
ASSETS44 start 9015201792 delta -23191552 + arithmetic
8992010240-9015201792=-23191552,
gate 7441920000 + margin 1550090240 + arithmetic
8992010240-7441920000=1550090240 + PASS, end DF 8991600640 delta
-409600 + arithmetic 8991600640-8992010240=-409600 + end margin
1549680640 + arithmetic 8991600640-7441920000=1549680640,
end vs ASSETS48 start arithmetic 8991600640-8990584832=1015808,
end vs ASSETS48 end arithmetic 8991600640-8990281728=1318912,
end vs TMPIMAGE39 arithmetic 8991600640-8989331456=2269184,
end vs TMPIMAGE38 arithmetic 8991600640-8993738752=-2138112,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 full
parent token + ce99d7d2 token + 67ce7cfc token +
67ce7cfc66987afd50232f12793205ddcb69a432 full grandparent token +
21f5222 token (HEADshort-as-found token) + 21f52228 token +
21f52228c47fe68576884334584304d372cc4968 full token +
PUSH136 may land note + PUSH135 may land note + PUSH134 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE39-AUDIT.md` PRESENT token,
`TMPIMAGE38-AUDIT.md` PRESENT token,
`STATUS47-AUDIT.md` PRESENT token,
`STATUS46-AUDIT.md` PRESENT token,
`STATUS45-AUDIT.md` PRESENT token,
`ASSETS48-AUDIT.md` PRESENT token,
`ASSETS47-AUDIT.md` PRESENT token,
`PUSH135-AUDIT.md` PRESENT token,
`PUSH134-AUDIT.md` PRESENT token,
`PUSH133-AUDIT.md` PRESENT token,
`PUSH132-AUDIT.md` PRESENT token,
`PUSH131-AUDIT.md` PRESENT token,
`PUSH130-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.040/18.544/17.044 +
17.012/18.516/17.016 + 17.006/18.511/17.010 + 16.982/18.486/16.986,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE39/STATUS47/
PUSH135 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets49-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets49/seed-audit.md`, df
  token flipped `DF_FREE 8992010240`->`DF_FREE 8992010241`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets49-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets49-harness-postclean.log`), seed FAIL
  (`logs/phase-assets49-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets49-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets49.py`,
`logs/phase-assets49-*.log`.
