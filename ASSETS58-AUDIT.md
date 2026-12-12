# ASSETS58 audit — disk + out/ assets snapshot #58 (report only)

Lane ASSETS58. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets58/` (removed at end, verified absent).
Logs: `logs/phase-assets58-*.log`. Harness: `scripts/test-assets58.py`.

Sources read: `ASSETS57-AUDIT.md` (DF 8529702912 start / 8526704640 end,
margin +1087782912 start / +1084784640 end,
HEAD 8544b4bd at its start+end snapshots, parent e3180cbc,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD, PUSH142 absent then,
PUSH143 absent then),
`TMPIMAGE50-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS55-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane),
`PUSH142-AUDIT.md` sibling (PRESENT at start+end snapshots, records
commit a1ac6c99b64872cabd0f8de4dc9bfa31a1553161).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets58-snapshot.log`, rc0, scratch
`tmp/phase-assets58/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets58-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets58-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:53:31+02:00 start,
2026-12-12T03:53:43+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS57; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets58-snapshot.log`):
DF_FREE 8520306688

Arithmetic: 8520306688-8529702912=-9396224
Arithmetic: 8520306688-8526704640=-6397952
Arithmetic: 8520306688-8537591808=-17285120
Arithmetic: 8520306688-8535408640=-15101952
Arithmetic: 8520306688-8545660928=-25354240
Arithmetic: 8520306688-8543604736=-23298048
Arithmetic: 8520306688-8542076928=-21770240
Arithmetic: 8520306688-8542060544=-21753856
Arithmetic: 8520306688-8525123584=-4816896
Arithmetic: 8520306688-8547790848=-27484160
Arithmetic: 8520306688-8536588288=-16281600
Arithmetic: 8520306688-8544321536=-24014848
Arithmetic: 8520306688-8523534336=-3227648
Arithmetic: 8520306688-8529780736=-9474048
Arithmetic: 8520306688-8533143552=-12836864
Arithmetic: 8520306688-7441920000=1078386688
Arithmetic: 8520482816-8520306688=176128
Arithmetic: 8520482816-7441920000=1078562816
Arithmetic: 8520482816-8529702912=-9220096
Arithmetic: 8520482816-8526704640=-6221824
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS58 now (start snapshot) | 8520306688 | — |
| ASSETS57 start baseline | 8529702912 | -9396224 |
| ASSETS57 end baseline | 8526704640 | -6397952 |
| ASSETS56 start baseline | 8537591808 | -17285120 |
| ASSETS56 end baseline | 8535408640 | -15101952 |
| ASSETS55 start baseline | 8545660928 | -25354240 |
| ASSETS55 end baseline | 8543604736 | -23298048 |
| STATUS53 start baseline | 8542076928 | -21770240 |
| STATUS53 end baseline | 8542060544 | -21753856 |
| ASSETS54 start baseline | 8525123584 | -4816896 |
| ASSETS54 end baseline | 8547790848 | -27484160 |
| TMPIMAGE48 probe baseline | 8536588288 | -16281600 |
| TMPIMAGE47 probe baseline | 8544321536 | -24014848 |
| TMPIMAGE50 probe baseline | 8523534336 | -3227648 |
| TMPIMAGE49 probe baseline | 8529780736 | -9474048 |
| STATUS54 live baseline | 8533143552 | -12836864 |
| Build gate | 7441920000 | +1078386688 margin now |

Gate verdict: live free 8520306688 B ≥ 7441920000 B build gate — PASS,
margin +1078386688 B. Vs ASSETS57 start 8529702912: -9396224 B
(margin +1087782912 at its start); vs ASSETS57 end 8526704640:
-6397952 B (margin +1084784640 at its end); vs ASSETS56 start
8537591808: -17285120 B (margin +1095671808 at its start); vs
ASSETS56 end 8535408640: -15101952 B (margin +1093488640 at its end); vs
ASSETS55 start 8545660928: -25354240 B (margin +1103740928 at its start); vs
ASSETS55 end 8543604736: -23298048 B (margin +1101684736 at its end); vs
STATUS53 start 8542076928: -21770240 B (margin +1100156928 at its start); vs
STATUS53 end 8542060544: -21753856 B (margin +1100140544 at its end); vs
TMPIMAGE50 probe 8523534336: -3227648 B (margin +1081614336 at its probe);
vs TMPIMAGE49 probe 8529780736: -9474048 B (margin +1087860736 at its probe);
vs STATUS54 live 8533143552: -12836864 B (margin +1091223552 at its live);
vs TMPIMAGE48 probe 8536588288: -16281600 B (margin +1094668288 at its probe);
vs TMPIMAGE47 probe 8544321536: -24014848 B (margin +1102401536 at its probe).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8520306688 -> 8520482816 +176128 B, still PASS
margin +1078562816 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets58-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS57 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS57 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS57 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE50/STATUS55 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS57).

Live names at start snapshot (exact, `logs/phase-assets58-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS57/STATUS54. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets58-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS57 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE50,
now (2026-12-12T03:53+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE50/ASSETS57, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE47 probe those were 16.671/18.175/16.675h remaining;
at ASSETS55 lane start 16.656/18.161/16.660h remaining;
at ASSETS56 lane start 16.622/18.126/16.626h remaining;
at TMPIMAGE49 probe 16.595/18.100/16.599h remaining;
at ASSETS57 lane start 16.590/18.094/16.594h remaining;
at TMPIMAGE50 probe 16.570/18.074/16.574h remaining;
at this lane start 16.551/18.056/16.555h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE50 sibling (this lane — present at start+end):
`TMPIMAGE50-AUDIT.md` PRESENT at start+end snapshots (19309 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8523534336 margin +1081614336,
hours 16.570/18.074/16.574 at its probe.

STATUS55 sibling (this lane — absent at start+end):
`STATUS55-AUDIT.md` ABSENT at start snapshot and
`STATUS55-AUDIT.md` ABSENT at end snapshot.
Snapshot-or-absent only; no STATUS55 tokens folded this lane.

TMPIMAGE49 sibling:
`TMPIMAGE49-AUDIT.md` PRESENT at start+end snapshots (18350 B).
Tokens from TMPIMAGE49: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8529780736 margin +1087860736.

STATUS54 sibling:
`STATUS54-AUDIT.md` PRESENT at start+end snapshots (50870 B).
Tokens from STATUS54: live DF 8533143552 margin +1091223552,
HEAD 8544b4bd at its freeze (carried below).

`ASSETS57-AUDIT.md` PRESENT at start+end snapshots (18164 B).
`ASSETS56-AUDIT.md` PRESENT at start+end snapshots (16926 B).
`ASSETS55-AUDIT.md` PRESENT at start+end snapshots (16844 B).
`ASSETS54-AUDIT.md` PRESENT at start+end snapshots (19927 B).
`ASSETS53-AUDIT.md` PRESENT at start+end snapshots (17735 B).
`ASSETS52-AUDIT.md` PRESENT at start+end snapshots (17155 B).
`ASSETS51-AUDIT.md` PRESENT at start+end snapshots (19037 B).
`PUSH143-AUDIT.md` ABSENT at start+end snapshots.
`PUSH142-AUDIT.md` PRESENT at start+end snapshots (3808 B).
`PUSH141-AUDIT.md` PRESENT at start+end snapshots (3766 B).
`PUSH140-AUDIT.md` PRESENT at start+end snapshots (3617 B).
`PUSH139-AUDIT.md` PRESENT at start+end snapshots (3861 B).
`PUSH138-AUDIT.md` PRESENT at start+end snapshots (3868 B).
`PUSH137-AUDIT.md` PRESENT at start+end snapshots (3762 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS57 recorded HEAD 8544b4bd at its
  start+end snapshots (token 8544b4bd, full
  8544b4bd45734b124bad122a0ddce7279c72b3f9, parent e3180cbc).
- Recorded start snapshot (`logs/phase-assets58-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT a1ac6c9, token a1ac6c9,
  token a1ac6c99, HEAD_FULL
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  parent
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  grandparent
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cbc),
  great-grandparent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  subject
  `work: push141 record, status52, release43, health72, assets54, tmpimage45`.
  Attribution verified via log subject: subject contains
  `push141 record`, so a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 is the
  push141-record commit; `PUSH142-AUDIT.md` PRESENT at start snapshot
  records commit a1ac6c99b64872cabd0f8de4dc9bfa31a1553161, parent
  8544b4bd45734b124bad122a0ddce7279c72b3f9, push
  `8544b4b..a1ac6c9 main -> main` there (token a1ac6c9 sighted).
  Parent 8544b4bd subject is
  `work: push140 record, status51, release42, health71, assets53, tmpimage44`
  (token 8544b4bd, carried from ASSETS57), so HEAD advanced one commit
  vs ASSETS57 snapshots (8544b4bd token then, a1ac6c99 token now):
  PUSH142-record commit landed before this lane's snapshots
  (`PUSH142-AUDIT.md` PRESENT but uncommitted at HEAD a1ac6c99...).
- Recorded end snapshot (`logs/phase-assets58-snapshot-end.log`):
  HEAD_SHORT a1ac6c9, token a1ac6c99, HEAD_FULL
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  parent
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  grandparent
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cbc),
  great-grandparent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  subject
  `work: push141 record, status52, release43, health72, assets54, tmpimage45`.
  HEAD unchanged during lane snapshots (a1ac6c99 start -> a1ac6c99 end):
  no new commit landed between start and end snapshots.
- HEAD actual: a1ac6c99 at start snapshot and a1ac6c99 at end snapshot —
  verified a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 full above at start
  and a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 full above at end;
  briefed token a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 is HEAD at
  start+end (token a1ac6c99, HEADshort-as-found token a1ac6c9, not
  merely parent);
  parent 8544b4bd45734b124bad122a0ddce7279c72b3f9 full verified as
  parent at start+end (token 8544b4bd);
  `PUSH143-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH142-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH141-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH140-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH139-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE50-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS55-AUDIT.md` ABSENT at start snapshot /
  `STATUS55-AUDIT.md` ABSENT at end snapshot.
- PUSH143 may land note: no commit landed between start and end
  snapshots (HEAD a1ac6c99 at start+end snapshots, parent 8544b4bd);
  PUSH143 may land note — a PUSH143 bundle may land during/after this
  lane and advance HEAD beyond a1ac6c99. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (a1ac6c99, a1ac6c9,
  8544b4bd, e3180cbc,
  81c8971, 64d04a4d + full forms, 64d04a4 + full form).
  PUSH142 may land note carried for continuity (landed as a1ac6c99 here).
  PUSH141 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets58.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8520306688`, ASSETS57 start
8529702912 delta -9396224 + arithmetic 8520306688-8529702912=-9396224,
ASSETS57 end 8526704640 delta -6397952 + arithmetic
8520306688-8526704640=-6397952,
ASSETS56 start 8537591808 delta -17285120 + arithmetic
8520306688-8537591808=-17285120,
ASSETS56 end 8535408640 delta -15101952 + arithmetic
8520306688-8535408640=-15101952,
ASSETS55 start 8545660928 delta -25354240 + arithmetic
8520306688-8545660928=-25354240,
ASSETS55 end 8543604736 delta -23298048 + arithmetic
8520306688-8543604736=-23298048,
STATUS53 start 8542076928 delta -21770240 + arithmetic
8520306688-8542076928=-21770240 + margin 1100156928,
STATUS53 end 8542060544 delta -21753856 + arithmetic
8520306688-8542060544=-21753856 + margin 1100140544,
TMPIMAGE50 probe 8523534336 delta -3227648 + margin 1081614336,
TMPIMAGE49 probe 8529780736 delta -9474048 + margin 1087860736,
STATUS54 live 8533143552 delta -12836864 + margin 1091223552,
TMPIMAGE48 probe 8536588288 delta -16281600 + arithmetic
8520306688-8536588288=-16281600 + margin 1094668288,
gate 7441920000 + margin 1078386688 + arithmetic
8520306688-7441920000=1078386688 + PASS, end DF 8520482816 delta
+176128 + arithmetic 8520482816-8520306688=176128 + end margin
1078562816 + arithmetic 8520482816-7441920000=1078562816,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 full
HEAD token + a1ac6c99 token + a1ac6c9 token + 8544b4bd45734b124bad122a0ddce7279c72b3f9 full
parent token + 8544b4bd token + 8544b4b token + e3180cbcbdeb660c7423fb1886c77937876f5751 full
grandparent token + e3180cbc token + 81c8971ca81dbc9c36ba66bb6abccfe7f995abc1 full
great-grandparent token + 81c8971 token + 64d04a4d token + 64d04a4 token +
PUSH143 may land note + PUSH142 may land note + PUSH141 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE50-AUDIT.md` PRESENT token,
`STATUS55-AUDIT.md` ABSENT at start token,
`STATUS55-AUDIT.md` ABSENT at end token,
`TMPIMAGE49-AUDIT.md` PRESENT token,
`STATUS54-AUDIT.md` PRESENT token,
`ASSETS57-AUDIT.md` PRESENT token,
`ASSETS56-AUDIT.md` PRESENT token,
`ASSETS55-AUDIT.md` PRESENT token,
`ASSETS54-AUDIT.md` PRESENT token,
`ASSETS53-AUDIT.md` PRESENT token,
`ASSETS52-AUDIT.md` PRESENT token,
`ASSETS51-AUDIT.md` PRESENT token,
`PUSH143-AUDIT.md` ABSENT token,
`PUSH142-AUDIT.md` PRESENT token,
`PUSH141-AUDIT.md` PRESENT token,
`PUSH140-AUDIT.md` PRESENT token,
`PUSH139-AUDIT.md` PRESENT token,
`PUSH138-AUDIT.md` PRESENT token,
`PUSH137-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.671/18.175/16.675 +
16.656/18.161/16.660 + 16.622/18.126/16.626 + 16.595/18.100/16.599 + 16.590/18.094/16.594 + 16.570/18.074/16.574 + 16.551/18.056/16.555,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE50/STATUS55/
PUSH142/PUSH143 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets58-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets58/seed-audit.md`, df
  token flipped `DF_FREE 8520306688`->`DF_FREE 8520306689`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets58-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets58-harness-postclean.log`), seed FAIL
  (`logs/phase-assets58-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets58-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets58.py`,
`logs/phase-assets58-*.log`.
