# ASSETS52 audit — disk + out/ assets snapshot #52 (report only)

Lane ASSETS52. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets52/` (removed at end, verified absent).
Logs: `logs/phase-assets52-*.log`. Harness: `scripts/test-assets52.py`.

Sources read: `ASSETS51-AUDIT.md` (DF 8976658432 start / 8969986048 end,
margin +1534738432 start / +1528066048 end,
HEAD d49afff7 at its end snapshot — snapshot live 64d04a4 PUSH138 per
lane brief, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE44-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS50-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 44770 B start / 44893 B end; HEAD 64d04a4d
at its freeze, live DF 8964255744 margin +1522335744 at
2026-12-12T03:37:59+02:00).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets52-snapshot.log`, rc0, scratch
`tmp/phase-assets52/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets52-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets52-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:39:53+02:00 start,
2026-12-12T03:40:00+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS51; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets52-snapshot.log`):
DF_FREE 8961400832

Arithmetic: 8961400832-8976658432=-15257600
Arithmetic: 8961400832-8969986048=-8585216
Arithmetic: 8961400832-8995160064=-33759232
Arithmetic: 8961400832-8991375360=-29974528
Arithmetic: 8961400832-8964255744=-2854912
Arithmetic: 8961400832-8968187904=-6787072
Arithmetic: 8961400832-8974204928=-12804096
Arithmetic: 8961400832-8980123648=-18722816
Arithmetic: 8961400832-8992010240=-30609408
Arithmetic: 8961400832-7441920000=1519480832
Arithmetic: 8960757760-8961400832=-643072
Arithmetic: 8960757760-8976658432=-15900672
Arithmetic: 8960757760-8969986048=-9228288
Arithmetic: 8960757760-8995160064=-34402304
Arithmetic: 8960757760-8991375360=-30617600
Arithmetic: 8960757760-8964255744=-3497984
Arithmetic: 8960757760-7441920000=1518837760
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS52 now (start snapshot) | 8961400832 | — |
| ASSETS51 start baseline | 8976658432 | -15257600 |
| ASSETS51 end baseline | 8969986048 | -8585216 |
| ASSETS50 start baseline | 8995160064 | -33759232 |
| ASSETS50 end baseline | 8991375360 | -29974528 |
| ASSETS49 start baseline | 8992010240 | -30609408 |
| STATUS50 live baseline | 8964255744 | -2854912 |
| TMPIMAGE43 probe baseline | 8968187904 | -6787072 |
| TMPIMAGE42 probe baseline | 8974204928 | -12804096 |
| STATUS49 live baseline | 8980123648 | -18722816 |
| Build gate | 7441920000 | +1519480832 margin now |

Gate verdict: live free 8961400832 B ≥ 7441920000 B build gate — PASS,
margin +1519480832 B. Vs ASSETS51 start 8976658432: -15257600 B
(margin +1534738432 at its start); vs ASSETS51 end 8969986048:
-8585216 B (margin +1528066048 at its end); vs ASSETS50 start
8995160064: -33759232 B (margin +1553240064 at its start); vs
ASSETS50 end 8991375360: -29974528 B (margin +1549455360 at its end);
vs STATUS50 live 8964255744: -2854912 B (margin +1522335744 at its
snapshot); vs TMPIMAGE43 probe 8968187904: -6787072 B (margin
+1526267904 at its probe); vs TMPIMAGE42 probe 8974204928: -12804096 B
(margin +1532284928 at its probe); vs STATUS49 live 8980123648:
-18722816 B (margin +1538203648 at its snapshot); vs ASSETS49 start
8992010240: -30609408 B (margin +1550090240 at its start).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8961400832 -> 8960757760 -643072 B, still PASS
margin +1518837760 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip 8999919616->8961613824 then
recovery by TMPIMAGE38 probe 8993738752 / ASSETS48 snapshots; this lane
snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets52-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS51 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS51 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS51 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE44/STATUS50 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS51).

Live names at start snapshot (exact, `logs/phase-assets52-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS51/STATUS50. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets52-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS51 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE43,
now (2026-12-12T03:39+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE43/ASSETS51, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At ASSETS51 lane start those were 16.875/18.379/16.879h remaining;
at TMPIMAGE43 probe 16.826/18.330/16.829h remaining;
at STATUS50 snapshot 16.81/18.31h remaining;
at this lane start 16.779/18.283/16.783h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE44 sibling (this lane — absent at recorded snapshots):
`TMPIMAGE44-AUDIT.md` ABSENT at start snapshot and
`TMPIMAGE44-AUDIT.md` ABSENT at end snapshot.
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0.

TMPIMAGE43 sibling:
`TMPIMAGE43-AUDIT.md` PRESENT at start+end snapshots (18735 B).
Tokens from TMPIMAGE43: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8968187904 margin +1526267904 at
2026-12-12T03:37:05+02:00.

TMPIMAGE42 sibling:
`TMPIMAGE42-AUDIT.md` PRESENT at start+end snapshots (18832 B).

STATUS50 sibling (this lane — present at recorded snapshots):
`STATUS50-AUDIT.md` PRESENT at start snapshot (44770 B) and
`STATUS50-AUDIT.md` PRESENT at end snapshot (44893 B).
Tokens from STATUS50: live DF 8964255744 margin +1522335744,
HEAD 64d04a4d at its freeze (carried below).

STATUS49 sibling:
`STATUS49-AUDIT.md` PRESENT at start+end snapshots (43577 B).
Tokens from STATUS49: HEAD d49afff7 at its freeze (carried below).

`ASSETS51-AUDIT.md` PRESENT at start+end snapshots (19037 B).
`ASSETS50-AUDIT.md` PRESENT at start+end snapshots (19813 B).
`ASSETS49-AUDIT.md` PRESENT at start+end snapshots (17697 B).
`STATUS48-AUDIT.md` PRESENT at start+end snapshots (42987 B).
`PUSH139-AUDIT.md` ABSENT at start+end snapshots.
`PUSH138-AUDIT.md` PRESENT at start+end snapshots (3868 B).
`PUSH137-AUDIT.md` PRESENT at start+end snapshots (3762 B).
`PUSH136-AUDIT.md` PRESENT at start+end snapshots (4045 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS51 recorded HEAD d49afff7 at its end
  snapshot (token d49afff7, full
  d49afff77607e5071d812178de04157ae1e52f20); live
  snapshot briefed as 64d04a4 PUSH138 (verify 64d04a4d…).
- Recorded start snapshot (`logs/phase-assets52-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 64d04a4, token 64d04a4,
  HEAD_FULL
  `64d04a4d8df5554e151c28472936edb837608dfd` (token 64d04a4d),
  parent
  `d49afff77607e5071d812178de04157ae1e52f20` (token d49afff7),
  grandparent
  `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` (token c7a74b76),
  subject
  `work: push137 record, status48, health67 clean, assets48/49, tmpimage38`.
  Attribution verified via log subject: subject contains
  `push137 record`, so 64d04a4d is the push137-record commit;
  parent d49afff7 subject is
  `work: push136 record, status47, health66 clean, devsess5 spec-current, pitgate3 stop, hangsynth41`
  (token d49afff7), so the briefed 64d04a4d attribution is
  verified as HEAD (push137 record, PUSH138 lane end per STATUS50),
  advanced once vs ASSETS51 end snapshot (d49afff7 token then;
  64d04a4d token actual). Verified 64d04a4d… prefix matches brief.
- Recorded end snapshot (`logs/phase-assets52-snapshot-end.log`):
  HEAD_SHORT 64d04a4, token 64d04a4, HEAD_FULL
  `64d04a4d8df5554e151c28472936edb837608dfd` (token 64d04a4d),
  parent
  `d49afff77607e5071d812178de04157ae1e52f20` (token d49afff7),
  grandparent
  `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` (token c7a74b76),
  subject
  `work: push137 record, status48, health67 clean, assets48/49, tmpimage38`.
  HEAD unchanged during lane (64d04a4 start -> 64d04a4 end):
  no new commit landed between start and end snapshots.
- HEAD actual: 64d04a4 at start snapshot and 64d04a4 at end snapshot —
  verified 64d04a4d8df5554e151c28472936edb837608dfd full above at start
  and 64d04a4d8df5554e151c28472936edb837608dfd full above at end;
  `PUSH139-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH138-AUDIT.md` PRESENT at start snapshot and
  `PUSH138-AUDIT.md` PRESENT at end snapshot;
  `PUSH137-AUDIT.md` PRESENT at snapshots and in HEAD 64d04a4d;
  `PUSH136-AUDIT.md` PRESENT at snapshots and in parent d49afff7;
  `TMPIMAGE44-AUDIT.md` ABSENT at start+end snapshots and
  `STATUS50-AUDIT.md` PRESENT at start snapshot /
  `STATUS50-AUDIT.md` PRESENT at end snapshot.
- PUSH139 may land note: no commit landed during this lane
  (HEAD 64d04a4 at start+end snapshots, parent d49afff7); PUSH139 may
  land note — a PUSH139 bundle may land during/after this lane and
  advance HEAD beyond 64d04a4d. Live HEAD is printed snapshot-only
  by the harness, not hard-asserted (volatile under concurrent
  push lanes). Tokens carried above (64d04a4d, d49afff7, c7a74b76 +
  full forms, 64d04a4 + full form).
  PUSH138 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets52.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8961400832`, ASSETS51 start
8976658432 delta -15257600 + arithmetic 8961400832-8976658432=-15257600,
ASSETS51 end 8969986048 delta -8585216 + arithmetic
8961400832-8969986048=-8585216,
ASSETS50 start 8995160064 delta -33759232 + arithmetic
8961400832-8995160064=-33759232,
ASSETS50 end 8991375360 delta -29974528 + arithmetic
8961400832-8991375360=-29974528,
STATUS50 live 8964255744 delta -2854912 + arithmetic
8961400832-8964255744=-2854912 + margin 1522335744,
TMPIMAGE43 probe 8968187904 delta -6787072 + arithmetic
8961400832-8968187904=-6787072 + margin 1526267904,
TMPIMAGE42 probe 8974204928 delta -12804096 + arithmetic
8961400832-8974204928=-12804096 + margin 1532284928,
STATUS49 live 8980123648 delta -18722816 + arithmetic
8961400832-8980123648=-18722816 + margin 1538203648,
ASSETS49 start 8992010240 delta -30609408 + arithmetic
8961400832-8992010240=-30609408,
gate 7441920000 + margin 1519480832 + arithmetic
8961400832-7441920000=1519480832 + PASS, end DF 8960757760 delta
-643072 + arithmetic 8960757760-8961400832=-643072 + end margin
1518837760 + arithmetic 8960757760-7441920000=1518837760,
end vs ASSETS51 start arithmetic 8960757760-8976658432=-15900672,
end vs ASSETS51 end arithmetic 8960757760-8969986048=-9228288,
end vs ASSETS50 start arithmetic 8960757760-8995160064=-34402304,
end vs ASSETS50 end arithmetic 8960757760-8991375360=-30617600,
end vs STATUS50 arithmetic 8960757760-8964255744=-3497984,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 64d04a4d8df5554e151c28472936edb837608dfd full
HEAD token + 64d04a4d token + 64d04a4 token +
d49afff77607e5071d812178de04157ae1e52f20 full parent token +
d49afff7 token + c7a74b76 token +
c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d full grandparent token +
PUSH139 may land note + PUSH138 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE44-AUDIT.md` ABSENT token,
`TMPIMAGE43-AUDIT.md` PRESENT token,
`TMPIMAGE42-AUDIT.md` PRESENT token,
`STATUS50-AUDIT.md` PRESENT at start token,
`STATUS50-AUDIT.md` PRESENT at end token,
`STATUS49-AUDIT.md` PRESENT token,
`STATUS48-AUDIT.md` PRESENT token,
`ASSETS51-AUDIT.md` PRESENT token,
`ASSETS50-AUDIT.md` PRESENT token,
`ASSETS49-AUDIT.md` PRESENT token,
`PUSH139-AUDIT.md` ABSENT token,
`PUSH138-AUDIT.md` PRESENT token,
`PUSH137-AUDIT.md` PRESENT token,
`PUSH136-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.875/18.379/16.879 +
16.826/18.330/16.829 + 16.81/18.31 + 16.779/18.283/16.783,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE44/STATUS50/
PUSH139 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets52-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets52/seed-audit.md`, df
  token flipped `DF_FREE 8961400832`->`DF_FREE 8961400833`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets52-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets52-harness-postclean.log`), seed FAIL
  (`logs/phase-assets52-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets52-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets52.py`,
`logs/phase-assets52-*.log`.
