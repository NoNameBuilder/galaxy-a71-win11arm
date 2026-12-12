# ASSETS71 audit — disk + out/ assets snapshot #71 (report only)

Lane ASSETS71. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets71/` (removed at end, verified absent).
Logs: `logs/phase-assets71-*.log`. Harness: `scripts/test-assets71.py`.

Sources read: `ASSETS70-AUDIT.md` (DF 8448790528 start ->
8450273280 end, margin +1006870528 start / +1008353280 end,
HEAD 5efe6ea stable, parent c0e2c639188cbcc371b5e4228f37469c50739356,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE62 PRESENT then, STATUS64 ABSENT then,
PUSH154 ABSENT at start / PRESENT at end then,
PUSH153 PRESENT committed then),
`TMPIMAGE63-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 17974 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS64-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 42022 B).
`STATUS63-AUDIT.md` PRESENT as context (DF live 8462823424 margin
+1020903424, end 8462712832 margin +1020792832, HEAD c0e2c63 at its
snapshot). `TMPIMAGE62-AUDIT.md` PRESENT as context (probe DF
8456630272; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets71-snapshot.log`, rc0, scratch
`tmp/phase-assets71/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets71-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets71-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:19:17+02:00 start,
2026-12-12T04:19:58+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS70; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets71-snapshot.log`):
DF_FREE 8443219968

Arithmetic: 8443219968-8448790528=-5570560
Arithmetic: 8443219968-8450273280=-7053312
Arithmetic: 8443219968-8446853120=-3633152
Arithmetic: 8443219968-8456630272=-13410304
Arithmetic: 8443219968-8449015808=-5795840
Arithmetic: 8443219968-8449011712=-5791744
Arithmetic: 8443219968-8457486336=-14266368
Arithmetic: 8443219968-8457150464=-13930496
Arithmetic: 8443219968-8465096704=-21876736
Arithmetic: 8443219968-8461615104=-18395136
Arithmetic: 8443219968-8462839808=-19619840
Arithmetic: 8443219968-8462823424=-19603456
Arithmetic: 8443219968-7441920000=1001299968
Arithmetic: 8441384960-8443219968=-1835008
Arithmetic: 8441384960-7441920000=999464960
Arithmetic: 8441384960-8448790528=-7405568
Arithmetic: 8441384960-8450273280=-8888320
Arithmetic: 8441384960-8446853120=-5468160
Arithmetic: 8441384960-8449015808=-7630848
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS71 now (start snapshot) | 8443219968 | — |
| ASSETS70 start baseline | 8448790528 | -5570560 |
| ASSETS70 end baseline | 8450273280 | -7053312 |
| TMPIMAGE63 probe baseline | 8446853120 | -3633152 |
| TMPIMAGE62 probe baseline | 8456630272 | -13410304 |
| STATUS64 live baseline | 8449015808 | -5795840 |
| STATUS64 end baseline | 8449011712 | -5791744 |
| ASSETS69 start baseline | 8457486336 | -14266368 |
| ASSETS69 end baseline | 8457150464 | -13930496 |
| ASSETS68 start baseline | 8465096704 | -21876736 |
| ASSETS68 end baseline | 8461615104 | -18395136 |
| TMPIMAGE61 probe baseline | 8462839808 | -19619840 |
| STATUS63 live baseline | 8462823424 | -19603456 |
| Build gate | 7441920000 | +1001299968 margin now |

Gate verdict: live free 8443219968 B ≥ 7441920000 B build gate — PASS,
margin +1001299968 B. Vs ASSETS70 start 8448790528: -5570560 B
(margin +1006870528 at its start); vs ASSETS70 end 8450273280:
-7053312 B (margin +1008353280 at its end); vs TMPIMAGE63 probe
8446853120: -3633152 B (margin +1004933120 at its probe); vs
TMPIMAGE62 probe 8456630272: -13410304 B (margin +1014710272 at its
probe); vs STATUS64 live 8449015808: -5795840 B (margin +1007095808
at its snapshot); vs STATUS64 end 8449011712: -5791744 B (margin
+1007091712 at its end); vs ASSETS69 start 8457486336: -14266368 B
(margin +1015566336 at its start); vs ASSETS69 end 8457150464:
-13930496 B (margin +1015230464 at its end); vs ASSETS68 start
8465096704: -21876736 B (margin +1023176704 at its start); vs
ASSETS68 end 8461615104: -18395136 B (margin +1019695104 at its end);
vs TMPIMAGE61 probe 8462839808: -19619840 B (margin +1020919808 at
its probe); vs STATUS63 live 8462823424: -19603456 B (margin
+1020903424 at its live snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8443219968 -> 8441384960 -1835008 B, still PASS
margin +999464960 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-71 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets71-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS70 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS70 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS70 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE63/STATUS64 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS70).

Live names at start snapshot (exact, `logs/phase-assets71-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS70/TMPIMAGE63. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets71-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS70 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE63,
now (2026-12-12T04:19+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE63/ASSETS70, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE62 probe 16.180/17.684/16.184h remaining;
at ASSETS70 start 16.159/17.663/16.162h remaining;
at TMPIMAGE63 probe 16.148/17.652/16.151h remaining;
at this lane start 16.122/17.626/16.126h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE63 sibling (this lane — present at start+end):
`TMPIMAGE63-AUDIT.md` PRESENT at start+end snapshots this lane
(17974 B both; landed since ASSETS70). Tokens carried:
HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE63, DF probe 8446853120 carried,
hours 16.148/17.652/16.151 at its probe carried.
`TMPIMAGE62-AUDIT.md` PRESENT at start+end snapshots (18909 B).

STATUS64 sibling (this lane — present at start+end):
`STATUS64-AUDIT.md` PRESENT at start+end snapshots this lane
(42022 B both; landed since ASSETS70, ABSENT then). Tokens carried:
DF live 8449015808 margin +1007095808 at its snapshot,
end 8449011712 margin +1007091712, HEAD 5efe6ea at its snapshot
(full 5efe6ea39e8687e0f57edc74187e46877770c1e6 there).
`STATUS63-AUDIT.md` PRESENT at start+end snapshots (40662 B both).
Tokens carried: DF live 8462823424 margin +1020903424 at its
snapshot, end 8462712832 margin +1020792832, HEAD c0e2c63 at its
snapshot. `STATUS62-AUDIT.md` PRESENT at start+end snapshots (39520 B both).

`ASSETS70-AUDIT.md` PRESENT at start+end snapshots (16966 B).
`PUSH155-AUDIT.md` PRESENT at start+end snapshots (4029 B,
uncommitted at HEAD 9c16c74).
`PUSH154-AUDIT.md` PRESENT at start+end snapshots (3734 B,
committed at HEAD 9c16c74).
`PUSH153-AUDIT.md` PRESENT at start+end snapshots (3618 B,
committed at HEAD 9c16c74).
`PUSH152-AUDIT.md` PRESENT at start+end snapshots (3639 B).
`PUSH151-AUDIT.md` PRESENT at start+end snapshots (3594 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS70 HEAD 5efe6ea stable; verified
  PUSH154 audit present on disk (3734 B) — expected HEAD advanced
  beyond 5efe6ea (one PUSH154 commit), parent 5efe6ea token 5efe6ea.
- Recorded start snapshot (`logs/phase-assets71-snapshot.log`):
  HEAD_SHORT 9c16c74, token 9c16c74, HEAD_FULL
  `9c16c7472f13bdea40eab67cb9bec95db2085b72`,
  parent
  `5efe6ea39e8687e0f57edc74187e46877770c1e6` (token 5efe6ea),
  grandparent
  `c0e2c639188cbcc371b5e4228f37469c50739356` (token c0e2c63),
  subject
  `work: push154 record, status64, release55, health83, assets68, tmpimage56`.
- Recorded end snapshot (`logs/phase-assets71-snapshot-end.log`):
  HEAD_SHORT 9c16c74, token 9c16c74, HEAD_FULL
  `9c16c7472f13bdea40eab67cb9bec95db2085b72`,
  parent
  `5efe6ea39e8687e0f57edc74187e46877770c1e6` (token 5efe6ea),
  grandparent
  `c0e2c639188cbcc371b5e4228f37469c50739356` (token c0e2c63),
  subject
  `work: push154 record, status64, release55, health83, assets68, tmpimage56`.
  HEAD stable between start and end snapshots (9c16c74 -> 9c16c74):
  PUSH155 audit present on disk at both snapshots, not yet committed
  at end snapshot (volatile, concurrent push lane).
- HEAD actual: 9c16c74 at start snapshot and 9c16c74 at end snapshot —
  start full 9c16c7472f13bdea40eab67cb9bec95db2085b72 verified above;
  end full 9c16c7472f13bdea40eab67cb9bec95db2085b72 verified above;
  briefed token 5efe6ea superseded (PUSH154 commit landed before this
  lane, parent token 5efe6ea verified);
  tokens 9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH155-AUDIT.md` PRESENT at start+end snapshots (4029 B, uncommitted at HEAD 9c16c74);
  `PUSH154-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 9c16c74);
  `PUSH153-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 9c16c74);
  `PUSH152-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 9c16c74);
  `PUSH151-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE63-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS64-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS63-AUDIT.md` PRESENT at start+end snapshots.
- PUSH155 may land note: HEAD already at PUSH154 commit 9c16c74 at
  start snapshot (5efe6ea parent verified); PUSH155 may land note —
  a PUSH155 audit (4029 B PRESENT at start+end, uncommitted at HEAD 9c16c74)
  landed before this lane and a PUSH155 bundle may advance HEAD beyond
  9c16c74; PUSH155 audit PRESENT at start+end snapshots, uncommitted.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (9c16c74, 5efe6ea, c0e2c63 + full forms).
  PUSH154 may land note carried for continuity (PUSH154 audit PRESENT,
  committed at HEAD 9c16c74).
  PUSH153 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets71.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8443219968`, ASSETS70 start
8448790528 delta -5570560 + arithmetic 8443219968-8448790528=-5570560,
ASSETS70 end 8450273280 delta -7053312 + arithmetic
8443219968-8450273280=-7053312,
gate 7441920000 + margin 1001299968 + arithmetic
8443219968-7441920000=1001299968 + PASS, end DF 8441384960 delta
-1835008 + arithmetic 8441384960-8443219968=-1835008 + end margin
999464960 + arithmetic 8441384960-7441920000=999464960,
TMPIMAGE63 probe 8446853120 delta -3633152 + margin 1004933120 + arithmetic 8443219968-8446853120=-3633152,
TMPIMAGE62 probe 8456630272 delta -13410304 + margin 1014710272 + arithmetic 8443219968-8456630272=-13410304,
STATUS64 live 8449015808 delta -5795840 + margin 1007095808 + arithmetic 8443219968-8449015808=-5795840,
STATUS64 end 8449011712 delta -5791744 + margin 1007091712 + arithmetic 8443219968-8449011712=-5791744,
STATUS63 live 8462823424 delta -19603456 + margin 1020903424 + arithmetic 8443219968-8462823424=-19603456,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 9c16c7472f13bdea40eab67cb9bec95db2085b72 full
HEAD token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full parent token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full grandparent token + c0e2c63 token +
PUSH155 may land note + PUSH154 may land note + PUSH153 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE63-AUDIT.md` PRESENT token,
`STATUS64-AUDIT.md` PRESENT token,
`STATUS63-AUDIT.md` PRESENT token,
`TMPIMAGE62-AUDIT.md` PRESENT token,
`ASSETS70-AUDIT.md` PRESENT token,
`PUSH155-AUDIT.md` PRESENT token,
`PUSH154-AUDIT.md` PRESENT token,
`PUSH153-AUDIT.md` PRESENT token,
`PUSH152-AUDIT.md` PRESENT token,
`PUSH151-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.180/17.684/16.184 +
16.159/17.663/16.162 + 16.148/17.652/16.151 +
16.122/17.626/16.126,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE63/STATUS64/STATUS63/
PUSH155/PUSH154/PUSH153/PUSH152 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets71-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets71/seed-audit.md`, df
  token flipped `DF_FREE 8443219968`->`DF_FREE 8443219969`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets71-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets71-harness-postclean.log`), seed FAIL
  (`logs/phase-assets71-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets71-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets71.py`,
`logs/phase-assets71-*.log`.
