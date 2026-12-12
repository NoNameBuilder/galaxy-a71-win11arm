# ASSETS57 audit — disk + out/ assets snapshot #57 (report only)

Lane ASSETS57. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets57/` (removed at end, verified absent).
Logs: `logs/phase-assets57-*.log`. Harness: `scripts/test-assets57.py`.

Sources read: `ASSETS56-AUDIT.md` (DF 8537591808 start / 8535408640 end,
margin +1095671808 start / +1093488640 end,
HEAD 8544b4bd at its end snapshot, parent e3180cbc,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD, PUSH141 absent then,
PUSH142 note),
`TMPIMAGE49-AUDIT.md` sibling snapshot-or-absent (ABSENT at start
snapshot, PRESENT at end snapshot this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS54-AUDIT.md` sibling snapshot-or-absent (ABSENT at start snapshot,
PRESENT at end snapshot this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets57-snapshot.log`, rc0, scratch
`tmp/phase-assets57/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets57-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets57-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:51:14+02:00 start,
2026-12-12T03:51:42+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS56; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets57-snapshot.log`):
DF_FREE 8529702912

Arithmetic: 8529702912-8537591808=-7888896
Arithmetic: 8529702912-8535408640=-5705728
Arithmetic: 8529702912-8545660928=-15958016
Arithmetic: 8529702912-8543604736=-13901824
Arithmetic: 8529702912-8542076928=-12374016
Arithmetic: 8529702912-8542060544=-12357632
Arithmetic: 8529702912-8525123584=4579328
Arithmetic: 8529702912-8547790848=-18087936
Arithmetic: 8529702912-8548651008=-18948096
Arithmetic: 8529702912-8544321536=-14618624
Arithmetic: 8529702912-8536588288=-6885376
Arithmetic: 8529702912-8547127296=-17424384
Arithmetic: 8529702912-8546234368=-16531456
Arithmetic: 8529702912-8957648896=-427945984
Arithmetic: 8529702912-8957431808=-427728896
Arithmetic: 8529702912-8959873024=-430170112
Arithmetic: 8529702912-7441920000=1087782912
Arithmetic: 8526704640-8529702912=-2998272
Arithmetic: 8526704640-7441920000=1084784640
Arithmetic: 8526704640-8537591808=-10887168
Arithmetic: 8526704640-8535408640=-8704000
Arithmetic: 8526704640-8545660928=-18956288
Arithmetic: 8526704640-8543604736=-16900096
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS57 now (start snapshot) | 8529702912 | — |
| ASSETS56 start baseline | 8537591808 | -7888896 |
| ASSETS56 end baseline | 8535408640 | -5705728 |
| ASSETS55 start baseline | 8545660928 | -15958016 |
| ASSETS55 end baseline | 8543604736 | -13901824 |
| STATUS53 start baseline | 8542076928 | -12374016 |
| STATUS53 end baseline | 8542060544 | -12357632 |
| ASSETS54 start baseline | 8525123584 | +4579328 |
| ASSETS54 end baseline | 8547790848 | -18087936 |
| TMPIMAGE46 probe baseline | 8548651008 | -18948096 |
| TMPIMAGE47 probe baseline | 8544321536 | -14618624 |
| TMPIMAGE48 probe baseline | 8536588288 | -6885376 |
| STATUS52 start baseline | 8547127296 | -17424384 |
| STATUS52 end baseline | 8546234368 | -16531456 |
| ASSETS53 start baseline | 8957648896 | -427945984 |
| ASSETS53 end baseline | 8957431808 | -427728896 |
| STATUS51 live baseline | 8959873024 | -430170112 |
| Build gate | 7441920000 | +1087782912 margin now |

Gate verdict: live free 8529702912 B ≥ 7441920000 B build gate — PASS,
margin +1087782912 B. Vs ASSETS56 start 8537591808: -7888896 B
(margin +1095671808 at its start); vs ASSETS56 end 8535408640:
-5705728 B (margin +1093488640 at its end); vs ASSETS55 start
8545660928: -15958016 B (margin +1103740928 at its start); vs
ASSETS55 end 8543604736: -13901824 B (margin +1101684736 at its end); vs
STATUS53 start 8542076928: -12374016 B (margin +1100156928 at its start); vs
STATUS53 end 8542060544: -12357632 B (margin +1100140544 at its end); vs
TMPIMAGE48 probe 8536588288: -6885376 B (margin +1094668288 at its probe);
vs TMPIMAGE47 probe 8544321536: -14618624 B (margin +1102401536 at its probe);
vs TMPIMAGE49 probe 8529780736: -77824 B (margin +1087860736 at its probe);
vs STATUS54 live 8533143552: -3440640 B (margin +1091223552 at its live).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8529702912 -> 8526704640 -2998272 B, still PASS
margin +1084784640 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets57-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS55 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS55 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS56 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE49/STATUS54 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS56).

Live names at start snapshot (exact, `logs/phase-assets57-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS56/STATUS53. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets57-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS56 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE49,
now (2026-12-12T03:51+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE49/ASSETS56, not re-measured this lane).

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
at this lane start 16.590/18.094/16.594h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE49 sibling (this lane — absent at start, present at end):
`TMPIMAGE49-AUDIT.md` ABSENT at start snapshot and
`TMPIMAGE49-AUDIT.md` PRESENT at end snapshot (18350 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8529780736 margin +1087860736,
hours 16.595/18.100/16.599 at its probe.

TMPIMAGE48 sibling:
`TMPIMAGE48-AUDIT.md` PRESENT at start+end snapshots (18202 B).
Tokens from TMPIMAGE48: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8536588288 margin +1094668288 at
2026-12-12T03:48:56+02:00.

STATUS54 sibling (this lane — absent at start, present at end):
`STATUS54-AUDIT.md` ABSENT at start snapshot and
`STATUS54-AUDIT.md` PRESENT at end snapshot (50716 B stat).
Tokens from STATUS54: live DF 8533143552 margin +1091223552,
HEAD 8544b4bd at its freeze (carried below).

STATUS53 sibling:
`STATUS53-AUDIT.md` PRESENT at start+end snapshots (47010 B).
Tokens from STATUS53: live DF 8542076928 margin +1100156928 at
2026-12-12T03:47:56+02:00 snapshot, end DF 8542060544 margin +1100140544,
HEAD e3180cbc at its freeze (carried below).

`ASSETS56-AUDIT.md` PRESENT at start+end snapshots (16926 B).
`ASSETS55-AUDIT.md` PRESENT at start+end snapshots (16844 B).
`ASSETS54-AUDIT.md` PRESENT at start+end snapshots (19927 B).
`ASSETS53-AUDIT.md` PRESENT at start+end snapshots (17735 B).
`ASSETS52-AUDIT.md` PRESENT at start+end snapshots (17155 B).
`ASSETS51-AUDIT.md` PRESENT at start+end snapshots (19037 B).
`PUSH142-AUDIT.md` ABSENT at start+end snapshots.
`PUSH141-AUDIT.md` PRESENT at start+end snapshots (3766 B).
`PUSH140-AUDIT.md` PRESENT at start+end snapshots (3617 B).
`PUSH139-AUDIT.md` PRESENT at start+end snapshots (3861 B).
`PUSH138-AUDIT.md` PRESENT at start+end snapshots (3868 B).
`PUSH137-AUDIT.md` PRESENT at start+end snapshots (3762 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS56 recorded HEAD 8544b4bd at its end
  snapshot (token 8544b4bd, full
  8544b4bd45734b124bad122a0ddce7279c72b3f9, parent e3180cbc).
- Recorded start snapshot (`logs/phase-assets57-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 8544b4b, token 8544b4bd,
  HEAD_FULL
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  parent
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cbc),
  grandparent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  subject
  `work: push140 record, status51, release42, health71, assets53, tmpimage44`.
  Attribution verified via log subject: subject contains
  `push140 record`, so 8544b4bd is the push140-record commit;
  parent e3180cbc subject is
  `work: push139 record, status50, release41, assets51/52, tmpimage43`
  (token e3180cbc, carried from ASSETS56), so HEAD unchanged vs
  ASSETS56 end snapshot (8544b4bd token then, 8544b4bd token now):
  no PUSH141-record commit landed by this lane's snapshots
  (`PUSH141-AUDIT.md` PRESENT but uncommitted at HEAD 8544b4bd).
- Recorded end snapshot (`logs/phase-assets57-snapshot-end.log`):
  HEAD_SHORT 8544b4b, token 8544b4bd, HEAD_FULL
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  parent
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cbc),
  grandparent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  subject
  `work: push140 record, status51, release42, health71, assets53, tmpimage44`.
  HEAD unchanged during lane snapshots (8544b4bd start -> 8544b4bd end):
  no new commit landed between start and end snapshots.
- HEAD actual: 8544b4bd at start snapshot and 8544b4bd at end snapshot —
  verified 8544b4bd45734b124bad122a0ddce7279c72b3f9 full above at start
  and 8544b4bd45734b124bad122a0ddce7279c72b3f9 full above at end;
  briefed token 8544b4bd45734b124bad122a0ddce7279c72b3f9 full verified as
  HEAD at start+end (token 8544b4bd, not merely parent);
  parent e3180cbcbdeb660c7423fb1886c77937876f5751 full verified as
  parent at start+end (token e3180cbc);
  `PUSH142-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH141-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH140-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH139-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE49-AUDIT.md` ABSENT at start snapshot /
  `TMPIMAGE49-AUDIT.md` PRESENT at end snapshot;
  `STATUS54-AUDIT.md` ABSENT at start snapshot /
  `STATUS54-AUDIT.md` PRESENT at end snapshot.
- PUSH142 may land note: no commit landed between start and end
  snapshots (HEAD 8544b4bd at start+end snapshots, parent e3180cbc);
  PUSH142 may land note — a PUSH142 bundle may land during/after this
  lane and advance HEAD beyond 8544b4bd. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (8544b4bd, e3180cbc,
  81c8971, 64d04a4d +
  full forms, 64d04a4 + full form).
  PUSH141 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets57.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8529702912`, ASSETS56 start
8537591808 delta -7888896 + arithmetic 8529702912-8537591808=-7888896,
ASSETS56 end 8535408640 delta -5705728 + arithmetic
8529702912-8535408640=-5705728,
ASSETS55 start 8545660928 delta -15958016 + arithmetic
8529702912-8545660928=-15958016,
ASSETS55 end 8543604736 delta -13901824 + arithmetic
8529702912-8543604736=-13901824,
STATUS53 start 8542076928 delta -12374016 + arithmetic
8529702912-8542076928=-12374016 + margin 1100156928,
STATUS53 end 8542060544 delta -12357632 + arithmetic
8529702912-8542060544=-12357632 + margin 1100140544,
TMPIMAGE49 probe 8529780736 delta -77824 + margin 1087860736,
STATUS54 live 8533143552 delta -3440640 + margin 1091223552,
TMPIMAGE48 probe 8536588288 delta -6885376 + arithmetic
8529702912-8536588288=-6885376 + margin 1094668288,
gate 7441920000 + margin 1087782912 + arithmetic
8529702912-7441920000=1087782912 + PASS, end DF 8526704640 delta
-2998272 + arithmetic 8526704640-8529702912=-2998272 + end margin
1084784640 + arithmetic 8526704640-7441920000=1084784640,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 8544b4bd45734b124bad122a0ddce7279c72b3f9 full
HEAD token + 8544b4bd token + 8544b4b token + e3180cbcbdeb660c7423fb1886c77937876f5751 full
parent token + e3180cbc token + 81c8971ca81dbc9c36ba66bb6abccfe7f995abc1 full
grandparent token + 81c8971 token + 64d04a4d token + 64d04a4 token +
PUSH142 may land note + PUSH141 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE49-AUDIT.md` ABSENT at start token,
`TMPIMAGE49-AUDIT.md` PRESENT at end token,
`TMPIMAGE48-AUDIT.md` PRESENT token,
`STATUS54-AUDIT.md` ABSENT at start token,
`STATUS54-AUDIT.md` PRESENT at end token,
`STATUS53-AUDIT.md` PRESENT token,
`ASSETS56-AUDIT.md` PRESENT token,
`ASSETS55-AUDIT.md` PRESENT token,
`ASSETS54-AUDIT.md` PRESENT token,
`ASSETS53-AUDIT.md` PRESENT token,
`ASSETS52-AUDIT.md` PRESENT token,
`ASSETS51-AUDIT.md` PRESENT token,
`PUSH142-AUDIT.md` ABSENT token,
`PUSH141-AUDIT.md` PRESENT token,
`PUSH140-AUDIT.md` PRESENT token,
`PUSH139-AUDIT.md` PRESENT token,
`PUSH138-AUDIT.md` PRESENT token,
`PUSH137-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.671/18.175/16.675 +
16.656/18.161/16.660 + 16.622/18.126/16.626 + 16.595/18.100/16.599 + 16.590/18.094/16.594,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE49/STATUS54/
PUSH141/PUSH142 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets57-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets57/seed-audit.md`, df
  token flipped `DF_FREE 8529702912`->`DF_FREE 8529702913`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets57-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets57-harness-postclean.log`), seed FAIL
  (`logs/phase-assets57-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets57-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets57.py`,
`logs/phase-assets57-*.log`.
