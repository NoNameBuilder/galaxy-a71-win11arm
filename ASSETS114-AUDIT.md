# ASSETS114 audit — disk + out/ assets snapshot #114 (report only)

Lane ASSETS114. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets114/` (removed at end, verified absent).
Logs: `logs/phase-assets114-*.log`. Harness: `scripts/test-assets114.py`.

Sources read: `ASSETS113-AUDIT.md` (DF 8144498688 start ->
8144228352 end, margin +702578688 start / +702308352 end,
HEAD 734e6ab1 PUSH189-briefed-at-spawn, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE116-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, landed before snapshot; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS113),
`STATUS99-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, landed before snapshot;
DF/HEAD tokens in that file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets114-snapshot.log`, rc0, scratch
`tmp/phase-assets114/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets114-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets114-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:50:29.442285+02:00 start,
2026-12-12T05:50:32.087706+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS113; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets114-snapshot.log`):
DF_FREE 8134885376

Arithmetic: 8134885376-8144498688=-9613312
Arithmetic: 8134885376-8144228352=-9342976
Arithmetic: 8134885376-8146513920=-11628544
Arithmetic: 8134885376-8146345984=-11460608
Arithmetic: 8134885376-8157057024=-22171648
Arithmetic: 8134885376-8156082176=-21196800
Arithmetic: 8134885376-8159399936=-24514560
Arithmetic: 8134885376-8158867456=-23982080
Arithmetic: 8134885376-8168980480=-34095104
Arithmetic: 8134885376-8172650496=-37765120
Arithmetic: 8134885376-8174690304=-39804928
Arithmetic: 8134885376-8174174208=-39288832
Arithmetic: 8134885376-8180285440=-45400064
Arithmetic: 8134885376-8178036736=-43151360
Arithmetic: 8134885376-8189480960=-54595584
Arithmetic: 8134885376-8188452864=-53567488
Arithmetic: 8134885376-8192868352=-57982976
Arithmetic: 8134885376-8195878912=-60993536
Arithmetic: 8134885376-8200982528=-66097152
Arithmetic: 8134885376-8192176128=-57290752
Arithmetic: 8134885376-8207802368=-72916992
Arithmetic: 8134885376-8206319616=-71434240
Arithmetic: 8134885376-8214323200=-79437824
Arithmetic: 8134885376-8214110208=-79224832
Arithmetic: 8134885376-8226762752=-91877376
Arithmetic: 8134885376-8224411648=-89526272
Arithmetic: 8134885376-8238333952=-103448576
Arithmetic: 8134885376-8232910848=-98025472
Arithmetic: 8134885376-8245518336=-110632960
Arithmetic: 8134885376-8241876992=-106991616
Arithmetic: 8134885376-8247971840=-113086464
Arithmetic: 8134885376-8245596160=-110710784
Arithmetic: 8134885376-8225357824=-90472448
Arithmetic: 8134885376-8256729088=-121843712
Arithmetic: 8134885376-8269012992=-134127616
Arithmetic: 8134885376-8262897664=-128012288
Arithmetic: 8134885376-8267870208=-132984832
Arithmetic: 8134885376-8267149312=-132263936
Arithmetic: 8134885376-8272089088=-137203712
Arithmetic: 8134885376-8271847424=-136962048
Arithmetic: 8134885376-8273739776=-138854400
Arithmetic: 8134885376-8273690624=-138805248
Arithmetic: 8134885376-8288169984=-153284608
Arithmetic: 8134885376-8288092160=-153206784
Arithmetic: 8134885376-8293601280=-158715904
Arithmetic: 8134885376-8260710400=-125825024
Arithmetic: 8134885376-8227926016=-93040640
Arithmetic: 8134885376-8211337216=-76451840
Arithmetic: 8134885376-8185745408=-50860032
Arithmetic: 8134885376-7441920000=692965376
Arithmetic: 8134713344-8134885376=-172032
Arithmetic: 8134713344-7441920000=692793344
Arithmetic: 8134713344-8144498688=-9785344
Arithmetic: 8134713344-8144228352=-9515008
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS114 now (start snapshot) | 8134885376 | — |
| ASSETS113 start baseline | 8144498688 | -9613312 |
| ASSETS113 end baseline | 8144228352 | -9342976 |
| ASSETS112 start baseline | 8146513920 | -11628544 |
| ASSETS112 end baseline | 8146345984 | -11460608 |
| ASSETS111 start baseline | 8157057024 | -22171648 |
| ASSETS111 end baseline | 8156082176 | -21196800 |
| ASSETS110 start baseline | 8159399936 | -24514560 |
| ASSETS110 end baseline | 8158867456 | -23982080 |
| ASSETS109 start baseline | 8168980480 | -34095104 |
| ASSETS109 end baseline | 8172650496 | -37765120 |
| ASSETS108 start baseline | 8174690304 | -39804928 |
| ASSETS108 end baseline | 8174174208 | -39288832 |
| ASSETS107 start baseline | 8180285440 | -45400064 |
| ASSETS107 end baseline | 8178036736 | -43151360 |
| ASSETS106 start baseline | 8189480960 | -54595584 |
| ASSETS106 end baseline | 8188452864 | -53567488 |
| ASSETS105 start baseline | 8192868352 | -57982976 |
| ASSETS105 end baseline | 8195878912 | -60993536 |
| ASSETS104 start baseline | 8200982528 | -66097152 |
| ASSETS104 end baseline | 8192176128 | -57290752 |
| ASSETS103 start baseline | 8207802368 | -72916992 |
| ASSETS103 end baseline | 8206319616 | -71434240 |
| ASSETS102 start baseline | 8214323200 | -79437824 |
| ASSETS102 end baseline | 8214110208 | -79224832 |
| ASSETS101 start baseline | 8226762752 | -91877376 |
| ASSETS101 end baseline | 8224411648 | -89526272 |
| ASSETS100 start baseline | 8238333952 | -103448576 |
| ASSETS100 end baseline | 8232910848 | -98025472 |
| ASSETS99 start baseline | 8245518336 | -110632960 |
| ASSETS99 end baseline | 8241876992 | -106991616 |
| ASSETS98 start baseline | 8247971840 | -113086464 |
| ASSETS98 end baseline | 8245596160 | -110710784 |
| ASSETS97 start baseline | 8225357824 | -90472448 |
| ASSETS97 end baseline | 8256729088 | -121843712 |
| ASSETS96 start baseline | 8269012992 | -134127616 |
| ASSETS96 end baseline | 8262897664 | -128012288 |
| ASSETS95 start baseline | 8267870208 | -132984832 |
| ASSETS95 end baseline | 8267149312 | -132263936 |
| ASSETS94 start baseline | 8272089088 | -137203712 |
| ASSETS94 end baseline | 8271847424 | -136962048 |
| ASSETS93 start baseline | 8273739776 | -138854400 |
| ASSETS93 end baseline | 8273690624 | -138805248 |
| ASSETS92 start baseline | 8288169984 | -153284608 |
| ASSETS92 end baseline | 8288092160 | -153206784 |
| ASSETS91 start baseline | 8293601280 | -158715904 |
| ASSETS91 end baseline | 8260710400 | -125825024 |
| ASSETSTMPIMAGE100 probe baseline | 8227926016 | -93040640 |
| ASSETSTMPIMAGE102 probe baseline | 8211337216 | -76451840 |
| ASSETSTMPIMAGE107 probe baseline | 8185745408 | -50860032 |
| Build gate | 7441920000 | +692965376 margin now |

Gate verdict: live free 8134885376 B ≥ 7441920000 B build gate — PASS,
margin +692965376 B. Vs ASSETS113 start 8144498688: -9613312 B
(margin +702578688 at its start); vs ASSETS113 end
8144228352: -9342976 B (margin +702308352 at its end); vs ASSETS112 start
8146513920: -11628544 B (margin +704593920 at its start); vs ASSETS112 end 8146345984: -11460608 B
(margin +704425984 at its end); vs ASSETS111 start
8157057024: -22171648 B (margin +715137024 at its start); vs ASSETS111 end 8156082176: -21196800 B
(margin +714162176 at its end); vs ASSETS110 start
8159399936: -24514560 B (margin +717479936 at its start); vs ASSETS110 end 8158867456: -23982080 B
(margin +716947456 at its end); vs ASSETS109 start
8168980480: -34095104 B (margin +727060480 at its start); vs ASSETS109 end 8172650496: -37765120 B
(margin +730730496 at its end); vs ASSETS108 start
8174690304: -39804928 B (margin +732770304 at its start); vs ASSETS108 end 8174174208: -39288832 B
(margin +732254208 at its end); vs ASSETS107 start
8180285440: -45400064 B (margin +738365440 at its start); vs ASSETS107 end 8178036736: -43151360 B
(margin +736116736 at its end); vs ASSETS106 start
8189480960: -54595584 B (margin +747560960 at its start); vs ASSETS106 end 8188452864: -53567488 B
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
ASSETS110 end +716947456, ASSETS111 end +714162176, ASSETS112 end +704425984,
ASSETS113 end +702308352.
Older start/probe margins: ASSETS105 start +750948352,
ASSETS104 start +759062528, ASSETS103 start +765882368,
ASSETS102 start +772403200, ASSETS101 start +784842752,
ASSETS100 start +796413952, ASSETS99 start +803598336,
ASSETS98 start +806051840, ASSETS97 start +783437824,
ASSETS96 start +827092992, ASSETS95 start +825950208,
ASSETS94 start +830169088, ASSETS93 start +831819776,
ASSETS92 start +846249984, ASSETS91 start +851681280, ASSETS112 start +704593920,
ASSETS113 start +702578688,
TMPIMAGE100 probe +786006016, TMPIMAGE102 probe +769417216,
TMPIMAGE107 probe +743825408.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8134885376 -> 8134713344 -172032 B, still PASS
margin +692793344 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~702MB declining series carried (ASSETS113 end +702308352);
this lane ~692965376 B ~693MB start / ~693MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets114-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS113 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS113 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS113 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE116/STATUS99 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS113).

Live names at start snapshot (exact, `logs/phase-assets114-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS113/TMPIMAGE115. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets114-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS113 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE115,
now (2026-12-12T05:50+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS113, not re-measured this lane).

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
at ASSETS113 start 14.698/16.202/14.702h remaining;
at this lane start 14.602/16.106/14.606h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE116 sibling (this lane — present start+end):
TMPIMAGE116/115/STATUS99/ASSETS113 sibling lines follow in section 3 lists below.

`TMPIMAGE116-AUDIT.md` PRESENT at start+end snapshots (20512 B).
`TMPIMAGE115-AUDIT.md` PRESENT at start+end snapshots (20364 B).
`TMPIMAGE114-AUDIT.md` PRESENT at start+end snapshots (19865 B).
`TMPIMAGE113-AUDIT.md` PRESENT at start+end snapshots (19977 B).
`TMPIMAGE112-AUDIT.md` PRESENT at start+end snapshots (19555 B).
`TMPIMAGE111-AUDIT.md` PRESENT at start+end snapshots (19058 B).

`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B).
`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B).
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).
`STATUS94-AUDIT.md` PRESENT at start+end snapshots (43510 B).

`ASSETS113-AUDIT.md` PRESENT at start+end snapshots (25932 B).
`ASSETS112-AUDIT.md` PRESENT at start+end snapshots (24997 B).
`ASSETS111-AUDIT.md` PRESENT at start+end snapshots (22948 B).
`ASSETS110-AUDIT.md` PRESENT at start+end snapshots (21894 B).
`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B).
`ASSETS108-AUDIT.md` PRESENT at start+end snapshots (20277 B).

`PUSH193-AUDIT.md` ABSENT at start+end snapshots.
`PUSH192-AUDIT.md` ABSENT at start+end snapshots.
`PUSH191-AUDIT.md` ABSENT at start+end snapshots.
`PUSH190-AUDIT.md` PRESENT at start+end snapshots (4349 B).
`PUSH189-AUDIT.md` PRESENT at start+end snapshots (4190 B).
`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B).

`HEALTH125-AUDIT.md` PRESENT at start+end snapshots (19081 B).
`HEALTH124-AUDIT.md` PRESENT at start+end snapshots (17588 B).
`HEALTH123-AUDIT.md` PRESENT at start+end snapshots (16375 B).
`HEALTH122-AUDIT.md` PRESENT at start+end snapshots (16358 B).
`HEALTH121-AUDIT.md` PRESENT at start+end snapshots (16072 B).
`HEALTH120-AUDIT.md` PRESENT at start+end snapshots (15443 B).
`HEALTH119-AUDIT.md` PRESENT at start+end snapshots (15904 B).
`HEALTH118-AUDIT.md` PRESENT at start+end snapshots (16210 B).
`HEALTH117-AUDIT.md` PRESENT at start+end snapshots (15971 B).

`RELEASE95-AUDIT.md` PRESENT at start+end snapshots (27935 B).
`RELEASE94-AUDIT.md` PRESENT at start+end snapshots (27691 B).
`RELEASE93-AUDIT.md` PRESENT at start+end snapshots (27626 B).
`RELEASE92-AUDIT.md` PRESENT at start+end snapshots (27897 B).
`RELEASE91-AUDIT.md` PRESENT at start+end snapshots (27941 B).
`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B).
`RELEASE89-AUDIT.md` PRESENT at start+end snapshots (28834 B).
`RELEASE88-AUDIT.md` PRESENT at start+end snapshots (26886 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 734e6ab1 per ASSETS113 spawn
  (PUSH189 briefed) — live HEAD moved during this lane: first probe
  010b8177 (push189 record), then snapshot start+end:
  977939417929662d845c80a97eacc12ce922d913 is HEAD, parent
  010b8177d0ba24b3c1a23accaa5e1540a7774f51 token 010b8177, grandparent
  734e6ab1271e2e0bb0a49171027612666fdbaa8d token 734e6ab1.
  Briefed token 734e6ab1 is now grandparent, not HEAD;
  `PUSH190-AUDIT.md` PRESENT 4349 B at start+end snapshots and HEAD
  97793941 is the PUSH190 record bundle (subject
  `work: push190 record, status97, release91, health117, assets104, tmpimage92`);
  parent 010b8177 subject is
  `work: push189 record, status96, release90, health116, assets103, tmpimage91`;
  grandparent 734e6ab1 subject is `work: push188 record, status95, release89, health115, assets102, tmpimage90`.
- Recorded start snapshot (`logs/phase-assets114-snapshot.log`):
  HEAD_SHORT 9779394, token 97793941, token 9779394, HEAD_FULL
  `977939417929662d845c80a97eacc12ce922d913`,
  parent
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` (token 010b8177, short 010b817),
  grandparent
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d` (token 734e6ab1, short 734e6ab),
  subject
  `work: push190 record, status97, release91, health117, assets104, tmpimage92`.
  Parent subject
  `work: push189 record, status96, release90, health116, assets103, tmpimage91`.
- Recorded end snapshot (`logs/phase-assets114-snapshot-end.log`):
  HEAD_SHORT 9779394, token 97793941, token 9779394, HEAD_FULL
  `977939417929662d845c80a97eacc12ce922d913`,
  parent
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` (token 010b8177),
  grandparent
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d` (token 734e6ab1),
  subject
  `work: push190 record, status97, release91, health117, assets104, tmpimage92`.
  HEAD stable between start and end snapshots (97793941 -> 97793941):
  `PUSH193-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH192-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH191-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH190-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots.
- HEAD actual: 97793941 at start snapshot and 97793941 at end snapshot —
  start full 977939417929662d845c80a97eacc12ce922d913 verified above;
  end full 977939417929662d845c80a97eacc12ce922d913 verified above;
  briefed token 734e6ab1 is grandparent (PUSH190 audit PRESENT 4349 B on disk, its bundle commit is HEAD);
  tokens 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394,
  010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817,
  734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab,
  bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323,
  d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f,
  6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e,
  fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e,
  f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66,
  81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef,
  c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc,
  de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;
  `PUSH193-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH192-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH191-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH190-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE116-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS99-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS113-AUDIT.md` PRESENT at start+end snapshots.
- PUSH191 may land note: `PUSH191-AUDIT.md` ABSENT at start+end snapshots;
  PUSH191 record commit not yet HEAD (PUSH191 may land note, HEAD still 97793941);
  PUSH190 audit PRESENT and its bundle commit is HEAD (HEAD
  97793941 is PUSH190 record substrate), so a PUSH191 bundle may
  advance HEAD beyond 97793941 (PUSH191 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (97793941, 010b8177, 734e6ab1, bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).
  PUSH193 may land note carried for continuity.
  PUSH192 may land note carried for continuity.
  PUSH191 may land note carried for continuity.
  PUSH190 may land note carried for continuity (superseded, landed as HEAD 97793941).
  PUSH189 may land note carried for continuity (superseded, landed as HEAD 010b8177).
  PUSH188 may land note carried for continuity (superseded, landed as HEAD 734e6ab1).
  PUSH187 may land note carried for continuity (superseded, landed as HEAD bab4323c).
  PUSH186 may land note carried for continuity (superseded, landed as HEAD d89975f1).
  PUSH185 may land note carried for continuity (superseded, landed as HEAD 6ba012e9).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).

## Harness / seed / cleanup

`scripts/test-assets114.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8134885376`, ASSETS113 start
8144498688 delta -9613312 + arithmetic 8134885376-8144498688=-9613312,
ASSETS113 end 8144228352 delta -9342976 + arithmetic 8134885376-8144228352=-9342976,
gate 7441920000 + margin 692965376 + arithmetic
8134885376-7441920000=692965376 + PASS, end DF 8134713344 delta
-172032 + arithmetic 8134713344-8134885376=-172032 + end margin
692793344 + arithmetic 8134713344-7441920000=692793344,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 977939417929662d845c80a97eacc12ce922d913 full
HEAD token + 97793941 token + 9779394 token +
010b8177d0ba24b3c1a23accaa5e1540a7774f51 full parent/010b8177 token + 010b8177 token + 010b817 token +
734e6ab1271e2e0bb0a49171027612666fdbaa8d full grandparent token + 734e6ab1 token + 734e6ab token +
bab4323c622dc8e8413d3308c8aab2bbf9b2e344 full token + bab4323c token + bab4323 token +
d89975f1b3abdb7c7eabf63c33137f122be85991 full token + d89975f1 token + d89975f token +
6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 full token + 6ba012e9 token + 6ba012e token +
fd10e1ea54a120cda0bdddc00d653707e3d911b4 full token + fd10e1ea token + fd10e1e token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full token + c10d4bc4 token + c10d4bc token,
PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE116-AUDIT.md` PRESENT token,
`TMPIMAGE115-AUDIT.md` PRESENT token,
`TMPIMAGE114-AUDIT.md` PRESENT token,
`STATUS99-AUDIT.md` PRESENT token,
`STATUS98-AUDIT.md` PRESENT token,
`STATUS97-AUDIT.md` PRESENT token,
`ASSETS113-AUDIT.md` PRESENT token,
`ASSETS112-AUDIT.md` PRESENT token,
`PUSH193-AUDIT.md` ABSENT token,
`PUSH192-AUDIT.md` ABSENT token,
`PUSH191-AUDIT.md` ABSENT token,
`PUSH190-AUDIT.md` PRESENT token,
`PUSH189-AUDIT.md` PRESENT token,
`PUSH188-AUDIT.md` PRESENT token,
`PUSH187-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.743/16.247/14.747 + 14.732/16.236/14.735 + 14.698/16.202/14.702 + 14.602/16.106/14.606,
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

- Normal: PASS rc0 (`logs/phase-assets114-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets114/seed-audit.md`, df
  token flipped `DF_FREE 8134885376`->`DF_FREE 8134885377`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets114-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets114-harness-postclean.log`), seed FAIL
  (`logs/phase-assets114-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets114-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets114.py`,
`logs/phase-assets114-*.log`.
