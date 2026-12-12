# ASSETS47 audit — disk + out/ assets snapshot #47 (report only)

Lane ASSETS47. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets47/` (removed at end, verified absent).
Logs: `logs/phase-assets47-*.log`. Harness: `scripts/test-assets47.py`.

Sources read: `ASSETS46-AUDIT.md` (DF 9002307584→9001795584,
margin +1560387584 start / +1559875584 end, HEAD 79b8ffe5 at its
snapshot PUSH132, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD),
`TMPIMAGE37-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 18083 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B,
stale-0, probe DF_FREE_LIVE 8996335616 at
2026-12-12T03:21:44+02:00, margin +1554415616),
`STATUS46-AUDIT.md` sibling snapshot-or-absent (ABSENT at start
snapshot, PRESENT at end snapshot this lane, 40355 B; live DF
9000046592 margin +1558126592 at its snapshot
2026-12-12T03:21:11+02:00, HEAD 79b8ffe5 at its freeze).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets47-snapshot.log`, rc0, scratch
`tmp/phase-assets47/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets47-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets47-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:22:08+02:00 start,
2026-12-12T03:23:03+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS46; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets47-snapshot.log`):
DF_FREE 8999919616

Arithmetic: 8999919616-9002307584=-2387968
Arithmetic: 8999919616-9001795584=-1875968
Arithmetic: 8999919616-8996335616=3584000
Arithmetic: 8999919616-9004142592=-4222976
Arithmetic: 8999919616-9011712000=-11792384
Arithmetic: 8999919616-9014657024=-14737408
Arithmetic: 8999919616-9012002816=-12083200
Arithmetic: 8999919616-9004843008=-4923392
Arithmetic: 8999919616-9005064192=-5144576
Arithmetic: 8999919616-9015201792=-15282176
Arithmetic: 8999919616-7441920000=1557999616
Arithmetic: 8961613824-8999919616=-38305792
Arithmetic: 8961613824-9002307584=-40693760
Arithmetic: 8961613824-9001795584=-40181760
Arithmetic: 8961613824-8996335616=-34721792
Arithmetic: 8961613824-7441920000=1519693824
Arithmetic: 356787644-356787644=0
Arithmetic: 8999919616-9000046592=-126976

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS47 now (start snapshot) | 8999919616 | — |
| ASSETS46 start baseline | 9002307584 | -2387968 |
| ASSETS46 end baseline | 9001795584 | -1875968 |
| TMPIMAGE37 probe baseline | 8996335616 | +3584000 |
| TMPIMAGE36 probe baseline | 9004142592 | -4222976 |
| TMPIMAGE35 probe baseline | 9011712000 | -11792384 |
| TMPIMAGE34 probe baseline | 9014657024 | -14737408 |
| STATUS45 live baseline | 9012002816 | -12083200 |
| STATUS46 live baseline | 9000046592 | -126976 |
| ASSETS45 start baseline | 9004843008 | -4923392 |
| ASSETS45 end baseline | 9005064192 | -5144576 |
| ASSETS44 start baseline | 9015201792 | -15282176 |
| Build gate | 7441920000 | +1557999616 margin now |

Gate verdict: live free 8999919616 B ≥ 7441920000 B build gate — PASS,
margin +1557999616 B. Vs ASSETS46 start 9002307584: -2387968 B
(margin +1560387584 at its start); vs ASSETS46 end 9001795584:
-1875968 B (margin +1559875584 at its end); vs TMPIMAGE37 probe
8996335616: +3584000 B (margin +1554415616 at its probe); vs
TMPIMAGE36 probe 9004142592: -4222976 B (margin +1562222592 at its
probe); vs STATUS46 live 9000046592: -126976 B (margin +1558126592
at its snapshot).

Volatile note: start free is below ASSETS46 start by 2387968 B and
above TMPIMAGE37 probe by 3584000 B; numbers only, volatile,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
End snapshot (`logs/phase-assets47-snapshot-end.log`): DF_FREE
8961613824 (start→end -38305792 B, still PASS margin +1519693824 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets47-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS46 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS46 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS46 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE37/STATUS46 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS46).

Live names at start snapshot (exact, `logs/phase-assets47-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS46/STATUS46. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets47-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS46 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE37,
now (2026-12-12T03:22+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE37, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE36 probe those were 17.115/18.619/17.119h remaining;
at ASSETS46 lane they were 17.104/18.608/17.108h remaining;
at this lane start 17.075/18.579/17.078h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE37 sibling (this lane — present at recorded snapshots):
`TMPIMAGE37-AUDIT.md` PRESENT at start+end snapshots (18083 B).
Tokens from TMPIMAGE37: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8996335616 margin +1554415616 at
2026-12-12T03:21:44+02:00.

TMPIMAGE36 sibling:
`TMPIMAGE36-AUDIT.md` PRESENT at start+end snapshots (17553 B).

STATUS46 sibling (this lane — absent at start, present at end):
`STATUS46-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot
(40355 B). Tokens from STATUS46: live DF 9000046592 margin +1558126592,
HEAD 79b8ffe5 at its freeze (2026-12-12T03:21:11+02:00).

`ASSETS46-AUDIT.md` PRESENT at start+end snapshots (16418 B).
`STATUS45-AUDIT.md` PRESENT at start+end snapshots (39727 B).
`PUSH132-AUDIT.md` PRESENT at start+end snapshots (3724 B).
`PUSH131-AUDIT.md` PRESENT at start+end snapshots (3711 B).
`PUSH130-AUDIT.md` PRESENT at start+end snapshots (3963 B).
`PUSH133-AUDIT.md` ABSENT at start+end snapshots.

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS46 recorded HEAD 79b8ffe5 (token
  79b8ffe5, full 79b8ffe5996e591fda3bd304638d98c3d291a3cd).
- Recorded start snapshot (`logs/phase-assets47-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 67ce7cf, token 67ce7cf,
  HEAD_FULL
  `67ce7cfc66987afd50232f12793205ddcb69a432` (token 67ce7cfc),
  parent
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (token 79b8ffe5),
  grandparent
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (token 6fddf1ff),
  subject
  `work: push132 record, status45, release35, health64 status45fail noted, photorec3 current, assets45`.
  Attribution verified via log subject: subject contains
  `push132 record`, so 67ce7cf is the push132-record commit;
  parent 79b8ffe5 subject is
  `work: push131 record, status45, health63, assets44, hangsynth38/39`
  (token 79b8ffe599), so the briefed 79b8ffe5 attribution is
  verified as parent (push131 record), now advanced by one commit.
  HEAD advanced vs ASSETS46 snapshot (79b8ffe5 token as found;
  67ce7cf token actual).
- Recorded end snapshot (`logs/phase-assets47-snapshot-end.log`):
  HEAD_SHORT 67ce7cf, HEAD_FULL
  `67ce7cfc66987afd50232f12793205ddcb69a432`, parent
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (token 79b8ffe5),
  subject as above.
- HEAD actual: 67ce7cf at start and end snapshots —
  verified 67ce7cfc66987afd50232f12793205ddcb69a432 full above;
  `PUSH132-AUDIT.md` PRESENT at start snapshot and
  `PUSH132-AUDIT.md` PRESENT at end snapshot;
  `PUSH131-AUDIT.md` PRESENT at snapshots and in parent 79b8ffe5;
  `PUSH130-AUDIT.md` PRESENT at snapshots;
  `TMPIMAGE37-AUDIT.md` PRESENT at start snapshot and
  `STATUS46-AUDIT.md` PRESENT at end snapshot.
- PUSH133 may land note: PUSH132 record landed before the recorded
  snapshots this lane (HEAD 67ce7cf, parent 79b8ffe5); PUSH133 may
  land note — a PUSH133 bundle may land during/after this lane and
  advance HEAD beyond 67ce7cf. Live HEAD is printed snapshot-only
  by the harness, not hard-asserted (volatile under concurrent
  push lanes). Tokens carried above (79b8ffe5, 6fddf1ff, 67ce7cf +
  full forms).
  PUSH133 may land note + PUSH132 may land note + PUSH131 may land
  note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets47.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8999919616`, ASSETS46 start
9002307584 delta -2387968 + arithmetic 8999919616-9002307584=-2387968,
ASSETS46 end 9001795584 delta -1875968 + arithmetic
8999919616-9001795584=-1875968,
TMPIMAGE37 probe 8996335616 delta +3584000 + arithmetic
8999919616-8996335616=3584000 + margin 1554415616,
TMPIMAGE36 probe 9004142592 delta -4222976 + arithmetic
8999919616-9004142592=-4222976 + margin 1562222592,
TMPIMAGE35 probe 9011712000 delta -11792384 + arithmetic
8999919616-9011712000=-11792384 + margin 1569792000,
TMPIMAGE34 probe 9014657024 delta -14737408 + arithmetic
8999919616-9014657024=-14737408,
STATUS45 live 9012002816 delta -12083200 + arithmetic
8999919616-9012002816=-12083200 + margin 1570082816,
STATUS46 live 9000046592 delta -126976 + arithmetic
8999919616-9000046592=-126976 + margin 1558126592,
ASSETS45 start 9004843008 delta -4923392 + arithmetic
8999919616-9004843008=-4923392,
ASSETS45 end 9005064192 delta -5144576 + arithmetic
8999919616-9005064192=-5144576,
ASSETS44 start 9015201792 delta -15282176 + arithmetic
8999919616-9015201792=-15282176,
gate 7441920000 + margin 1557999616 + arithmetic
8999919616-7441920000=1557999616 + PASS, end DF 8961613824 delta
-38305792 + arithmetic 8961613824-8999919616=-38305792 + end margin
1519693824 + arithmetic 8961613824-7441920000=1519693824,
end vs ASSETS46 start arithmetic 8961613824-9002307584=-40693760,
end vs ASSETS46 end arithmetic 8961613824-9001795584=-40181760,
end vs TMPIMAGE37 arithmetic 8961613824-8996335616=-34721792,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 79b8ffe5996e591fda3bd304638d98c3d291a3cd full
parent token + 79b8ffe5 token + 6fddf1f token +
6fddf1ff67c655cfd2b5851734c6d0db7f347e01 full grandparent token +
67ce7cf token (HEADshort-as-found token) +
67ce7cfc66987afd50232f12793205ddcb69a432 full token +
PUSH133 may land note + PUSH132 may land note + PUSH131 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE37-AUDIT.md` PRESENT token,
`TMPIMAGE36-AUDIT.md` PRESENT token,
`STATUS46-AUDIT.md` PRESENT token,
`STATUS45-AUDIT.md` PRESENT token,
`ASSETS46-AUDIT.md` PRESENT token,
`PUSH132-AUDIT.md` PRESENT token,
`PUSH131-AUDIT.md` PRESENT token,
`PUSH130-AUDIT.md` PRESENT token, `PUSH133-AUDIT.md` ABSENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.115/18.619/17.119 +
17.104/18.608/17.108 + 17.075/18.579/17.078,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE37/STATUS46/
PUSH132/PUSH133 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets47-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets47/seed-audit.md`, df
  token flipped `DF_FREE 8999919616`->`DF_FREE 8999919617`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets47-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets47-harness-postclean.log`), seed FAIL
  (`logs/phase-assets47-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets47-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets47.py`,
`logs/phase-assets47-*.log`.
