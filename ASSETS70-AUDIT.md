# ASSETS70 audit — disk + out/ assets snapshot #70 (report only)

Lane ASSETS70. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets70/` (removed at end, verified absent).
Logs: `logs/phase-assets70-*.log`. Harness: `scripts/test-assets70.py`.

Sources read: `ASSETS69-AUDIT.md` (DF 8457486336 start ->
8457150464 end, margin +1015566336 start / +1015230464 end,
HEAD c0e2c63 stable, parent e03038d972bb46fe2891ed22a5241445754d254d,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE62 ABSENT then, STATUS63 PRESENT then,
PUSH154 ABSENT then, PUSH153 PRESENT uncommitted then),
`TMPIMAGE62-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 18909 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS64-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane).
`STATUS63-AUDIT.md` PRESENT as context (DF live 8462823424 margin
+1020903424, end 8462712832 margin +1020792832, HEAD c0e2c63 at its
snapshot). `TMPIMAGE61-AUDIT.md` PRESENT as context (probe DF
8462839808; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets70-snapshot.log`, rc0, scratch
`tmp/phase-assets70/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets70-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets70-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:17:06+02:00 start,
2026-12-12T04:17:12+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS69; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets70-snapshot.log`):
DF_FREE 8448790528

Arithmetic: 8448790528-8457486336=-8695808
Arithmetic: 8448790528-8457150464=-8359936
Arithmetic: 8448790528-8465096704=-16306176
Arithmetic: 8448790528-8461615104=-12824576
Arithmetic: 8448790528-8465149952=-16359424
Arithmetic: 8448790528-8466497536=-17707008
Arithmetic: 8448790528-8456630272=-7839744
Arithmetic: 8448790528-8462839808=-14049280
Arithmetic: 8448790528-8465141760=-16351232
Arithmetic: 8448790528-8462823424=-14032896
Arithmetic: 8448790528-8462712832=-13922304
Arithmetic: 8448790528-7441920000=1006870528
Arithmetic: 8450273280-8448790528=1482752
Arithmetic: 8450273280-7441920000=1008353280
Arithmetic: 8450273280-8457486336=-7213056
Arithmetic: 8450273280-8457150464=-6877184
Arithmetic: 8450273280-8465096704=-14823424
Arithmetic: 8450273280-8461615104=-11341824
Arithmetic: 8450273280-8456630272=-6356992
Arithmetic: 8450273280-8462823424=-12550144
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS70 now (start snapshot) | 8448790528 | — |
| ASSETS69 start baseline | 8457486336 | -8695808 |
| ASSETS69 end baseline | 8457150464 | -8359936 |
| TMPIMAGE62 probe baseline | 8456630272 | -7839744 |
| ASSETS68 start baseline | 8465096704 | -16306176 |
| ASSETS68 end baseline | 8461615104 | -12824576 |
| ASSETS67 start baseline | 8465149952 | -16359424 |
| ASSETS67 end baseline | 8466497536 | -17707008 |
| TMPIMAGE61 probe baseline | 8462839808 | -14049280 |
| TMPIMAGE60 probe baseline | 8465141760 | -16351232 |
| STATUS63 live baseline | 8462823424 | -14032896 |
| STATUS63 end baseline | 8462712832 | -13922304 |
| Build gate | 7441920000 | +1006870528 margin now |

Gate verdict: live free 8448790528 B ≥ 7441920000 B build gate — PASS,
margin +1006870528 B. Vs ASSETS69 start 8457486336: -8695808 B
(margin +1015566336 at its start); vs ASSETS69 end 8457150464:
-8359936 B (margin +1015230464 at its end); vs TMPIMAGE62 probe
8456630272: -7839744 B (margin +1014710272 at its probe); vs ASSETS68
start 8465096704: -16306176 B (margin +1023176704 at its start); vs
ASSETS68 end 8461615104: -12824576 B (margin +1019695104 at its end);
vs ASSETS67 start 8465149952: -16359424 B (margin +1023229952 at its
start); vs ASSETS67 end 8466497536: -17707008 B (margin +1024577536 at
its end); vs TMPIMAGE61 probe 8462839808: -14049280 B (margin
+1020919808 at its probe); vs TMPIMAGE60 probe 8465141760: -16351232 B
(margin +1023221760 at its probe); vs STATUS63 live 8462823424:
-14032896 B (margin +1020903424 at its live snapshot); vs STATUS63
end 8462712832: -13922304 B (margin +1020792832 at its end).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8448790528 -> 8450273280 +1482752 B, still PASS
margin +1008353280 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS69-70 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets70-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS69 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS69 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS69 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE62/STATUS64 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS69).

Live names at start snapshot (exact, `logs/phase-assets70-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS69/TMPIMAGE62. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets70-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS69 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE62,
now (2026-12-12T04:17+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE62/ASSETS69, not re-measured this lane).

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
at ASSETS69 start 16.183/17.687/16.187h remaining;
at TMPIMAGE62 probe 16.180/17.684/16.184h remaining;
at this lane start 16.159/17.663/16.162h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE62 sibling (this lane — present at start+end):
`TMPIMAGE62-AUDIT.md` PRESENT at start+end snapshots this lane
(18909 B both; landed since ASSETS69, absent then). Tokens carried:
HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE62, DF probe 8456630272 carried.
`TMPIMAGE61-AUDIT.md` PRESENT at start+end snapshots (18753 B).

STATUS64 sibling (this lane — absent at start+end):
`STATUS64-AUDIT.md` ABSENT at start+end snapshots this lane.
Tokens carried: none (absent; STATUS63 tokens below carried as
context only, stale-0 1366644356 B reclaim token above).
`STATUS63-AUDIT.md` PRESENT at start+end snapshots (40662 B both).
Tokens carried: DF live 8462823424 margin +1020903424 at its
snapshot, end 8462712832 margin +1020792832, HEAD c0e2c63 at its
snapshot. `STATUS62-AUDIT.md` PRESENT at start+end snapshots (39520 B both).

`ASSETS69-AUDIT.md` PRESENT at start+end snapshots (15505 B).
`PUSH154-AUDIT.md` ABSENT at start snapshot;
`PUSH154-AUDIT.md` PRESENT at end snapshot (3734 B, landed during
this lane, uncommitted at HEAD 5efe6ea).
`PUSH153-AUDIT.md` PRESENT at start+end snapshots (3618 B,
committed at HEAD 5efe6ea).
`PUSH152-AUDIT.md` PRESENT at start+end snapshots (3639 B).
`PUSH151-AUDIT.md` PRESENT at start+end snapshots (3594 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS69 HEAD c0e2c63 stable; verified
  PUSH153 audit present on disk (3618 B) — expected HEAD advanced
  beyond c0e2c63 (one PUSH153 commit), parent c0e2c63 token c0e2c63.
- Recorded start snapshot (`logs/phase-assets70-snapshot.log`):
  HEAD_SHORT 5efe6ea, token 5efe6ea, HEAD_FULL
  `5efe6ea39e8687e0f57edc74187e46877770c1e6`,
  parent
  `c0e2c639188cbcc371b5e4228f37469c50739356` (token c0e2c63),
  grandparent
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  subject
  `work: push153 record, status63, release54, health82, assets67, tmpimage55`.
- Recorded end snapshot (`logs/phase-assets70-snapshot-end.log`):
  HEAD_SHORT 5efe6ea, token 5efe6ea, HEAD_FULL
  `5efe6ea39e8687e0f57edc74187e46877770c1e6`,
  parent
  `c0e2c639188cbcc371b5e4228f37469c50739356` (token c0e2c63),
  grandparent
  `e03038d972bb46fe2891ed22a5241445754d254d` (token e03038d9),
  subject
  `work: push153 record, status63, release54, health82, assets67, tmpimage55`.
  HEAD stable between start and end snapshots (5efe6ea -> 5efe6ea):
  PUSH154 audit landed on disk between snapshots, not yet committed
  at end snapshot (volatile, concurrent push lane).
- HEAD actual: 5efe6ea at start snapshot and 5efe6ea at end snapshot —
  start full 5efe6ea39e8687e0f57edc74187e46877770c1e6 verified above;
  end full 5efe6ea39e8687e0f57edc74187e46877770c1e6 verified above;
  briefed token c0e2c63 superseded (PUSH153 commit landed before this
  lane, parent token c0e2c63 verified);
  tokens 5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63,
  e03038d972bb46fe2891ed22a5241445754d254d, e03038d9, e03038d carried;
  `PUSH154-AUDIT.md` ABSENT at start snapshot / PRESENT at end snapshot (3734 B, uncommitted at HEAD 5efe6ea);
  `PUSH153-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 5efe6ea);
  `PUSH152-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 5efe6ea);
  `PUSH151-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE62-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS64-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS63-AUDIT.md` PRESENT at start+end snapshots.
- PUSH154 may land note: HEAD already at PUSH153 commit 5efe6ea at
  start snapshot (c0e2c63 parent verified); PUSH154 may land note —
  a PUSH154 audit (3734 B PRESENT at end, uncommitted at HEAD 5efe6ea)
  landed during this lane and a PUSH154 bundle may advance HEAD beyond
  5efe6ea; PUSH154 audit ABSENT at start snapshot, PRESENT at end
  snapshot, uncommitted if/once landed.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (5efe6ea, c0e2c63, e03038d9 + full forms).
  PUSH153 may land note carried for continuity (PUSH153 audit PRESENT,
  committed at HEAD 5efe6ea).
  PUSH152 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets70.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8448790528`, ASSETS69 start
8457486336 delta -8695808 + arithmetic 8448790528-8457486336=-8695808,
ASSETS69 end 8457150464 delta -8359936 + arithmetic
8448790528-8457150464=-8359936,
gate 7441920000 + margin 1006870528 + arithmetic
8448790528-7441920000=1006870528 + PASS, end DF 8450273280 delta
+1482752 + arithmetic 8450273280-8448790528=1482752 + end margin
1008353280 + arithmetic 8450273280-7441920000=1008353280,
TMPIMAGE62 probe 8456630272 delta -7839744 + margin 1014710272 + arithmetic 8448790528-8456630272=-7839744,
TMPIMAGE61 probe 8462839808 delta -14049280 + margin 1020919808 + arithmetic 8448790528-8462839808=-14049280,
STATUS63 live 8462823424 delta -14032896 + margin 1020903424 + arithmetic 8448790528-8462823424=-14032896,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 5efe6ea39e8687e0f57edc74187e46877770c1e6 full
HEAD token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full parent token + c0e2c63 token +
e03038d972bb46fe2891ed22a5241445754d254d full grandparent token + e03038d9 token + e03038d token +
PUSH154 may land note + PUSH153 may land note + PUSH152 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE62-AUDIT.md` PRESENT token,
`STATUS64-AUDIT.md` ABSENT token,
`STATUS63-AUDIT.md` PRESENT token,
`TMPIMAGE61-AUDIT.md` PRESENT token,
`ASSETS69-AUDIT.md` PRESENT token,
`PUSH154-AUDIT.md` ABSENT token,
`PUSH154-AUDIT.md` PRESENT token,
`PUSH153-AUDIT.md` PRESENT token,
`PUSH152-AUDIT.md` PRESENT token,
`PUSH151-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.294/17.799/16.298 +
16.230/17.734/16.234 + 16.208/17.712/16.212 +
16.211/17.715/16.215 + 16.183/17.687/16.187 +
16.180/17.684/16.184 + 16.159/17.663/16.162,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE62/STATUS64/STATUS63/
PUSH154/PUSH153/PUSH152 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets70-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets70/seed-audit.md`, df
  token flipped `DF_FREE 8448790528`->`DF_FREE 8448790529`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets70-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets70-harness-postclean.log`), seed FAIL
  (`logs/phase-assets70-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets70-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets70.py`,
`logs/phase-assets70-*.log`.
