# ASSETS68 audit — disk + out/ assets snapshot #68 (report only)

Lane ASSETS68. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets68/` (removed at end, verified absent).
Logs: `logs/phase-assets68-*.log`. Harness: `scripts/test-assets68.py`.

Sources read: `ASSETS67-AUDIT.md` (DF 8465149952 start ->
8466497536 end, margin +1023229952 start / +1024577536 end,
HEAD e03038d9 at its end snapshot, parent ccc4109d,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
PUSH152 present then, PUSH151 present then),
`TMPIMAGE61-AUDIT.md` sibling snapshot-or-absent (ABSENT at pre-lane
glob and at start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS63-AUDIT.md` sibling snapshot-or-absent (ABSENT at pre-lane
glob and at start+end snapshots this lane).
`TMPIMAGE60-AUDIT.md` PRESENT as context (probe DF 8465141760;
HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets68-snapshot.log`, rc0, scratch
`tmp/phase-assets68/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets68-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets68-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:14:09+02:00 start,
2026-12-12T04:14:16+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS67; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets68-snapshot.log`):
DF_FREE 8465096704

Arithmetic: 8465096704-8465149952=-53248
Arithmetic: 8465096704-8466497536=-1400832
Arithmetic: 8465096704-8465141760=-45056
Arithmetic: 8465096704-8466755584=-1658880
Arithmetic: 8465096704-7441920000=1023176704
Arithmetic: 8461615104-8465096704=-3481600
Arithmetic: 8461615104-7441920000=1019695104
Arithmetic: 8461615104-8465149952=-3534848
Arithmetic: 8461615104-8466497536=-4882432
Arithmetic: 8461615104-8465141760=-3526656
Arithmetic: 8461615104-8466755584=-5140480
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS68 now (start snapshot) | 8465096704 | — |
| ASSETS67 start baseline | 8465149952 | -53248 |
| ASSETS67 end baseline | 8466497536 | -1400832 |
| TMPIMAGE60 probe baseline | 8465141760 | -45056 |
| TMPIMAGE59 probe baseline | 8466755584 | -1658880 |
| Build gate | 7441920000 | +1023176704 margin now |

Gate verdict: live free 8465096704 B ≥ 7441920000 B build gate — PASS,
margin +1023176704 B. Vs ASSETS67 start 8465149952: -53248 B
(margin +1023229952 at its start); vs ASSETS67 end 8466497536:
-1400832 B (margin +1024577536 at its end); vs TMPIMAGE60 probe
8465141760: -45056 B (margin +1023221760 at its probe); vs
TMPIMAGE59 probe 8466755584: -1658880 B (margin +1024835584 at its probe).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8465096704 -> 8461615104 -3481600 B, still PASS
margin +1019695104 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS67-68 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets68-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS67 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS67 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS67 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE61/STATUS63 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS67).

Live names at start snapshot (exact, `logs/phase-assets68-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS67/TMPIMAGE60. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets68-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS67 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE60,
now (2026-12-12T04:14+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE60/ASSETS67, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE59 probe 16.294/17.799/16.298h remaining;
at ASSETS67 start 16.230/17.734/16.234h remaining;
at this lane start 16.208/17.712/16.212h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE61 sibling (this lane — absent at start+end):
`TMPIMAGE61-AUDIT.md` ABSENT at pre-lane glob and at start+end
snapshots this lane. Tokens carried: HOLD reclaim 1366644356 B
conditional total (unchanged), crossings TODAY 2026-12-12
20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0` stale-0
carried from TMPIMAGE60.
`TMPIMAGE60-AUDIT.md` PRESENT at start+end snapshots (19293 B).

STATUS63 sibling (this lane — absent at start+end):
`STATUS63-AUDIT.md` ABSENT at pre-lane glob and at start+end
snapshots this lane. Tokens carried: sibling not yet landed this
lane (absent this lane); no DF/HEAD tokens carried from STATUS63
beyond absence.
`STATUS62-AUDIT.md` PRESENT at start+end snapshots (39520 B both).

`ASSETS67-AUDIT.md` PRESENT at start+end snapshots (14211 B).
`PUSH153-AUDIT.md` ABSENT at start snapshot /
`PUSH153-AUDIT.md` PRESENT at end snapshot (3618 B — landed during lane,
uncommitted at HEAD c0e2c63 at end snapshot).
`PUSH152-AUDIT.md` PRESENT at start+end snapshots (3639 B).
`PUSH151-AUDIT.md` PRESENT at start+end snapshots (3594 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS67 HEAD e03038d9 PUSH152; verified
  PUSH152 landed before lane start — expected HEAD c0e2c63,
  parent e03038d9 token e03038d9 (PUSH152 commit
  `c0e2c639188cbcc371b5e4228f37469c50739356`, parent
  `e03038d972bb46fe2891ed22a5241445754d254d`).
- Recorded start snapshot (`logs/phase-assets68-snapshot.log`):
  HEAD_SHORT c0e2c63, token c0e2c63, HEAD_FULL
  `c0e2c639188cbcc371b5e4228f37469c50739356`,
  parent
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  grandparent
  `ccc4109dce5d96328411ab428ec9b1c6d59e8169` (token ccc4109d),
  subject
  `work: push152 record, status62, release53, health81, assets66, tmpimage54`.
- Recorded end snapshot (`logs/phase-assets68-snapshot-end.log`):
  HEAD_SHORT c0e2c63, token c0e2c63, HEAD_FULL
  `c0e2c639188cbcc371b5e4228f37469c50739356`,
  parent
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  grandparent
  `ccc4109dce5d96328411ab428ec9b1c6d59e8169` (token ccc4109d),
  subject
  `work: push152 record, status62, release53, health81, assets66, tmpimage54`.
  HEAD stable between start and end snapshots (c0e2c63 -> c0e2c63):
  PUSH153 audit landed on disk during lane, not yet committed at
  end snapshot (volatile, concurrent push lane).
- HEAD actual: c0e2c63 at start snapshot and c0e2c63 at end snapshot —
  start full c0e2c639188cbcc371b5e4228f37469c50739356 verified above;
  end full c0e2c639188cbcc371b5e4228f37469c50739356 verified above;
  briefed token e03038d9 verified as parent at start+end snapshots
  (token e03038d9, full e03038d972bb46fe2891ed22a5241445754d254d);
  tokens c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63,
  e03038d972bb46fe2891ed22a5241445754d254d, e03038d9, e03038d,
  ccc4109dce5d96328411ab428ec9b1c6d59e8169, ccc4109d carried;
  `PUSH153-AUDIT.md` PRESENT at end snapshot (uncommitted at HEAD c0e2c63);
  `PUSH152-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD c0e2c63);
  `PUSH151-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE61-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS63-AUDIT.md` ABSENT at start+end snapshots.
- PUSH153 may land note: HEAD already at PUSH152 commit c0e2c63 at
  start snapshot (e03038d9 parent verified); PUSH153 may land note —
  a PUSH152 audit (3639 B PRESENT, committed at HEAD c0e2c63)
  landed as a PUSH153 bundle before/around this lane and may advance HEAD beyond
  c0e2c63; PUSH153 audit PRESENT at end snapshot, uncommitted.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (c0e2c63, e03038d9, ccc4109d + full forms).
  PUSH152 may land note carried for continuity (PUSH152 audit PRESENT,
  committed at HEAD c0e2c63).
  PUSH151 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets68.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8465096704`, ASSETS67 start
8465149952 delta -53248 + arithmetic 8465096704-8465149952=-53248,
ASSETS67 end 8466497536 delta -1400832 + arithmetic
8465096704-8466497536=-1400832,
gate 7441920000 + margin 1023176704 + arithmetic
8465096704-7441920000=1023176704 + PASS, end DF 8461615104 delta
-3481600 + arithmetic 8461615104-8465096704=-3481600 + end margin
1019695104 + arithmetic 8461615104-7441920000=1019695104,
TMPIMAGE60 probe 8465141760 delta -45056 + margin 1023221760 + arithmetic 8465096704-8465141760=-45056,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, c0e2c639188cbcc371b5e4228f37469c50739356 full
HEAD token + c0e2c63 token +
e03038d972bb46fe2891ed22a5241445754d254d full parent token + e03038d9 token + e03038d token +
ccc4109dce5d96328411ab428ec9b1c6d59e8169 full grandparent token + ccc4109d token +
PUSH153 may land note + PUSH152 may land note + PUSH151 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE61-AUDIT.md` ABSENT token,
`STATUS63-AUDIT.md` ABSENT token,
`TMPIMAGE60-AUDIT.md` PRESENT token,
`ASSETS67-AUDIT.md` PRESENT token,
`PUSH153-AUDIT.md` PRESENT token,
`PUSH152-AUDIT.md` PRESENT token,
`PUSH151-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.294/17.799/16.298 +
16.230/17.734/16.234 + 16.208/17.712/16.212,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE61/STATUS63/
PUSH153/PUSH152 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets68-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets68/seed-audit.md`, df
  token flipped `DF_FREE 8465096704`->`DF_FREE 8465096705`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets68-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets68-harness-postclean.log`), seed FAIL
  (`logs/phase-assets68-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets68-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets68.py`,
`logs/phase-assets68-*.log`.
