# ASSETS108 audit — disk + out/ assets snapshot #108 (report only)

Lane ASSETS108. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets108/` (removed at end, verified absent).
Logs: `logs/phase-assets108-*.log`. Harness: `scripts/test-assets108.py`.

Sources read: `ASSETS107-AUDIT.md` (DF 8180285440 start ->
8178036736 end, margin +738365440 start / +736116736 end,
HEAD fd10e1ea PUSH185-record-at-its-snapshots, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE109-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end formal snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS107),
`STATUS93-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end formal snapshots this lane; DF/HEAD tokens in that
file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets108-snapshot.log`, rc0, scratch
`tmp/phase-assets108/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets108-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets108-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:34:51.831709+02:00 start,
2026-12-12T05:34:57.120373+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS107; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets108-snapshot.log`):
DF_FREE 8174690304

Arithmetic: 8174690304-8180285440=-5595136
Arithmetic: 8174690304-8178036736=-3346432
Arithmetic: 8174690304-8189480960=-14790656
Arithmetic: 8174690304-8188452864=-13762560
Arithmetic: 8174690304-8192868352=-18178048
Arithmetic: 8174690304-8195878912=-21188608
Arithmetic: 8174690304-8200982528=-26292224
Arithmetic: 8174690304-8192176128=-17485824
Arithmetic: 8174690304-8207802368=-33112064
Arithmetic: 8174690304-8206319616=-31629312
Arithmetic: 8174690304-8214323200=-39632896
Arithmetic: 8174690304-8214110208=-39419904
Arithmetic: 8174690304-8226762752=-52072448
Arithmetic: 8174690304-8224411648=-49721344
Arithmetic: 8174690304-8238333952=-63643648
Arithmetic: 8174690304-8232910848=-58220544
Arithmetic: 8174690304-8245518336=-70828032
Arithmetic: 8174690304-8241876992=-67186688
Arithmetic: 8174690304-8247971840=-73281536
Arithmetic: 8174690304-8245596160=-70905856
Arithmetic: 8174690304-8225357824=-50667520
Arithmetic: 8174690304-8256729088=-82038784
Arithmetic: 8174690304-8269012992=-94322688
Arithmetic: 8174690304-8262897664=-88207360
Arithmetic: 8174690304-8267870208=-93179904
Arithmetic: 8174690304-8267149312=-92459008
Arithmetic: 8174690304-8272089088=-97398784
Arithmetic: 8174690304-8271847424=-97157120
Arithmetic: 8174690304-8273739776=-99049472
Arithmetic: 8174690304-8273690624=-99000320
Arithmetic: 8174690304-8288169984=-113479680
Arithmetic: 8174690304-8288092160=-113401856
Arithmetic: 8174690304-8293601280=-118910976
Arithmetic: 8174690304-8260710400=-86020096
Arithmetic: 8174690304-8227926016=-53235712
Arithmetic: 8174690304-8211337216=-36646912
Arithmetic: 8174690304-8185745408=-11055104
Arithmetic: 8174690304-7441920000=732770304
Arithmetic: 8174174208-8174690304=-516096
Arithmetic: 8174174208-7441920000=732254208
Arithmetic: 8174174208-8180285440=-6111232
Arithmetic: 8174174208-8178036736=-3862528
Arithmetic: 8174174208-8189480960=-15306752
Arithmetic: 8174174208-8188452864=-14278656
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS108 now (start snapshot) | 8174690304 | — |
| ASSETS107 start baseline | 8180285440 | -5595136 |
| ASSETS107 end baseline | 8178036736 | -3346432 |
| ASSETS106 start baseline | 8189480960 | -14790656 |
| ASSETS106 end baseline | 8188452864 | -13762560 |
| ASSETS105 start baseline | 8192868352 | -18178048 |
| ASSETS105 end baseline | 8195878912 | -21188608 |
| ASSETS104 start baseline | 8200982528 | -26292224 |
| ASSETS104 end baseline | 8192176128 | -17485824 |
| ASSETS103 start baseline | 8207802368 | -33112064 |
| ASSETS103 end baseline | 8206319616 | -31629312 |
| ASSETS102 start baseline | 8214323200 | -39632896 |
| ASSETS102 end baseline | 8214110208 | -39419904 |
| ASSETS101 start baseline | 8226762752 | -52072448 |
| ASSETS101 end baseline | 8224411648 | -49721344 |
| ASSETS100 start baseline | 8238333952 | -63643648 |
| ASSETS100 end baseline | 8232910848 | -58220544 |
| ASSETS99 start baseline | 8245518336 | -70828032 |
| ASSETS99 end baseline | 8241876992 | -67186688 |
| ASSETS98 start baseline | 8247971840 | -73281536 |
| ASSETS98 end baseline | 8245596160 | -70905856 |
| ASSETS97 start baseline | 8225357824 | -50667520 |
| ASSETS97 end baseline | 8256729088 | -82038784 |
| ASSETS96 start baseline | 8269012992 | -94322688 |
| ASSETS96 end baseline | 8262897664 | -88207360 |
| ASSETS95 start baseline | 8267870208 | -93179904 |
| ASSETS95 end baseline | 8267149312 | -92459008 |
| ASSETS94 start baseline | 8272089088 | -97398784 |
| ASSETS94 end baseline | 8271847424 | -97157120 |
| ASSETS93 start baseline | 8273739776 | -99049472 |
| ASSETS93 end baseline | 8273690624 | -99000320 |
| ASSETS92 start baseline | 8288169984 | -113479680 |
| ASSETS92 end baseline | 8288092160 | -113401856 |
| ASSETS91 start baseline | 8293601280 | -118910976 |
| ASSETS91 end baseline | 8260710400 | -86020096 |
| TMPIMAGE100 probe baseline | 8227926016 | -53235712 |
| TMPIMAGE102 probe baseline | 8211337216 | -36646912 |
| TMPIMAGE107 probe baseline | 8185745408 | -11055104 |
| Build gate | 7441920000 | +732770304 margin now |

Gate verdict: live free 8174690304 B ≥ 7441920000 B build gate — PASS,
margin +732770304 B. Vs ASSETS107 start 8180285440: -5595136 B
(margin +738365440 at its start); vs ASSETS107 end
8178036736: -3346432 B (margin +736116736 at its end); vs ASSETS106 start
8189480960: -14790656 B (margin +747560960 at its start); vs ASSETS106 end 8188452864: -13762560 B
(margin +746532864 at its end).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424,
ASSETS95 end +825229312, ASSETS96 end +820977664, ASSETS97 end +814809088,
ASSETS98 end +803676160, ASSETS99 end +799956992, ASSETS100 end +790990848,
ASSETS101 end +782491648, ASSETS102 end +772190208, ASSETS103 end +764399616,
ASSETS104 end +750256128, ASSETS105 end +753958912, ASSETS106 end +746532864,
ASSETS107 end +736116736.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8174690304 -> 8174174208 -516096 B, still PASS
margin +732254208 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~736MB declining series carried (ASSETS107 end +736116736);
this lane ~732MB start / ~732MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets108-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS107 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS107 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS107 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE109/STATUS93 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS107).

Live names at start snapshot (exact, `logs/phase-assets108-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS107/TMPIMAGE108. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets108-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS107 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE108,
now (2026-12-12T05:34+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS107, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
at ASSETS104 start 14.991/16.495/14.995h remaining;
at ASSETS105 start 14.946/16.451/14.95h remaining;
at ASSETS106 start 14.918/16.422/14.922h remaining;
at TMPIMAGE107 probe 14.912/16.416/14.916h remaining;
at ASSETS107 start 14.894/16.399/14.898h remaining;
at this lane start 14.863/16.367/14.866h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE109 sibling (this lane — absent start+end):
`TMPIMAGE109-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`TMPIMAGE109-AUDIT.md` ABSENT at end snapshot this lane
(snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
`TMPIMAGE108-AUDIT.md` PRESENT at start+end snapshots (19312 B).
`TMPIMAGE107-AUDIT.md` PRESENT at start+end snapshots (19726 B).

STATUS93 sibling (this lane — present start+end):
`STATUS93-AUDIT.md` PRESENT at start snapshot this lane
(snapshot-or-absent).
`STATUS93-AUDIT.md` PRESENT at end snapshot this lane
(snapshot-or-absent).
`STATUS92-AUDIT.md` PRESENT at start+end snapshots (45064 B).
`STATUS91-AUDIT.md` PRESENT at start+end snapshots (41457 B).

`ASSETS107-AUDIT.md` PRESENT at start+end snapshots (20482 B, completed).
`ASSETS106-AUDIT.md` PRESENT at start+end snapshots (19514 B).
`ASSETS105-AUDIT.md` PRESENT at start+end snapshots (22711 B).
`PUSH187-AUDIT.md` ABSENT at start+end snapshots.
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B).
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B).
`HEALTH116-AUDIT.md` PRESENT at start+end snapshots (16387 B).
`HEALTH115-AUDIT.md` PRESENT at start+end snapshots (15725 B).
`HEALTH114-AUDIT.md` PRESENT at start+end snapshots (16058 B).
`RELEASE89-AUDIT.md` PRESENT at start+end snapshots (28834 B).
`RELEASE88-AUDIT.md` PRESENT at start+end snapshots (26886 B).
`RELEASE87-AUDIT.md` PRESENT at start+end snapshots (28775 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD fd10e1ea per ASSETS107/PUSH185 spawn —
  live HEAD at start+end snapshots is NOT fd10e1ea (superseded):
  fd10e1ea54a120cda0bdddc00d653707e3d911b4 is now parent.
  Live HEAD actual is 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35
  (parent fd10e1ea54a120cda0bdddc00d653707e3d911b4 token fd10e1ea, grandparent f126b665e9719c4106ae0d35727b0cf772b92724 token f126b665).
  6ba012e9 is the commit created by the PUSH186 lane record bundle
  (`PUSH186-AUDIT.md` PRESENT 4135 B; parent
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`, subject
  `work: push184 record, status91, release85, health111, assets98, tmpimage86`);
  HEAD 6ba012e9 subject is `work: push185 record, status92, release86, health112, assets99, tmpimage87`.
- Recorded start snapshot (`logs/phase-assets108-snapshot.log`):
  HEAD_SHORT 6ba012e, token 6ba012e9, token 6ba012e, HEAD_FULL
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`,
  parent
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` (token fd10e1ea, short fd10e1e),
  grandparent
  `f126b665e9719c4106ae0d35727b0cf772b92724` (token f126b665, short f126b66),
  subject
  `work: push185 record, status92, release86, health112, assets99, tmpimage87`.
  Parent subject
  `work: push184 record, status91, release85, health111, assets98, tmpimage86`.
- Recorded end snapshot (`logs/phase-assets108-snapshot-end.log`):
  HEAD_SHORT 6ba012e, token 6ba012e9, token 6ba012e, HEAD_FULL
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`,
  parent
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` (token fd10e1ea),
  grandparent
  `f126b665e9719c4106ae0d35727b0cf772b92724` (token f126b665),
  subject
  `work: push185 record, status92, release86, health112, assets99, tmpimage87`.
  HEAD stable between start and end snapshots (6ba012e9 -> 6ba012e9):
  `PUSH187-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: 6ba012e9 at start snapshot and 6ba012e9 at end snapshot —
  start full 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 verified above;
  end full 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 verified above;
  briefed token fd10e1ea superseded as HEAD (now parent; PUSH186 audit PRESENT; its bundle commit 6ba012e9 is HEAD);
  tokens 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e,
  fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e,
  f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66,
  81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;
  `PUSH187-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE109-AUDIT.md` ABSENT at start snapshot;
  `TMPIMAGE109-AUDIT.md` ABSENT at end snapshot;
  `STATUS93-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS107-AUDIT.md` PRESENT at start+end snapshots.
- PUSH187 may land note: `PUSH187-AUDIT.md` ABSENT at start+end snapshots;
  PUSH187 record commit not yet HEAD (PUSH187 may land note, HEAD still 6ba012e9);
  PUSH186 audit PRESENT and its bundle commit is HEAD (HEAD
  6ba012e9 is PUSH186 record substrate), so a PUSH187 bundle may
  advance HEAD beyond 6ba012e9 (PUSH187 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).
  PUSH186 may land note carried for continuity (superseded, landed as HEAD 6ba012e9).
  PUSH185 may land note carried for continuity (superseded, landed as HEAD fd10e1ea).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).

## Harness / seed / cleanup

`scripts/test-assets108.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8174690304`, ASSETS107 start
8180285440 delta -5595136 + arithmetic 8174690304-8180285440=-5595136,
ASSETS107 end 8178036736 delta -3346432 + arithmetic 8174690304-8178036736=-3346432,
gate 7441920000 + margin 732770304 + arithmetic
8174690304-7441920000=732770304 + PASS, end DF 8174174208 delta
-516096 + arithmetic 8174174208-8174690304=-516096 + end margin
732254208 + arithmetic 8174174208-7441920000=732254208,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 full
HEAD token + 6ba012e9 token + 6ba012e token +
fd10e1ea54a120cda0bdddc00d653707e3d911b4 full parent/fd10e1ea token + fd10e1ea token + fd10e1e token +
f126b665e9719c4106ae0d35727b0cf772b92724 full grandparent token + f126b665 token + f126b66 token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full token + c10d4bc4 token + c10d4bc token,
PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE109-AUDIT.md` ABSENT token,
`TMPIMAGE108-AUDIT.md` PRESENT token,
`STATUS93-AUDIT.md` PRESENT token,
`STATUS92-AUDIT.md` PRESENT token,
`ASSETS107-AUDIT.md` PRESENT token,
`PUSH187-AUDIT.md` ABSENT token,
`PUSH186-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.991/16.495/14.995 + 14.946/16.451/14.95 + 14.918/16.422/14.922 + 14.912/16.416/14.916 + 14.894/16.399/14.898 + 14.863/16.367/14.866,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; siblings live presence
printed snapshot-only, not hard-asserted). Live DF and live HEAD
printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not
hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets108-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets108/seed-audit.md`, df
  token flipped `DF_FREE 8174690304`->`DF_FREE 8174690305`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets108-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets108-harness-postclean.log`), seed FAIL
  (`logs/phase-assets108-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets108-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets108.py`,
`logs/phase-assets108-*.log`.
