# ASSETS69 audit — disk + out/ assets snapshot #69 (report only)

Lane ASSETS69. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets69/` (removed at end, verified absent).
Logs: `logs/phase-assets69-*.log`. Harness: `scripts/test-assets69.py`.

Sources read: `ASSETS68-AUDIT.md` (DF 8465096704 start ->
8461615104 end, margin +1023176704 start / +1019695104 end,
HEAD c0e2c63 PUSH153, parent e03038d9,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE61 ABSENT then, STATUS63 ABSENT then,
PUSH153 ABSENT at its start / PRESENT at its end),
`TMPIMAGE62-AUDIT.md` sibling snapshot-or-absent (ABSENT at initial
listing and at start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS63-AUDIT.md` sibling snapshot-or-absent (PRESENT at initial
listing and at start+end snapshots this lane).
`TMPIMAGE61-AUDIT.md` PRESENT as context (probe DF 8462839808;
HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets69-snapshot.log`, rc0, scratch
`tmp/phase-assets69/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets69-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets69-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:15:37+02:00 start,
2026-12-12T04:15:47+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS68; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets69-snapshot.log`):
DF_FREE 8457486336

Arithmetic: 8457486336-8465096704=-7610368
Arithmetic: 8457486336-8461615104=-4128768
Arithmetic: 8457486336-8465149952=-7663616
Arithmetic: 8457486336-8466497536=-9011200
Arithmetic: 8457486336-8462839808=-5353472
Arithmetic: 8457486336-8465141760=-7655424
Arithmetic: 8457486336-8462823424=-5337088
Arithmetic: 8457486336-8462712832=-5226496
Arithmetic: 8457486336-7441920000=1015566336
Arithmetic: 8457150464-8457486336=-335872
Arithmetic: 8457150464-7441920000=1015230464
Arithmetic: 8457150464-8465096704=-7946240
Arithmetic: 8457150464-8461615104=-4464640
Arithmetic: 8457150464-8462839808=-5689344
Arithmetic: 8457150464-8462823424=-5672960
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS69 now (start snapshot) | 8457486336 | — |
| ASSETS68 start baseline | 8465096704 | -7610368 |
| ASSETS68 end baseline | 8461615104 | -4128768 |
| ASSETS67 start baseline | 8465149952 | -7663616 |
| ASSETS67 end baseline | 8466497536 | -9011200 |
| TMPIMAGE61 probe baseline | 8462839808 | -5353472 |
| TMPIMAGE60 probe baseline | 8465141760 | -7655424 |
| STATUS63 live baseline | 8462823424 | -5337088 |
| STATUS63 end baseline | 8462712832 | -5226496 |
| Build gate | 7441920000 | +1015566336 margin now |

Gate verdict: live free 8457486336 B ≥ 7441920000 B build gate — PASS,
margin +1015566336 B. Vs ASSETS68 start 8465096704: -7610368 B
(margin +1023176704 at its start); vs ASSETS68 end 8461615104:
-4128768 B (margin +1019695104 at its end); vs ASSETS67 start
8465149952: -7663616 B (margin +1023229952 at its start); vs
ASSETS67 end 8466497536: -9011200 B (margin +1024577536 at its end);
vs TMPIMAGE61 probe 8462839808: -5353472 B (margin +1020919808 at its
probe); vs TMPIMAGE60 probe 8465141760: -7655424 B (margin +1023221760
at its probe); vs STATUS63 live 8462823424: -5337088 B (margin
+1020903424 at its live snapshot); vs STATUS63 end 8462712832:
-5226496 B (margin +1020792832 at its end).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8457486336 -> 8457150464 -335872 B, still PASS
margin +1015230464 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS68-69 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets69-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS68 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS68 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS68 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE62/STATUS63 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS68).

Live names at start snapshot (exact, `logs/phase-assets69-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS68/TMPIMAGE61. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets69-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS68 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE61,
now (2026-12-12T04:15+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE61/ASSETS68, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE60 probe 16.294/17.799/16.298h remaining;
at ASSETS67 start 16.230/17.734/16.234h remaining;
at ASSETS68 start 16.208/17.712/16.212h remaining;
at TMPIMAGE61 probe 16.211/17.715/16.215h remaining;
at this lane start 16.183/17.687/16.187h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE62 sibling (this lane — absent at start+end):
`TMPIMAGE62-AUDIT.md` ABSENT at initial listing and at start+end
snapshots this lane. Tokens carried: HOLD reclaim 1366644356 B
conditional total (unchanged), crossings TODAY 2026-12-12
20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0` stale-0
carried from TMPIMAGE61.
`TMPIMAGE61-AUDIT.md` PRESENT at start+end snapshots (18753 B).

STATUS63 sibling (this lane — present at start+end):
`STATUS63-AUDIT.md` PRESENT at start+end snapshots this lane
(40567 B both). Tokens carried: DF live 8462823424 margin
+1020903424 at its snapshot, end 8462712832 margin +1020792832,
HEAD c0e2c63 at its snapshot; sibling landed since ASSETS68
(absent then).
`STATUS62-AUDIT.md` PRESENT at start+end snapshots (39520 B both).

`ASSETS68-AUDIT.md` PRESENT at start+end snapshots (14387 B).
`PUSH154-AUDIT.md` ABSENT at start+end snapshots.
`PUSH153-AUDIT.md` PRESENT at start+end snapshots (3618 B,
uncommitted at HEAD c0e2c63).
`PUSH152-AUDIT.md` PRESENT at start+end snapshots (3639 B).
`PUSH151-AUDIT.md` PRESENT at start+end snapshots (3594 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS68 HEAD c0e2c63 PUSH153; verified
  PUSH153 audit present on disk (3618 B) — expected HEAD c0e2c63,
  parent e03038d9 token e03038d9 (PUSH152 commit
  `c0e2c639188cbcc371b5e4228f37469c50739356`, parent
  `e03038d972bb46fe2891ed22a5241445754d254d`).
- Recorded start snapshot (`logs/phase-assets69-snapshot.log`):
  HEAD_SHORT c0e2c63, token c0e2c63, HEAD_FULL
  `c0e2c639188cbcc371b5e4228f37469c50739356`,
  parent
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  grandparent
  `ccc4109dce5d96328411ab428ec9b1c6d59e8169` (token ccc4109d),
  subject
  `work: push152 record, status62, release53, health81, assets66, tmpimage54`.
- Recorded end snapshot (`logs/phase-assets69-snapshot-end.log`):
  HEAD_SHORT c0e2c63, token c0e2c63, HEAD_FULL
  `c0e2c639188cbcc371b5e4228f37469c50739356`,
  parent
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  grandparent
  `ccc4109dce5d96328411ab428ec9b1c6d59e8169` (token ccc4109d),
  subject
  `work: push152 record, status62, release53, health81, assets66, tmpimage54`.
  HEAD stable between start and end snapshots (c0e2c63 -> c0e2c63):
  PUSH153 audit on disk, not yet committed at
  end snapshot (volatile, concurrent push lane).
- HEAD actual: c0e2c63 at start snapshot and c0e2c63 at end snapshot —
  start full c0e2c639188cbcc371b5e4228f37469c50739356 verified above;
  end full c0e2c639188cbcc371b5e4228f37469c50739356 verified above;
  briefed token c0e2c63 verified as HEAD at start+end snapshots
  (token c0e2c63, full c0e2c639188cbcc371b5e4228f37469c50739356);
  tokens c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63,
  e03038d972bb46fe2891ed22a5241445754d254d, e03038d9, e03038d,
  ccc4109dce5d96328411ab428ec9b1c6d59e8169, ccc4109d carried;
  `PUSH154-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH153-AUDIT.md` PRESENT at start+end snapshots (uncommitted at HEAD c0e2c63);
  `PUSH152-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD c0e2c63);
  `PUSH151-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE62-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS63-AUDIT.md` PRESENT at start+end snapshots.
- PUSH154 may land note: HEAD already at PUSH152 commit c0e2c63 at
  start snapshot (e03038d9 parent verified); PUSH154 may land note —
  a PUSH153 audit (3618 B PRESENT, uncommitted at HEAD c0e2c63)
  landed before this lane and a PUSH154 bundle may advance HEAD beyond
  c0e2c63; PUSH154 audit ABSENT at start+end snapshots, uncommitted if/once landed.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (c0e2c63, e03038d9, ccc4109d + full forms).
  PUSH153 may land note carried for continuity (PUSH153 audit PRESENT,
  uncommitted at HEAD c0e2c63).
  PUSH152 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets69.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8457486336`, ASSETS68 start
8465096704 delta -7610368 + arithmetic 8457486336-8465096704=-7610368,
ASSETS68 end 8461615104 delta -4128768 + arithmetic
8457486336-8461615104=-4128768,
gate 7441920000 + margin 1015566336 + arithmetic
8457486336-7441920000=1015566336 + PASS, end DF 8457150464 delta
-335872 + arithmetic 8457150464-8457486336=-335872 + end margin
1015230464 + arithmetic 8457150464-7441920000=1015230464,
TMPIMAGE61 probe 8462839808 delta -5353472 + margin 1020919808 + arithmetic 8457486336-8462839808=-5353472,
STATUS63 live 8462823424 delta -5337088 + margin 1020903424 + arithmetic 8457486336-8462823424=-5337088,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, c0e2c639188cbcc371b5e4228f37469c50739356 full
HEAD token + c0e2c63 token +
e03038d972bb46fe2891ed22a5241445754d254d full parent token + e03038d9 token + e03038d token +
ccc4109dce5d96328411ab428ec9b1c6d59e8169 full grandparent token + ccc4109d token +
PUSH154 may land note + PUSH153 may land note + PUSH152 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE62-AUDIT.md` ABSENT token,
`STATUS63-AUDIT.md` PRESENT token,
`TMPIMAGE61-AUDIT.md` PRESENT token,
`ASSETS68-AUDIT.md` PRESENT token,
`PUSH154-AUDIT.md` ABSENT token,
`PUSH153-AUDIT.md` PRESENT token,
`PUSH152-AUDIT.md` PRESENT token,
`PUSH151-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.294/17.799/16.298 +
16.230/17.734/16.234 + 16.208/17.712/16.212 +
16.211/17.715/16.215 + 16.183/17.687/16.187,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE62/STATUS63/
PUSH154/PUSH153/PUSH152 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets69-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets69/seed-audit.md`, df
  token flipped `DF_FREE 8457486336`->`DF_FREE 8457486337`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets69-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets69-harness-postclean.log`), seed FAIL
  (`logs/phase-assets69-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets69-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets69.py`,
`logs/phase-assets69-*.log`.
