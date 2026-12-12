# ASSETS117 audit — disk + out/ assets snapshot #117 (report only)

Lane ASSETS117. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets117/` (removed at end, verified absent).
Logs: `logs/phase-assets117-*.log`. Harness: `scripts/test-assets117.py`.

Sources read: `ASSETS116-AUDIT.md` (DF 8120250368 start ->
8120197120 end, margin +678330368 start / +678277120 end,
HEAD 97793941 PUSH191-briefed-at-spawn, 15 imgs,
feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE119-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS116),
`STATUS101-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 45560 B; DF/HEAD tokens in that file not applicable).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets117-snapshot.log`, rc0, scratch
`tmp/phase-assets117/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets117-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets117-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:56:53.077657+02:00 start,
2026-12-12T05:56:56.464754+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS116; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets117-snapshot.log`):
DF_FREE 8114003968

Arithmetic: 8114003968-8120250368=-6246400
Arithmetic: 8114003968-8120197120=-6193152
Arithmetic: 8114003968-8129691648=-15687680
Arithmetic: 8114003968-8124850176=-10846208
Arithmetic: 8114003968-8134885376=-20881408
Arithmetic: 8114003968-8134713344=-20709376
Arithmetic: 8114003968-8144498688=-30494720
Arithmetic: 8114003968-8144228352=-30224384
Arithmetic: 8114003968-8146513920=-32509952
Arithmetic: 8114003968-8146345984=-32342016
Arithmetic: 8114003968-8157057024=-43053056
Arithmetic: 8114003968-8156082176=-42078208
Arithmetic: 8114003968-8159399936=-45395968
Arithmetic: 8114003968-8158867456=-44863488
Arithmetic: 8114003968-8168980480=-54976512
Arithmetic: 8114003968-8172650496=-58646528
Arithmetic: 8114003968-8174690304=-60686336
Arithmetic: 8114003968-8174174208=-60170240
Arithmetic: 8114003968-8180285440=-66281472
Arithmetic: 8114003968-8178036736=-64032768
Arithmetic: 8114003968-8189480960=-75476992
Arithmetic: 8114003968-8188452864=-74448896
Arithmetic: 8114003968-8192868352=-78864384
Arithmetic: 8114003968-8195878912=-81874944
Arithmetic: 8114003968-8200982528=-86978560
Arithmetic: 8114003968-8192176128=-78172160
Arithmetic: 8114003968-8207802368=-93798400
Arithmetic: 8114003968-8206319616=-92315648
Arithmetic: 8114003968-8214323200=-100319232
Arithmetic: 8114003968-8214110208=-100106240
Arithmetic: 8114003968-8226762752=-112758784
Arithmetic: 8114003968-8224411648=-110407680
Arithmetic: 8114003968-8238333952=-124329984
Arithmetic: 8114003968-8232910848=-118906880
Arithmetic: 8114003968-8245518336=-131514368
Arithmetic: 8114003968-8241876992=-127873024
Arithmetic: 8114003968-8247971840=-133967872
Arithmetic: 8114003968-8245596160=-131592192
Arithmetic: 8114003968-8225357824=-111353856
Arithmetic: 8114003968-8256729088=-142725120
Arithmetic: 8114003968-8269012992=-155009024
Arithmetic: 8114003968-8262897664=-148893696
Arithmetic: 8114003968-8267870208=-153866240
Arithmetic: 8114003968-8267149312=-153145344
Arithmetic: 8114003968-8272089088=-158085120
Arithmetic: 8114003968-8271847424=-157843456
Arithmetic: 8114003968-8273739776=-159735808
Arithmetic: 8114003968-8273690624=-159686656
Arithmetic: 8114003968-8288169984=-174166016
Arithmetic: 8114003968-8288092160=-174088192
Arithmetic: 8114003968-8293601280=-179597312
Arithmetic: 8114003968-8260710400=-146706432
Arithmetic: 8114003968-8227926016=-113922048
Arithmetic: 8114003968-8211337216=-97333248
Arithmetic: 8114003968-8185745408=-71741440
Arithmetic: 8114003968-7441920000=672083968
Arithmetic: 8113778688-8114003968=-225280
Arithmetic: 8113778688-7441920000=671858688
Arithmetic: 8113778688-8120250368=-6471680
Arithmetic: 8113778688-8120197120=-6418432
Arithmetic: 8113778688-8129691648=-15912960
Arithmetic: 8113778688-8124850176=-11071488
Arithmetic: 8113778688-8134885376=-21106688
Arithmetic: 8113778688-8134713344=-20934656
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS117 now (start snapshot) | 8114003968 | — |
| ASSETS117 end snapshot | 8113778688 | -225280 |
| ASSETS116 start baseline | 8120250368 | -6246400 |
| ASSETS116 end baseline | 8120197120 | -6193152 |
| ASSETS115 start baseline | 8129691648 | -15687680 |
| ASSETS115 end baseline | 8124850176 | -10846208 |
| ASSETS114 start baseline | 8134885376 | -20881408 |
| ASSETS114 end baseline | 8134713344 | -20709376 |
| ASSETS113 start baseline | 8144498688 | -30494720 |
| ASSETS113 end baseline | 8144228352 | -30224384 |
| ASSETS112 start baseline | 8146513920 | -32509952 |
| ASSETS112 end baseline | 8146345984 | -32342016 |
| ASSETS111 start baseline | 8157057024 | -43053056 |
| ASSETS111 end baseline | 8156082176 | -42078208 |
| ASSETS110 start baseline | 8159399936 | -45395968 |
| ASSETS110 end baseline | 8158867456 | -44863488 |
| ASSETS109 start baseline | 8168980480 | -54976512 |
| ASSETS109 end baseline | 8172650496 | -58646528 |
| ASSETS108 start baseline | 8174690304 | -60686336 |
| ASSETS108 end baseline | 8174174208 | -60170240 |
| ASSETS107 start baseline | 8180285440 | -66281472 |
| ASSETS107 end baseline | 8178036736 | -64032768 |
| ASSETS106 start baseline | 8189480960 | -75476992 |
| ASSETS106 end baseline | 8188452864 | -74448896 |
| ASSETS105 start baseline | 8192868352 | -78864384 |
| ASSETS105 end baseline | 8195878912 | -81874944 |
| ASSETS104 start baseline | 8200982528 | -86978560 |
| ASSETS104 end baseline | 8192176128 | -78172160 |
| ASSETS103 start baseline | 8207802368 | -93798400 |
| ASSETS103 end baseline | 8206319616 | -92315648 |
| ASSETS102 start baseline | 8214323200 | -100319232 |
| ASSETS102 end baseline | 8214110208 | -100106240 |
| ASSETS101 start baseline | 8226762752 | -112758784 |
| ASSETS101 end baseline | 8224411648 | -110407680 |
| ASSETS100 start baseline | 8238333952 | -124329984 |
| ASSETS100 end baseline | 8232910848 | -118906880 |
| ASSETS99 start baseline | 8245518336 | -131514368 |
| ASSETS99 end baseline | 8241876992 | -127873024 |
| ASSETS98 start baseline | 8247971840 | -133967872 |
| ASSETS98 end baseline | 8245596160 | -131592192 |
| ASSETS97 start baseline | 8225357824 | -111353856 |
| ASSETS97 end baseline | 8256729088 | -142725120 |
| ASSETS96 start baseline | 8269012992 | -155009024 |
| ASSETS96 end baseline | 8262897664 | -148893696 |
| ASSETS95 start baseline | 8267870208 | -153866240 |
| ASSETS95 end baseline | 8267149312 | -153145344 |
| ASSETS94 start baseline | 8272089088 | -158085120 |
| ASSETS94 end baseline | 8271847424 | -157843456 |
| ASSETS93 start baseline | 8273739776 | -159735808 |
| ASSETS93 end baseline | 8273690624 | -159686656 |
| ASSETS92 start baseline | 8288169984 | -174166016 |
| ASSETS92 end baseline | 8288092160 | -174088192 |
| ASSETS91 start baseline | 8293601280 | -179597312 |
| ASSETS91 end baseline | 8260710400 | -146706432 |
| ASSETSTMPIMAGE100 probe baseline | 8227926016 | -113922048 |
| ASSETSTMPIMAGE102 probe baseline | 8211337216 | -97333248 |
| ASSETSTMPIMAGE107 probe baseline | 8185745408 | -71741440 |
| Build gate | 7441920000 | +672083968 margin now |

Gate verdict: live free 8114003968 B ≥ 7441920000 B build gate — PASS,
margin +672083968 B. Vs ASSETS116 start 8120250368: -6246400 B
(margin +678330368 at its start); vs ASSETS116 end
8120197120: -6193152 B (margin +678277120 at its end);
vs ASSETS115 start 8129691648: -15687680 B (margin +687771648 at its start);
vs ASSETS115 end 8124850176: -10846208 B (margin +682930176 at its end).
All baselines: 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8114003968 -> 8113778688 -225280 B, still PASS
margin +671858688 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~678MB declining series carried (ASSETS116 end +678277120);
this lane ~672083968 B ~672MB start / ~671MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets117-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS116 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS116 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS116 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE119/STATUS101 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS116).

Live names at start snapshot (exact, `logs/phase-assets117-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS116/TMPIMAGE118. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets117-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS116 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE118,
now (2026-12-12T05:56+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS116, not re-measured this lane).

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
at ASSETS114 start 14.602/16.106/14.606h remaining;
at ASSETS115 start 14.574/16.078/14.578h remaining;
at ASSETS116 start 14.528/16.032/14.532h remaining;
at this lane start 14.496/16.0/14.499h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE119 sibling (this lane — absent start+end):
TMPIMAGE119/118/STATUS101/ASSETS116 sibling lines follow in section 3 lists below.

`TMPIMAGE119-AUDIT.md` ABSENT at start+end snapshots.

`TMPIMAGE118-AUDIT.md` PRESENT at start+end snapshots (19018 B).

`TMPIMAGE117-AUDIT.md` PRESENT at start+end snapshots (19446 B).

`TMPIMAGE116-AUDIT.md` PRESENT at start+end snapshots (20512 B).

`TMPIMAGE115-AUDIT.md` PRESENT at start+end snapshots (20364 B).

`TMPIMAGE114-AUDIT.md` PRESENT at start+end snapshots (19865 B).

`TMPIMAGE113-AUDIT.md` PRESENT at start+end snapshots (19977 B).

`TMPIMAGE112-AUDIT.md` PRESENT at start+end snapshots (19555 B).

`TMPIMAGE111-AUDIT.md` PRESENT at start+end snapshots (19058 B).

`STATUS101-AUDIT.md` PRESENT at start+end snapshots (45560 B).

`STATUS100-AUDIT.md` PRESENT at start+end snapshots (43872 B).

`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B).

`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B).

`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).

`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).

`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).

`STATUS94-AUDIT.md` PRESENT at start+end snapshots (43510 B).

`ASSETS116-AUDIT.md` PRESENT at start+end snapshots (28846 B).

`ASSETS115-AUDIT.md` PRESENT at start+end snapshots (27334 B).

`ASSETS114-AUDIT.md` PRESENT at start+end snapshots (26824 B).

`ASSETS113-AUDIT.md` PRESENT at start+end snapshots (25932 B).

`ASSETS112-AUDIT.md` PRESENT at start+end snapshots (24997 B).

`ASSETS111-AUDIT.md` PRESENT at start+end snapshots (22948 B).

`ASSETS110-AUDIT.md` PRESENT at start+end snapshots (21894 B).

`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B).

`ASSETS108-AUDIT.md` PRESENT at start+end snapshots (20277 B).

`PUSH196-AUDIT.md` ABSENT at start+end snapshots.

`PUSH195-AUDIT.md` ABSENT at start+end snapshots.

`PUSH194-AUDIT.md` ABSENT at start+end snapshots.

`PUSH193-AUDIT.md` ABSENT at start+end snapshots.

`PUSH192-AUDIT.md` PRESENT at end snapshot (4425 B), ABSENT at start snapshot.

`PUSH191-AUDIT.md` PRESENT at start+end snapshots (4346 B).

`PUSH190-AUDIT.md` PRESENT at start+end snapshots (4349 B).

`PUSH189-AUDIT.md` PRESENT at start+end snapshots (4190 B).

`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B).

`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B).

`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).

`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B).

`HEALTH130-AUDIT.md` ABSENT at start+end snapshots.

`HEALTH129-AUDIT.md` PRESENT at start+end snapshots (20633 B start, 20794 B end).

`HEALTH128-AUDIT.md` PRESENT at start+end snapshots (17912 B).

`HEALTH127-AUDIT.md` PRESENT at start+end snapshots (16779 B).

`HEALTH126-AUDIT.md` PRESENT at start+end snapshots (16628 B).

`HEALTH125-AUDIT.md` PRESENT at start+end snapshots (19081 B).

`HEALTH124-AUDIT.md` PRESENT at start+end snapshots (17588 B).

`HEALTH123-AUDIT.md` PRESENT at start+end snapshots (16375 B).

`HEALTH122-AUDIT.md` PRESENT at start+end snapshots (16358 B).

`HEALTH121-AUDIT.md` PRESENT at start+end snapshots (16072 B).

`HEALTH120-AUDIT.md` PRESENT at start+end snapshots (15443 B).

`HEALTH119-AUDIT.md` PRESENT at start+end snapshots (15904 B).

`HEALTH118-AUDIT.md` PRESENT at start+end snapshots (16210 B).

`HEALTH117-AUDIT.md` PRESENT at start+end snapshots (15971 B).

`RELEASE98-AUDIT.md` PRESENT at start+end snapshots (28264 B).

`RELEASE97-AUDIT.md` PRESENT at start+end snapshots (28660 B).

`RELEASE96-AUDIT.md` PRESENT at start+end snapshots (28462 B).

`RELEASE95-AUDIT.md` PRESENT at start+end snapshots (27935 B).

`RELEASE94-AUDIT.md` PRESENT at start+end snapshots (27691 B).

`RELEASE93-AUDIT.md` PRESENT at start+end snapshots (27626 B).

`RELEASE92-AUDIT.md` PRESENT at start+end snapshots (27897 B).

`RELEASE91-AUDIT.md` PRESENT at start+end snapshots (27941 B).

`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B).

`RELEASE89-AUDIT.md` PRESENT at start+end snapshots (28834 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 97793941 per ASSETS116 spawn
  (PUSH191 briefed) — live HEAD at start+end snapshots ADVANCED:
  4eb0bd0302050585f76168a26bdf5b7940336770 is HEAD, parent
  977939417929662d845c80a97eacc12ce922d913 token 97793941, grandparent
  010b8177d0ba24b3c1a23accaa5e1540a7774f51 token 010b8177.
  Briefed token 97793941 is now parent, not HEAD;
  `PUSH191-AUDIT.md` PRESENT 4346 B at start+end snapshots and HEAD
  4eb0bd03 is the PUSH191 record bundle (subject
  `work: push191 record, status98, release92, health118, assets105, tmpimage93`);
  parent 97793941 subject is
  `work: push190 record, status97, release91, health117, assets104, tmpimage92`;
  grandparent 010b8177 subject is `work: push189 record, status96, release90, health116, assets103, tmpimage91`.
- Recorded start snapshot (`logs/phase-assets117-snapshot.log`):
  HEAD_SHORT 4eb0bd0, token 4eb0bd03, token 4eb0bd0, HEAD_FULL
  `4eb0bd0302050585f76168a26bdf5b7940336770`,
  parent
  `977939417929662d845c80a97eacc12ce922d913` (token 97793941, short 9779394),
  grandparent
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` (token 010b8177, short 010b817),
  subject
  `work: push191 record, status98, release92, health118, assets105, tmpimage93`.
  Parent subject
  `work: push190 record, status97, release91, health117, assets104, tmpimage92`.
- Recorded end snapshot (`logs/phase-assets117-snapshot-end.log`):
  HEAD_SHORT 4eb0bd0, token 4eb0bd03, token 4eb0bd0, HEAD_FULL
  `4eb0bd0302050585f76168a26bdf5b7940336770`,
  parent
  `977939417929662d845c80a97eacc12ce922d913` (token 97793941),
  grandparent
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` (token 010b8177),
  subject
  `work: push191 record, status98, release92, health118, assets105, tmpimage93`.
  HEAD stable between start and end snapshots (4eb0bd03 -> 4eb0bd03):
  `PUSH196-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH195-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH194-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH193-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH192-AUDIT.md` PRESENT at end snapshot, ABSENT at start snapshot,
  `PUSH191-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH190-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots,
- HEAD actual: 4eb0bd03 at start snapshot and 4eb0bd03 at end snapshot —
  start full 4eb0bd0302050585f76168a26bdf5b7940336770 verified above;
  end full 4eb0bd0302050585f76168a26bdf5b7940336770 verified above;
  briefed token 97793941 is parent now (PUSH191 audit PRESENT 4346 B on disk, PUSH191 bundle commit is HEAD);
  tokens 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0,
  977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394,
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
  `PUSH196-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH195-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH194-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH193-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH192-AUDIT.md` PRESENT at end snapshot;
  `PUSH191-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH190-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE119-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE118-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS101-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS116-AUDIT.md` PRESENT at start+end snapshots;
- PUSH192 may land note: `PUSH192-AUDIT.md` PRESENT at end snapshot (4425 B), ABSENT at start snapshot;
  PUSH192 record commit not yet HEAD at end snapshot (PUSH192 may land note, HEAD still 4eb0bd03);
  PUSH191 audit PRESENT and PUSH191 bundle commit is HEAD (HEAD
  4eb0bd03 is PUSH191 record substrate), so a PUSH192 bundle may
  advance HEAD beyond 4eb0bd03 (PUSH192 may land; briefed 97793941 already superseded as parent).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (4eb0bd03, 97793941, 010b8177, 734e6ab1, bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).
  PUSH196 may land note carried for continuity.
  PUSH195 may land note carried for continuity.
  PUSH194 may land note carried for continuity.
  PUSH193 may land note carried for continuity.
  PUSH192 may land note carried for continuity.
  PUSH191 may land note carried for continuity (superseded, landed as HEAD 4eb0bd03).
  PUSH190 may land note carried for continuity (superseded, landed as HEAD 97793941).
  PUSH189 may land note carried for continuity (superseded, landed as HEAD 010b8177).
  PUSH188 may land note carried for continuity (superseded, landed as HEAD 734e6ab1).
  PUSH187 may land note carried for continuity (superseded, landed as HEAD bab4323c).
  PUSH186 may land note carried for continuity (superseded, landed as HEAD d89975f1).
  PUSH185 may land note carried for continuity (superseded, landed as HEAD 6ba012e9).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).

## Harness / seed / cleanup

`scripts/test-assets117.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8114003968`, ASSETS116 start
8120250368 delta -6246400 + arithmetic 8114003968-8120250368=-6246400,
ASSETS116 end 8120197120 delta -6193152 + arithmetic 8114003968-8120197120=-6193152,
gate 7441920000 + margin 672083968 + arithmetic
8114003968-7441920000=672083968 + PASS, end DF 8113778688 delta
-225280 + arithmetic 8113778688-8114003968=-225280 + end margin
671858688 + arithmetic 8113778688-7441920000=671858688,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 4eb0bd0302050585f76168a26bdf5b7940336770 full
HEAD token + 4eb0bd03 token + 4eb0bd0 token +
977939417929662d845c80a97eacc12ce922d913 full parent/97793941 token + 97793941 token + 9779394 token +
010b8177d0ba24b3c1a23accaa5e1540a7774f51 full grandparent token + 010b8177 token + 010b817 token +
734e6ab1271e2e0bb0a49171027612666fdbaa8d full token + 734e6ab1 token + 734e6ab token +
bab4323c622dc8e8413d3308c8aab2bbf9b2e344 full token + bab4323c token + bab4323 token +
d89975f1b3abdb7c7eabf63c33137f122be85991 full token + d89975f1 token + d89975f token +
6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 full token + 6ba012e9 token + 6ba012e token +
fd10e1ea54a120cda0bdddc00d653707e3d911b4 full token + fd10e1ea token + fd10e1e token +
81a61ef697866bde912abf4cabe3df993bfe2d26 full token + 81a61ef6 token + 81a61ef token +
c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2 full token + c10d4bc4 token + c10d4bc token,
PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land note + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE119-AUDIT.md` ABSENT token,
`TMPIMAGE118-AUDIT.md` PRESENT token,
`TMPIMAGE117-AUDIT.md` PRESENT token,
`TMPIMAGE116-AUDIT.md` PRESENT token,
`TMPIMAGE115-AUDIT.md` PRESENT token,
`STATUS101-AUDIT.md` PRESENT token,
`STATUS100-AUDIT.md` PRESENT token,
`STATUS99-AUDIT.md` PRESENT token,
`STATUS98-AUDIT.md` PRESENT token,
`STATUS97-AUDIT.md` PRESENT token,
`ASSETS116-AUDIT.md` PRESENT token,
`ASSETS115-AUDIT.md` PRESENT token,
`ASSETS114-AUDIT.md` PRESENT token,
`ASSETS113-AUDIT.md` PRESENT token,
`ASSETS112-AUDIT.md` PRESENT token,
`PUSH196-AUDIT.md` ABSENT token,
`PUSH195-AUDIT.md` ABSENT token,
`PUSH194-AUDIT.md` ABSENT token,
`PUSH193-AUDIT.md` ABSENT token,
`PUSH192-AUDIT.md` PRESENT token,
`PUSH191-AUDIT.md` PRESENT token,
`PUSH190-AUDIT.md` PRESENT token,
`PUSH189-AUDIT.md` PRESENT token,
`PUSH188-AUDIT.md` PRESENT token,
`PUSH187-AUDIT.md` PRESENT token,
`HEALTH130-AUDIT.md` ABSENT token,
`HEALTH129-AUDIT.md` PRESENT token,
`HEALTH128-AUDIT.md` PRESENT token,
`HEALTH127-AUDIT.md` PRESENT token,
`HEALTH126-AUDIT.md` PRESENT token,
`HEALTH125-AUDIT.md` PRESENT token,
`RELEASE98-AUDIT.md` PRESENT token,
`RELEASE97-AUDIT.md` PRESENT token,
`RELEASE96-AUDIT.md` PRESENT token,
`RELEASE95-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.743/16.247/14.747 + 14.602/16.106/14.606 + 14.574/16.078/14.578 + 14.528/16.032/14.532 + 14.496/16.0/14.499,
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

- Normal: PASS rc0 (`logs/phase-assets117-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets117/seed-audit.md`, df
  token flipped `DF_FREE 8114003968`->`DF_FREE 8114003969`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets117-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets117-harness-postclean.log`), seed FAIL
  (`logs/phase-assets117-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets117-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets117.py`,
`logs/phase-assets117-*.log`.
