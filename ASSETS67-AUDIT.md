# ASSETS67 audit — disk + out/ assets snapshot #67 (report only)

Lane ASSETS67. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets67/` (removed at end, verified absent).
Logs: `logs/phase-assets67-*.log`. Harness: `scripts/test-assets67.py`.

Sources read: `ASSETS66-AUDIT.md` (DF 8472178688 start ->
8467398656 end, margin +1030258688 start / +1025478656 end,
HEAD 3188f0d0 at its end snapshot, parent 5697ab05,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
PUSH150 present then, PUSH149 present then),
`TMPIMAGE59-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8466755584),
`STATUS62-AUDIT.md` sibling snapshot-or-absent (ABSENT at pre-lane
glob, PRESENT at start+end snapshots this lane — landed between
pre-lane check and start snapshot).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets67-snapshot.log`, rc0, scratch
`tmp/phase-assets67/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets67-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets67-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:12:48+02:00 start,
2026-12-12T04:12:54+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS66; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets67-snapshot.log`):
DF_FREE 8465149952

Arithmetic: 8465149952-8472178688=-7028736
Arithmetic: 8465149952-8467398656=-2248704
Arithmetic: 8465149952-8466755584=-1605632
Arithmetic: 8465149952-8473686016=-8536064
Arithmetic: 8465149952-7441920000=1023229952
Arithmetic: 8466497536-8465149952=1347584
Arithmetic: 8466497536-7441920000=1024577536
Arithmetic: 8466497536-8472178688=-5681152
Arithmetic: 8466497536-8467398656=-901120
Arithmetic: 8466497536-8466755584=-258048
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS67 now (start snapshot) | 8465149952 | — |
| ASSETS66 start baseline | 8472178688 | -7028736 |
| ASSETS66 end baseline | 8467398656 | -2248704 |
| TMPIMAGE59 probe baseline | 8466755584 | -1605632 |
| TMPIMAGE58 probe baseline | 8473686016 | -8536064 |
| Build gate | 7441920000 | +1023229952 margin now |

Gate verdict: live free 8465149952 B ≥ 7441920000 B build gate — PASS,
margin +1023229952 B. Vs ASSETS66 start 8472178688: -7028736 B
(margin +1030258688 at its start); vs ASSETS66 end 8467398656:
-2248704 B (margin +1025478656 at its end); vs TMPIMAGE59 probe
8466755584: -1605632 B (margin +1024835584 at its probe); vs
TMPIMAGE58 probe 8473686016: -8536064 B (margin +1031766016 at its probe).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8465149952 -> 8466497536 1347584 B, still PASS
margin +1024577536 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS66-67 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets67-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS66 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS66 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS66 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE59/STATUS62 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS66).

Live names at start snapshot (exact, `logs/phase-assets67-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS66/TMPIMAGE59. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets67-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS66 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE59,
now (2026-12-12T04:12+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE59/ASSETS66, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE59 probe 16.294/17.799/16.298h remaining;
at ASSETS66 start 16.308/17.812/16.312h remaining;
at this lane start 16.230/17.734/16.234h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE59 sibling (this lane — present at start+end):
`TMPIMAGE59-AUDIT.md` PRESENT at start+end snapshots (19113 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8466755584 margin +1024835584.

STATUS62 sibling (this lane — present at start+end):
`STATUS62-AUDIT.md` ABSENT at pre-lane glob /
`STATUS62-AUDIT.md` PRESENT at start+end snapshots (39103 B at start
snapshot, 39464 B at end snapshot — grew during lane, volatile
concurrent lane). Tokens carried: sibling landed since pre-lane
glob (present this lane); no DF/HEAD tokens carried from STATUS62
beyond presence.

`ASSETS66-AUDIT.md` PRESENT at start+end snapshots (14548 B).
`PUSH152-AUDIT.md` PRESENT at start+end snapshots (3639 B).
`PUSH151-AUDIT.md` PRESENT at start+end snapshots (3594 B).
`PUSH150-AUDIT.md` PRESENT at start+end snapshots (4005 B).
`PUSH149-AUDIT.md` PRESENT at start+end snapshots (4012 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS66 HEAD 3188f0d0 PUSH150; verified
  PUSH151 landed before lane start — expected HEAD ccc4109d token
  ccc4109d (PUSH151 commit `ccc4109dce5d96328411ab428ec9b1c6d59e8169`,
  parent `3188f0d043262e27b0ffe9d49d43cc076e34fbf2`).
- Recorded start snapshot (`logs/phase-assets67-snapshot.log`):
  HEAD_SHORT e03038d, token e03038d, HEAD_FULL
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  parent
  `ccc4109dce5d96328411ab428ec9b1c6d59e8169` (token ccc4109d),
  grandparent
  `3188f0d043262e27b0ffe9d49d43cc076e34fbf2` (token 3188f0d0),
  subject
  `work: push151 record, status61, release52, health80, assets65, tmpimage53`.
- Recorded end snapshot (`logs/phase-assets67-snapshot-end.log`):
  HEAD_SHORT e03038d, token e03038d, HEAD_FULL
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  parent
  `ccc4109dce5d96328411ab428ec9b1c6d59e8169` (token ccc4109d),
  grandparent
  `3188f0d043262e27b0ffe9d49d43cc076e34fbf2` (token 3188f0d0),
  subject
  `work: push151 record, status61, release52, health80, assets65, tmpimage53`.
  HEAD stable between start and end snapshots (e03038d -> e03038d):
  PUSH152 landed before lane start snapshot (volatile, concurrent push lane).
- HEAD actual: e03038d at start snapshot and e03038d at end snapshot —
  start full e03038d972bb46fe2891ed22a5241445754d254d verified above;
  end full e03038d972bb46fe2891ed22a5241445754d254d verified above;
  briefed token ccc4109d verified as parent at start+end snapshots
  (token ccc4109d, full ccc4109dce5d96328411ab428ec9b1c6d59e8169);
  tokens e03038d972bb46fe2891ed22a5241445754d254d, e03038d, e03038d9,
  ccc4109dce5d96328411ab428ec9b1c6d59e8169, ccc4109d,
  3188f0d043262e27b0ffe9d49d43cc076e34fbf2, 3188f0d0 carried;
  `PUSH152-AUDIT.md` PRESENT at start+end snapshots (uncommitted at HEAD e03038d);
  `PUSH151-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD e03038d);
  `PUSH150-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE59-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS62-AUDIT.md` PRESENT at start+end snapshots.
- PUSH152 may land note: HEAD already at PUSH152 commit e03038d at
  start snapshot (ccc4109d parent verified); PUSH152 may land note —
  a PUSH151 audit (3594 B PRESENT, committed at HEAD e03038d)
  landed as a PUSH152 bundle before this lane and advanced HEAD beyond
  ccc4109d; a PUSH153 bundle may land thereafter.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (e03038d, ccc4109d, 3188f0d0 + full forms).
  PUSH151 may land note carried for continuity (PUSH151 audit PRESENT,
  committed at HEAD e03038d).
  PUSH150 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets67.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8465149952`, ASSETS66 start
8472178688 delta -7028736 + arithmetic 8465149952-8472178688=-7028736,
ASSETS66 end 8467398656 delta -2248704 + arithmetic
8465149952-8467398656=-2248704,
gate 7441920000 + margin 1023229952 + arithmetic
8465149952-7441920000=1023229952 + PASS, end DF 8466497536 delta
1347584 + arithmetic 8466497536-8465149952=1347584 + end margin
1024577536 + arithmetic 8466497536-7441920000=1024577536,
TMPIMAGE59 probe 8466755584 delta -1605632 + margin 1024835584 + arithmetic 8465149952-8466755584=-1605632,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, e03038d972bb46fe2891ed22a5241445754d254d full
HEAD token + e03038d token + e03038d9 token +
ccc4109dce5d96328411ab428ec9b1c6d59e8169 full parent token + ccc4109d token +
3188f0d043262e27b0ffe9d49d43cc076e34fbf2 full grandparent token + 3188f0d0 token +
PUSH152 may land note + PUSH151 may land note + PUSH150 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE59-AUDIT.md` PRESENT token,
`STATUS62-AUDIT.md` PRESENT token,
`ASSETS66-AUDIT.md` PRESENT token,
`PUSH152-AUDIT.md` PRESENT token,
`PUSH151-AUDIT.md` PRESENT token,
`PUSH150-AUDIT.md` PRESENT token,
`PUSH149-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.294/17.799/16.298 +
16.230/17.734/16.234,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE59/STATUS62/
PUSH152/PUSH151 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets67-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets67/seed-audit.md`, df
  token flipped `DF_FREE 8465149952`->`DF_FREE 8465149953`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets67-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets67-harness-postclean.log`), seed FAIL
  (`logs/phase-assets67-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets67-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets67.py`,
`logs/phase-assets67-*.log`.
