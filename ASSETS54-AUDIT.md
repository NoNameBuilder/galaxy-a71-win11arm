# ASSETS54 audit — disk + out/ assets snapshot #54 (report only)

Lane ASSETS54. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets54/` (removed at end, verified absent).
Logs: `logs/phase-assets54-*.log`. Harness: `scripts/test-assets54.py`.

Sources read: `ASSETS53-AUDIT.md` (DF 8957648896 start / 8957431808 end,
margin +1515728896 start / +1515511808 end,
HEAD 81c8971 at its end snapshot, parent 64d04a4d,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD, PUSH139 absent then),
`TMPIMAGE45-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, was ABSENT at ASSETS53 snapshots; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS51-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, was ABSENT at ASSETS53 snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets54-snapshot.log`, rc0, scratch
`tmp/phase-assets54/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets54-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets54-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:44:43+02:00 start,
2026-12-12T03:44:53+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS53; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets54-snapshot.log`):
DF_FREE 8525123584

Arithmetic: 8525123584-8957648896=-432525312
Arithmetic: 8525123584-8957431808=-432308224
Arithmetic: 8525123584-8961400832=-436277248
Arithmetic: 8525123584-8960757760=-435634176
Arithmetic: 8525123584-8976658432=-451534848
Arithmetic: 8525123584-8969986048=-444862464
Arithmetic: 8525123584-8995160064=-470036480
Arithmetic: 8525123584-8991375360=-466251776
Arithmetic: 8525123584-8992010240=-466886656
Arithmetic: 8525123584-8964255744=-439132160
Arithmetic: 8525123584-8962940928=-437817344
Arithmetic: 8525123584-8968187904=-443064320
Arithmetic: 8525123584-8974204928=-449081344
Arithmetic: 8525123584-8980123648=-455000064
Arithmetic: 8525123584-7441920000=1083203584
Arithmetic: 8547790848-8525123584=22667264
Arithmetic: 8547790848-8957648896=-409858048
Arithmetic: 8547790848-8957431808=-409640960
Arithmetic: 8547790848-7441920000=1105870848
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS54 now (start snapshot) | 8525123584 | — |
| ASSETS53 start baseline | 8957648896 | -432525312 |
| ASSETS53 end baseline | 8957431808 | -432308224 |
| ASSETS52 start baseline | 8961400832 | -436277248 |
| ASSETS52 end baseline | 8960757760 | -435634176 |
| ASSETS51 start baseline | 8976658432 | -451534848 |
| ASSETS51 end baseline | 8969986048 | -444862464 |
| ASSETS50 start baseline | 8995160064 | -470036480 |
| ASSETS50 end baseline | 8991375360 | -466251776 |
| ASSETS49 start baseline | 8992010240 | -466886656 |
| STATUS51 live baseline | 8959873024 | -434749440 |
| STATUS50 live baseline | 8964255744 | -439132160 |
| TMPIMAGE45 probe baseline | 8956813312 | -431689728 |
| TMPIMAGE44 probe baseline | 8962940928 | -437817344 |
| TMPIMAGE43 probe baseline | 8968187904 | -443064320 |
| TMPIMAGE42 probe baseline | 8974204928 | -449081344 |
| STATUS49 live baseline | 8980123648 | -455000064 |
| Build gate | 7441920000 | +1083203584 margin now |

Gate verdict: live free 8525123584 B ≥ 7441920000 B build gate — PASS,
margin +1083203584 B. Vs ASSETS53 start 8957648896: -432525312 B
(margin +1515728896 at its start); vs ASSETS53 end 8957431808:
-432308224 B (margin +1515511808 at its end); vs ASSETS52 start
8961400832: -436277248 B (margin +1519480832 at its start); vs ASSETS52
end 8960757760: -435634176 B (margin +1518837760 at its end); vs
ASSETS51 start 8976658432: -451534848 B (margin +1534738432 at its
start); vs ASSETS51 end 8969986048: -444862464 B (margin +1528066048
at its end); vs ASSETS50 start 8995160064: -470036480 B (margin
+1553240064 at its start); vs ASSETS50 end 8991375360: -466251776 B
(margin +1549455360 at its end); vs ASSETS49 start 8992010240:
-466886656 B (margin +1550090240 at its start); vs STATUS51 live
8959873024: -434749440 B (margin +1517953024 at its snapshot); vs
STATUS50 live 8964255744: -439132160 B (margin +1522335744 at its
snapshot); vs TMPIMAGE45 probe 8956813312: -431689728 B (margin
+1514893312 at its probe); vs TMPIMAGE44 probe 8962940928:
-437817344 B (margin +1521020928 at its probe); vs TMPIMAGE43 probe
8968187904: -443064320 B (margin +1526267904 at its probe); vs
TMPIMAGE42 probe 8974204928: -449081344 B (margin +1532284928 at its
probe); vs STATUS49 live 8980123648: -455000064 B (margin +1538203648
at its snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Large dip vs ASSETS53 (-432525312 B) with within-lane rebound is
concurrent-lane volatility, not a growth claim.
Start→end within lane: 8525123584 -> 8547790848 +22667264 B, still PASS
margin +1105870848 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip 8999919616->8961613824 then
recovery by TMPIMAGE38 probe 8993738752 / ASSETS48 snapshots; this lane
snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets54-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS53 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS53 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS53 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE45/STATUS51 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS53).

Live names at start snapshot (exact, `logs/phase-assets54-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS53/STATUS51. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets54-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS53 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE45,
now (2026-12-12T03:44+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE45/ASSETS53, not re-measured this lane).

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
at ASSETS52 lane start 16.779/18.283/16.783h remaining;
at ASSETS53 lane start 16.735/18.239/16.739h remaining;
at TMPIMAGE45 probe 16.726/18.230/16.730h remaining;
at this lane start 16.698/18.202/16.702h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE45 sibling (this lane — present at recorded snapshots):
`TMPIMAGE45-AUDIT.md` PRESENT at start snapshot and
`TMPIMAGE45-AUDIT.md` PRESENT at end snapshot (18042 B).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8956813312 margin +1514893312 at
2026-12-12T03:43:02+02:00, hours 16.726/18.230/16.730.

TMPIMAGE44 sibling:
`TMPIMAGE44-AUDIT.md` PRESENT at start+end snapshots (17300 B).
Tokens from TMPIMAGE44: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8962940928 margin +1521020928 at
2026-12-12T03:39:46+02:00.

TMPIMAGE43 sibling:
`TMPIMAGE43-AUDIT.md` PRESENT at start+end snapshots (18735 B).

STATUS51 sibling (this lane — present at recorded snapshots):
`STATUS51-AUDIT.md` PRESENT at start snapshot and
`STATUS51-AUDIT.md` PRESENT at end snapshot (45293 B).
Tokens from STATUS51: live DF 8959873024 margin +1517953024 at
2026-12-12T03:42:08+02:00, HEAD 81c8971c at its freeze (carried below).

STATUS50 sibling:
`STATUS50-AUDIT.md` PRESENT at start snapshot (44893 B) and
`STATUS50-AUDIT.md` PRESENT at end snapshot (44893 B).
Tokens from STATUS50: live DF 8964255744 margin +1522335744,
HEAD 64d04a4d at its freeze (carried below).

STATUS49 sibling:
`STATUS49-AUDIT.md` PRESENT at start+end snapshots (43577 B).
Tokens from STATUS49: HEAD d49afff7 at its freeze (carried below).

`ASSETS53-AUDIT.md` PRESENT at start+end snapshots (17735 B).
`ASSETS52-AUDIT.md` PRESENT at start+end snapshots (17155 B).
`ASSETS51-AUDIT.md` PRESENT at start+end snapshots (19037 B).
`ASSETS50-AUDIT.md` PRESENT at start+end snapshots (19813 B).
`ASSETS49-AUDIT.md` PRESENT at start+end snapshots (17697 B).
`PUSH140-AUDIT.md` ABSENT at start+end snapshots.
`PUSH139-AUDIT.md` PRESENT at start+end snapshots (3861 B).
`PUSH138-AUDIT.md` PRESENT at start+end snapshots (3868 B).
`PUSH137-AUDIT.md` PRESENT at start+end snapshots (3762 B).
`PUSH136-AUDIT.md` PRESENT at start+end snapshots (4045 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS53 recorded HEAD 81c8971 at its end
  snapshot (token 81c8971, full
  81c8971ca81dbc9c36ba66bb6abccfe7f995abc1, parent 64d04a4d).
- Recorded start snapshot (`logs/phase-assets54-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT e3180cb, token e3180cb,
  HEAD_FULL
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cb),
  parent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  grandparent
  `64d04a4d8df5554e151c28472936edb837608dfd` (token 64d04a4d),
  subject
  `work: push139 record, status50, release41, assets51/52, tmpimage43`.
  Attribution verified via log subject: subject contains
  `push139 record`, so e3180cb is the push139-record commit;
  parent 81c8971 subject is
  `work: push138 record, status49, release40, health69/70, phoneready5 current`
  (token 81c8971, carried from ASSETS53), so HEAD advanced once vs
  ASSETS53 end snapshot (81c8971 token then; e3180cb token actual,
  81c8971 token now parent). Briefed 81c8971 attribution verified as
  parent above.
- Recorded end snapshot (`logs/phase-assets54-snapshot-end.log`):
  HEAD_SHORT e3180cb, token e3180cb, HEAD_FULL
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cb),
  parent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  grandparent
  `64d04a4d8df5554e151c28472936edb837608dfd` (token 64d04a4d),
  subject
  `work: push139 record, status50, release41, assets51/52, tmpimage43`.
  HEAD unchanged during lane snapshots (e3180cb start -> e3180cb end):
  no new commit landed between start and end snapshots.
- HEAD actual: e3180cb at start snapshot and e3180cb at end snapshot —
  verified e3180cbcbdeb660c7423fb1886c77937876f5751 full above at start
  and e3180cbcbdeb660c7423fb1886c77937876f5751 full above at end;
  briefed 81c8971ca81dbc9c36ba66bb6abccfe7f995abc1 full verified as
  parent at start+end;
  `PUSH140-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH139-AUDIT.md` PRESENT at start snapshot and
  `PUSH139-AUDIT.md` PRESENT at end snapshot;
  `PUSH138-AUDIT.md` PRESENT at snapshots and in parent 81c8971;
  `PUSH137-AUDIT.md` PRESENT at snapshots and in grandparent 64d04a4d;
  `PUSH136-AUDIT.md` PRESENT at snapshots;
  `TMPIMAGE45-AUDIT.md` PRESENT at start+end snapshots and
  `STATUS51-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS50-AUDIT.md` PRESENT at start snapshot /
  `STATUS50-AUDIT.md` PRESENT at end snapshot.
- PUSH140 may land note: no commit landed between start and end
  snapshots (HEAD e3180cb at start+end snapshots, parent 81c8971);
  PUSH140 may land note — a PUSH140 bundle may land during/after this
  lane and advance HEAD beyond e3180cb. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (e3180cb, 81c8971,
  64d04a4d, d49afff7 +
  full forms, 64d04a4 + full form).
  PUSH139 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets54.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8525123584`, ASSETS53 start
8957648896 delta -432525312 + arithmetic 8525123584-8957648896=-432525312,
ASSETS53 end 8957431808 delta -432308224 + arithmetic
8525123584-8957431808=-432308224,
ASSETS52 start 8961400832 delta -436277248 + arithmetic
8525123584-8961400832=-436277248,
ASSETS52 end 8960757760 delta -435634176 + arithmetic
8525123584-8960757760=-435634176,
ASSETS51 start 8976658432 delta -451534848 + arithmetic
8525123584-8976658432=-451534848,
ASSETS51 end 8969986048 delta -444862464 + arithmetic
8525123584-8969986048=-444862464,
ASSETS50 start 8995160064 delta -470036480 + arithmetic
8525123584-8995160064=-470036480,
ASSETS50 end 8991375360 delta -466251776 + arithmetic
8525123584-8991375360=-466251776,
STATUS51 live 8959873024 delta -434749440 + arithmetic
8525123584-8959873024=-434749440 + margin 1517953024,
STATUS50 live 8964255744 delta -439132160 + arithmetic
8525123584-8964255744=-439132160 + margin 1522335744,
TMPIMAGE45 probe 8956813312 delta -431689728 + arithmetic
8525123584-8956813312=-431689728 + margin 1514893312,
TMPIMAGE44 probe 8962940928 delta -437817344 + arithmetic
8525123584-8962940928=-437817344 + margin 1521020928,
TMPIMAGE43 probe 8968187904 delta -443064320 + arithmetic
8525123584-8968187904=-443064320 + margin 1526267904,
TMPIMAGE42 probe 8974204928 delta -449081344 + arithmetic
8525123584-8974204928=-449081344 + margin 1532284928,
STATUS49 live 8980123648 delta -455000064 + arithmetic
8525123584-8980123648=-455000064 + margin 1538203648,
ASSETS49 start 8992010240 delta -466886656 + arithmetic
8525123584-8992010240=-466886656,
gate 7441920000 + margin 1083203584 + arithmetic
8525123584-7441920000=1083203584 + PASS, end DF 8547790848 delta
+22667264 + arithmetic 8547790848-8525123584=22667264 + end margin
1105870848 + arithmetic 8547790848-7441920000=1105870848,
end vs ASSETS53 start arithmetic 8547790848-8957648896=-409858048,
end vs ASSETS53 end arithmetic 8547790848-8957431808=-409640960,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, e3180cbcbdeb660c7423fb1886c77937876f5751 full
HEAD token + e3180cb token + 81c8971ca81dbc9c36ba66bb6abccfe7f995abc1 full
parent token + 81c8971 token + 64d04a4d token + 64d04a4 token +
64d04a4d8df5554e151c28472936edb837608dfd full grandparent token +
d49afff77607e5071d812178de04157ae1e52f20 full grandparent-carried token +
d49afff7 token +
PUSH140 may land note + PUSH139 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE45-AUDIT.md` PRESENT at start token,
`TMPIMAGE45-AUDIT.md` PRESENT at end token,
`TMPIMAGE44-AUDIT.md` PRESENT token,
`TMPIMAGE43-AUDIT.md` PRESENT token,
`STATUS51-AUDIT.md` PRESENT at start token,
`STATUS51-AUDIT.md` PRESENT at end token,
`STATUS50-AUDIT.md` PRESENT at start token,
`STATUS50-AUDIT.md` PRESENT at end token,
`STATUS49-AUDIT.md` PRESENT token,
`ASSETS53-AUDIT.md` PRESENT token,
`ASSETS52-AUDIT.md` PRESENT token,
`ASSETS51-AUDIT.md` PRESENT token,
`ASSETS50-AUDIT.md` PRESENT token,
`ASSETS49-AUDIT.md` PRESENT token,
`PUSH140-AUDIT.md` ABSENT token,
`PUSH139-AUDIT.md` PRESENT token,
`PUSH138-AUDIT.md` PRESENT token,
`PUSH137-AUDIT.md` PRESENT token,
`PUSH136-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.875/18.379/16.879 +
16.826/18.330/16.829 + 16.81/18.31 + 16.779/18.283/16.783 +
16.735/18.239/16.739 + 16.726/18.230/16.730 + 16.698/18.202/16.702,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE45/STATUS51/
PUSH139/PUSH140 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets54-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets54/seed-audit.md`, df
  token flipped `DF_FREE 8525123584`->`DF_FREE 8525123585`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets54-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets54-harness-postclean.log`), seed FAIL
  (`logs/phase-assets54-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets54-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets54.py`,
`logs/phase-assets54-*.log`.
