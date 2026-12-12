# ASSETS113 audit — disk + out/ assets snapshot #113 (report only)

Lane ASSETS113. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets113/` (removed at end, verified absent).
Logs: `logs/phase-assets113-*.log`. Harness: `scripts/test-assets113.py`.

Sources read: `ASSETS112-AUDIT.md` (DF 8146513920 start ->
8146345984 end, margin +704593920 start / +704425984 end,
HEAD 734e6ab1 PUSH189-briefed-at-spawn, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE115-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS112),
`STATUS98-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; DF/HEAD tokens in that
file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets113-snapshot.log`, rc0, scratch
`tmp/phase-assets113/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets113-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets113-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:44:45.406475+02:00 start,
2026-12-12T05:44:49.924776+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS112; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets113-snapshot.log`):
DF_FREE 8144498688

Arithmetic: 8144498688-8146513920=-2015232
Arithmetic: 8144498688-8146345984=-1847296
Arithmetic: 8144498688-8157057024=-12558336
Arithmetic: 8144498688-8156082176=-11583488
Arithmetic: 8144498688-8159399936=-14901248
Arithmetic: 8144498688-8158867456=-14368768
Arithmetic: 8144498688-8168980480=-24481792
Arithmetic: 8144498688-8172650496=-28151808
Arithmetic: 8144498688-8174690304=-30191616
Arithmetic: 8144498688-8174174208=-29675520
Arithmetic: 8144498688-8180285440=-35786752
Arithmetic: 8144498688-8178036736=-33538048
Arithmetic: 8144498688-8189480960=-44982272
Arithmetic: 8144498688-8188452864=-43954176
Arithmetic: 8144498688-8192868352=-48369664
Arithmetic: 8144498688-8195878912=-51380224
Arithmetic: 8144498688-8200982528=-56483840
Arithmetic: 8144498688-8192176128=-47677440
Arithmetic: 8144498688-8207802368=-63303680
Arithmetic: 8144498688-8206319616=-61820928
Arithmetic: 8144498688-8214323200=-69824512
Arithmetic: 8144498688-8214110208=-69611520
Arithmetic: 8144498688-8226762752=-82264064
Arithmetic: 8144498688-8224411648=-79912960
Arithmetic: 8144498688-8238333952=-93835264
Arithmetic: 8144498688-8232910848=-88412160
Arithmetic: 8144498688-8245518336=-101019648
Arithmetic: 8144498688-8241876992=-97378304
Arithmetic: 8144498688-8247971840=-103473152
Arithmetic: 8144498688-8245596160=-101097472
Arithmetic: 8144498688-8225357824=-80859136
Arithmetic: 8144498688-8256729088=-112230400
Arithmetic: 8144498688-8269012992=-124514304
Arithmetic: 8144498688-8262897664=-118398976
Arithmetic: 8144498688-8267870208=-123371520
Arithmetic: 8144498688-8267149312=-122650624
Arithmetic: 8144498688-8272089088=-127590400
Arithmetic: 8144498688-8271847424=-127348736
Arithmetic: 8144498688-8273739776=-129241088
Arithmetic: 8144498688-8273690624=-129191936
Arithmetic: 8144498688-8288169984=-143671296
Arithmetic: 8144498688-8288092160=-143593472
Arithmetic: 8144498688-8293601280=-149102592
Arithmetic: 8144498688-8260710400=-116211712
Arithmetic: 8144498688-8227926016=-83427328
Arithmetic: 8144498688-8211337216=-66838528
Arithmetic: 8144498688-8185745408=-41246720
Arithmetic: 8144498688-7441920000=702578688
Arithmetic: 8144228352-8144498688=-270336
Arithmetic: 8144228352-7441920000=702308352
Arithmetic: 8144228352-8146513920=-2285568
Arithmetic: 8144228352-8146345984=-2117632
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS113 now (start snapshot) | 8144498688 | — |
| ASSETS112 start baseline | 8146513920 | -2015232 |
| ASSETS112 end baseline | 8146345984 | -1847296 |
| ASSETS111 start baseline | 8157057024 | -12558336 |
| ASSETS111 end baseline | 8156082176 | -11583488 |
| ASSETS110 start baseline | 8159399936 | -14901248 |
| ASSETS110 end baseline | 8158867456 | -14368768 |
| ASSETS109 start baseline | 8168980480 | -24481792 |
| ASSETS109 end baseline | 8172650496 | -28151808 |
| ASSETS108 start baseline | 8174690304 | -30191616 |
| ASSETS108 end baseline | 8174174208 | -29675520 |
| ASSETS107 start baseline | 8180285440 | -35786752 |
| ASSETS107 end baseline | 8178036736 | -33538048 |
| ASSETS106 start baseline | 8189480960 | -44982272 |
| ASSETS106 end baseline | 8188452864 | -43954176 |
| ASSETS105 start baseline | 8192868352 | -48369664 |
| ASSETS105 end baseline | 8195878912 | -51380224 |
| ASSETS104 start baseline | 8200982528 | -56483840 |
| ASSETS104 end baseline | 8192176128 | -47677440 |
| ASSETS103 start baseline | 8207802368 | -63303680 |
| ASSETS103 end baseline | 8206319616 | -61820928 |
| ASSETS102 start baseline | 8214323200 | -69824512 |
| ASSETS102 end baseline | 8214110208 | -69611520 |
| ASSETS101 start baseline | 8226762752 | -82264064 |
| ASSETS101 end baseline | 8224411648 | -79912960 |
| ASSETS100 start baseline | 8238333952 | -93835264 |
| ASSETS100 end baseline | 8232910848 | -88412160 |
| ASSETS99 start baseline | 8245518336 | -101019648 |
| ASSETS99 end baseline | 8241876992 | -97378304 |
| ASSETS98 start baseline | 8247971840 | -103473152 |
| ASSETS98 end baseline | 8245596160 | -101097472 |
| ASSETS97 start baseline | 8225357824 | -80859136 |
| ASSETS97 end baseline | 8256729088 | -112230400 |
| ASSETS96 start baseline | 8269012992 | -124514304 |
| ASSETS96 end baseline | 8262897664 | -118398976 |
| ASSETS95 start baseline | 8267870208 | -123371520 |
| ASSETS95 end baseline | 8267149312 | -122650624 |
| ASSETS94 start baseline | 8272089088 | -127590400 |
| ASSETS94 end baseline | 8271847424 | -127348736 |
| ASSETS93 start baseline | 8273739776 | -129241088 |
| ASSETS93 end baseline | 8273690624 | -129191936 |
| ASSETS92 start baseline | 8288169984 | -143671296 |
| ASSETS92 end baseline | 8288092160 | -143593472 |
| ASSETS91 start baseline | 8293601280 | -149102592 |
| ASSETS91 end baseline | 8260710400 | -116211712 |
| TMPIMAGE100 probe baseline | 8227926016 | -83427328 |
| TMPIMAGE102 probe baseline | 8211337216 | -66838528 |
| TMPIMAGE107 probe baseline | 8185745408 | -41246720 |
| Build gate | 7441920000 | +702578688 margin now |

Gate verdict: live free 8144498688 B ≥ 7441920000 B build gate — PASS,
margin +702578688 B. Vs ASSETS112 start 8146513920: -2015232 B
(margin +704593920 at its start); vs ASSETS112 end
8146345984: -1847296 B (margin +704425984 at its end); vs ASSETS111 start
8157057024: -12558336 B (margin +715137024 at its start); vs ASSETS111 end 8156082176: -11583488 B
(margin +714162176 at its end); vs ASSETS110 start
8159399936: -14901248 B (margin +717479936 at its start); vs ASSETS110 end 8158867456: -14368768 B
(margin +716947456 at its end); vs ASSETS109 start
8168980480: -24481792 B (margin +727060480 at its start); vs ASSETS109 end 8172650496: -28151808 B
(margin +730730496 at its end); vs ASSETS108 start
8174690304: -30191616 B (margin +732770304 at its start); vs ASSETS108 end 8174174208: -29675520 B
(margin +732254208 at its end); vs ASSETS107 start
8180285440: -35786752 B (margin +738365440 at its start); vs ASSETS107 end 8178036736: -33538048 B
(margin +736116736 at its end); vs ASSETS106 start
8189480960: -44982272 B (margin +747560960 at its start); vs ASSETS106 end 8188452864: -43954176 B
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
ASSETS107 end +736116736, ASSETS108 end +732254208, ASSETS109 end +730730496,
ASSETS110 end +716947456, ASSETS111 end +714162176, ASSETS112 end +704425984.
Older start/probe margins: ASSETS105 start +750948352,
ASSETS104 start +759062528, ASSETS103 start +765882368,
ASSETS102 start +772403200, ASSETS101 start +784842752,
ASSETS100 start +796413952, ASSETS99 start +803598336,
ASSETS98 start +806051840, ASSETS97 start +783437824,
ASSETS96 start +827092992, ASSETS95 start +825950208,
ASSETS94 start +830169088, ASSETS93 start +831819776,
ASSETS92 start +846249984, ASSETS91 start +851681280, ASSETS112 start +704593920,
TMPIMAGE100 probe +786006016, TMPIMAGE102 probe +769417216,
TMPIMAGE107 probe +743825408.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8144498688 -> 8144228352 -270336 B, still PASS
margin +702308352 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~704MB declining series carried (ASSETS112 end +704425984);
this lane ~702578688 B ~703MB start / ~702MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets113-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS112 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS112 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS112 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE115/STATUS98 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS112).

Live names at start snapshot (exact, `logs/phase-assets113-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS112/TMPIMAGE114. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets113-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS112 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE114,
now (2026-12-12T05:44+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS112, not re-measured this lane).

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
at ASSETS108 start 14.863/16.367/14.866h remaining;
at ASSETS109 start 14.843/16.347/14.847h remaining;
at ASSETS110 start 14.812/16.316/14.816h remaining;
at ASSETS111 start 14.764/16.268/14.768h remaining;
at ASSETS112 start 14.732/16.236/14.735h remaining;
at TMPIMAGE114 probe 14.743/16.247/14.747h remaining;
at this lane start 14.698/16.202/14.702h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE115 sibling (this lane — absent start+end):
`TMPIMAGE115-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`TMPIMAGE115-AUDIT.md` ABSENT at end snapshot this lane.
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE102.
`TMPIMAGE114-AUDIT.md` PRESENT at start+end snapshots (19865 B).
`TMPIMAGE113-AUDIT.md` PRESENT at start+end snapshots (19977 B).
`TMPIMAGE112-AUDIT.md` PRESENT at start+end snapshots (19555 B).
`TMPIMAGE111-AUDIT.md` PRESENT at start+end snapshots (19058 B).
`TMPIMAGE110-AUDIT.md` PRESENT at start+end snapshots (19572 B).

STATUS98 sibling (this lane — absent start+end):
`STATUS98-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent).
`STATUS98-AUDIT.md` ABSENT at end snapshot this lane.
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).
`STATUS94-AUDIT.md` PRESENT at start+end snapshots (43510 B).
`STATUS93-AUDIT.md` PRESENT at start+end snapshots (46690 B).

`ASSETS112-AUDIT.md` PRESENT at start+end snapshots (24997 B, completed).
`ASSETS111-AUDIT.md` PRESENT at start+end snapshots (22948 B).
`ASSETS110-AUDIT.md` PRESENT at start+end snapshots (21894 B).
`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B).
`ASSETS108-AUDIT.md` PRESENT at start+end snapshots (20277 B).
`ASSETS107-AUDIT.md` PRESENT at start+end snapshots (20482 B).
`PUSH192-AUDIT.md` ABSENT at start+end snapshots.
`PUSH191-AUDIT.md` ABSENT at start+end snapshots.
`PUSH190-AUDIT.md` ABSENT at start+end snapshots.
`PUSH189-AUDIT.md` PRESENT at start+end snapshots (4190 B).
`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B).
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B).
`HEALTH124-AUDIT.md` PRESENT at start+end snapshots (17588 B).
`HEALTH123-AUDIT.md` PRESENT at start+end snapshots (16375 B).
`HEALTH122-AUDIT.md` PRESENT at start+end snapshots (16358 B).
`HEALTH121-AUDIT.md` PRESENT at start+end snapshots (16072 B).
`HEALTH120-AUDIT.md` PRESENT at start+end snapshots (15443 B).
`HEALTH119-AUDIT.md` PRESENT at start+end snapshots (15904 B).
`HEALTH118-AUDIT.md` PRESENT at start+end snapshots (16210 B).
`HEALTH117-AUDIT.md` PRESENT at start+end snapshots (15971 B).
`HEALTH116-AUDIT.md` PRESENT at start+end snapshots (16387 B).
`RELEASE94-AUDIT.md` PRESENT at start+end snapshots (27691 B).
`RELEASE93-AUDIT.md` PRESENT at start+end snapshots (27626 B).
`RELEASE92-AUDIT.md` PRESENT at start+end snapshots (27897 B).
`RELEASE91-AUDIT.md` PRESENT at start+end snapshots (27941 B).
`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B).
`RELEASE89-AUDIT.md` PRESENT at start+end snapshots (28834 B).
`RELEASE88-AUDIT.md` PRESENT at start+end snapshots (26886 B).
`RELEASE87-AUDIT.md` PRESENT at start+end snapshots (28775 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 734e6ab1 per ASSETS112 spawn
  (PUSH189 briefed) — live HEAD at start+end snapshots:
  734e6ab1271e2e0bb0a49171027612666fdbaa8d is HEAD, parent
  bab4323c622dc8e8413d3308c8aab2bbf9b2e344 token bab4323c, grandparent
  d89975f1b3abdb7c7eabf63c33137f122be85991 token d89975f1.
  `PUSH189-AUDIT.md` PRESENT 4190 B at start+end snapshots, but HEAD
  still 734e6ab1 (PUSH189 record bundle not yet committed HEAD;
  HEAD 734e6ab1 is the PUSH188 record bundle created by PUSH188 lane,
  parent `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, subject
  `work: push187 record, status94, release88, health114, assets101, tmpimage89`);
  HEAD 734e6ab1 subject is `work: push188 record, status95, release89, health115, assets102, tmpimage90`.
- Recorded start snapshot (`logs/phase-assets113-snapshot.log`):
  HEAD_SHORT 734e6ab, token 734e6ab1, token 734e6ab, HEAD_FULL
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`,
  parent
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (token bab4323c, short bab4323),
  grandparent
  `d89975f1b3abdb7c7eabf63c33137f122be85991` (token d89975f1, short d89975f),
  subject
  `work: push188 record, status95, release89, health115, assets102, tmpimage90`.
  Parent subject
  `work: push187 record, status94, release88, health114, assets101, tmpimage89`.
- Recorded end snapshot (`logs/phase-assets113-snapshot-end.log`):
  HEAD_SHORT 734e6ab, token 734e6ab1, token 734e6ab, HEAD_FULL
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`,
  parent
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (token bab4323c),
  grandparent
  `d89975f1b3abdb7c7eabf63c33137f122be85991` (token d89975f1),
  subject
  `work: push188 record, status95, release89, health115, assets102, tmpimage90`.
  HEAD stable between start and end snapshots (734e6ab1 -> 734e6ab1):
  `PUSH192-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH191-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH190-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: 734e6ab1 at start snapshot and 734e6ab1 at end snapshot —
  start full 734e6ab1271e2e0bb0a49171027612666fdbaa8d verified above;
  end full 734e6ab1271e2e0bb0a49171027612666fdbaa8d verified above;
  briefed token 734e6ab1 is HEAD (PUSH189 audit PRESENT 4190 B on disk, its bundle commit not yet HEAD);
  tokens 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab,
  bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323,
  d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f,
  6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e,
  fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e,
  f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66,
  81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;
  `PUSH192-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH191-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH190-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE115-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS98-AUDIT.md` ABSENT at start+end snapshots;
  `ASSETS112-AUDIT.md` PRESENT at start+end snapshots.
- PUSH190 may land note: `PUSH190-AUDIT.md` ABSENT at start+end snapshots;
  PUSH190 record commit not yet HEAD (PUSH190 may land note, HEAD still 734e6ab1);
  PUSH189 audit PRESENT and its bundle commit is not yet HEAD (HEAD
  734e6ab1 is PUSH188 record substrate), so a PUSH189/PUSH190 bundle may
  advance HEAD beyond 734e6ab1 (PUSH190 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (734e6ab1, bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).
  PUSH192 may land note carried for continuity.
  PUSH191 may land note carried for continuity.
  PUSH190 may land note carried for continuity.
  PUSH189 may land note carried for continuity.
  PUSH188 may land note carried for continuity (superseded, landed as HEAD 734e6ab1).
  PUSH187 may land note carried for continuity (superseded, landed as HEAD bab4323c).
  PUSH186 may land note carried for continuity (superseded, landed as HEAD d89975f1).
  PUSH185 may land note carried for continuity (superseded, landed as HEAD 6ba012e9).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).

## Harness / seed / cleanup

`scripts/test-assets113.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8144498688`, ASSETS112 start
8146513920 delta -2015232 + arithmetic 8144498688-8146513920=-2015232,
ASSETS112 end 8146345984 delta -1847296 + arithmetic 8144498688-8146345984=-1847296,
gate 7441920000 + margin 702578688 + arithmetic
8144498688-7441920000=702578688 + PASS, end DF 8144228352 delta
-270336 + arithmetic 8144228352-8144498688=-270336 + end margin
702308352 + arithmetic 8144228352-7441920000=702308352,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 734e6ab1271e2e0bb0a49171027612666fdbaa8d full
HEAD token + 734e6ab1 token + 734e6ab token +
bab4323c622dc8e8413d3308c8aab2bbf9b2e344 full parent/bab4323c token + bab4323c token + bab4323 token +
d89975f1b3abdb7c7eabf63c33137f122be85991 full grandparent token + d89975f1 token + d89975f token +
6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 full token + 6ba012e9 token + 6ba012e token +
fd10e1ea54a120cda0bdddc00d653707e3d911b4 full token + fd10e1ea token + fd10e1e token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full token + c10d4bc4 token + c10d4bc token,
PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE115-AUDIT.md` ABSENT token,
`TMPIMAGE114-AUDIT.md` PRESENT token,
`TMPIMAGE113-AUDIT.md` PRESENT token,
`STATUS98-AUDIT.md` ABSENT token,
`STATUS97-AUDIT.md` PRESENT token,
`STATUS96-AUDIT.md` PRESENT token,
`STATUS95-AUDIT.md` PRESENT token,
`ASSETS112-AUDIT.md` PRESENT token,
`ASSETS111-AUDIT.md` PRESENT token,
`PUSH192-AUDIT.md` ABSENT token,
`PUSH191-AUDIT.md` ABSENT token,
`PUSH190-AUDIT.md` ABSENT token,
`PUSH189-AUDIT.md` PRESENT token,
`PUSH188-AUDIT.md` PRESENT token,
`PUSH187-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.743/16.247/14.747 + 14.732/16.236/14.735 + 14.698/16.202/14.702,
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

- Normal: PASS rc0 (`logs/phase-assets113-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets113/seed-audit.md`, df
  token flipped `DF_FREE 8144498688`->`DF_FREE 8144498689`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets113-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets113-harness-postclean.log`), seed FAIL
  (`logs/phase-assets113-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets113-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets113.py`,
`logs/phase-assets113-*.log`.
