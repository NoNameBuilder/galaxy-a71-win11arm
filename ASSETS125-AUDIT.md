# ASSETS125 audit — disk + out/ assets snapshot #125 (report only)

Lane ASSETS125. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets125/` (removed at end, verified absent).
Logs: `logs/phase-assets125-*.log`. Harness: `scripts/test-assets125.py`.

Sources read: `ASSETS124-AUDIT.md` (DF 8073437184->8073355264,
margin +631517184 start / +631435264 end,
HEAD 24df06a6 at end, PUSH197 record),
`TMPIMAGE128-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE127/TMPIMAGE102),
`STATUS107-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets125-snapshot.log`, rc0, scratch
`tmp/phase-assets125/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets125-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets125-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate entries
only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:11:36.427632+02:00 start,
2026-12-12T06:11:41.214469+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS124; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets125-snapshot.log`):
DF_FREE 8072224768

Arithmetic: 8072224768-8073437184=-1212416
Arithmetic: 8072224768-8073355264=-1130496
Arithmetic: 8072224768-8081547264=-9322496
Arithmetic: 8072224768-8080502784=-8278016
Arithmetic: 8072224768-8074383360=-2158592
Arithmetic: 8072224768-8082350080=-10125312
Arithmetic: 8072224768-8081694720=-9469952
Arithmetic: 8072224768-8083636224=-11411456
Arithmetic: 8072224768-8082812928=-10588160
Arithmetic: 8072224768-8082350080=-10125312
Arithmetic: 8072224768-8081694720=-9469952
Arithmetic: 8072224768-8090972160=-18747392
Arithmetic: 8072224768-8092643328=-20418560
Arithmetic: 8072224768-8099696640=-27471872
Arithmetic: 8072224768-8097738752=-25513984
Arithmetic: 8072224768-8096612352=-24387584
Arithmetic: 8072224768-8107913216=-35688448
Arithmetic: 8072224768-8107454464=-35229696
Arithmetic: 8072224768-8106909696=-34684928
Arithmetic: 8072224768-8110493696=-38268928
Arithmetic: 8072224768-8109654016=-37429248
Arithmetic: 8072224768-8114003968=-41779200
Arithmetic: 8072224768-8113778688=-41553920
Arithmetic: 8072224768-8120250368=-48025600
Arithmetic: 8072224768-8120197120=-47972352
Arithmetic: 8072224768-8129691648=-57466880
Arithmetic: 8072224768-8124850176=-52625408
Arithmetic: 8072224768-8134885376=-62660608
Arithmetic: 8072224768-8134713344=-62488576
Arithmetic: 8072224768-8144498688=-72273920
Arithmetic: 8072224768-8144228352=-72003584
Arithmetic: 8072224768-8146513920=-74289152
Arithmetic: 8072224768-8146345984=-74121216
Arithmetic: 8072224768-8157057024=-84832256
Arithmetic: 8072224768-8156082176=-83857408
Arithmetic: 8072224768-8159399936=-87175168
Arithmetic: 8072224768-8158867456=-86642688
Arithmetic: 8072224768-8168980480=-96755712
Arithmetic: 8072224768-8172650496=-100425728
Arithmetic: 8072224768-8174690304=-102465536
Arithmetic: 8072224768-8174174208=-101949440
Arithmetic: 8072224768-8180285440=-108060672
Arithmetic: 8072224768-8178036736=-105811968
Arithmetic: 8072224768-8189480960=-117256192
Arithmetic: 8072224768-8188452864=-116228096
Arithmetic: 8072224768-8192868352=-120643584
Arithmetic: 8072224768-8195878912=-123654144
Arithmetic: 8072224768-8200982528=-128757760
Arithmetic: 8072224768-8192176128=-119951360
Arithmetic: 8072224768-8207802368=-135577600
Arithmetic: 8072224768-8206319616=-134094848
Arithmetic: 8072224768-8214323200=-142098432
Arithmetic: 8072224768-8214110208=-141885440
Arithmetic: 8072224768-8226762752=-154537984
Arithmetic: 8072224768-8224411648=-152186880
Arithmetic: 8072224768-8238333952=-166109184
Arithmetic: 8072224768-8232910848=-160686080
Arithmetic: 8072224768-8245518336=-173293568
Arithmetic: 8072224768-8241876992=-169652224
Arithmetic: 8072224768-8247971840=-175747072
Arithmetic: 8072224768-8245596160=-173371392
Arithmetic: 8072224768-8225357824=-153133056
Arithmetic: 8072224768-8256729088=-184504320
Arithmetic: 8072224768-8269012992=-196788224
Arithmetic: 8072224768-8262897664=-190672896
Arithmetic: 8072224768-8267870208=-195645440
Arithmetic: 8072224768-8267149312=-194924544
Arithmetic: 8072224768-8272089088=-199864320
Arithmetic: 8072224768-8271847424=-199622656
Arithmetic: 8072224768-8273739776=-201515008
Arithmetic: 8072224768-8273690624=-201465856
Arithmetic: 8072224768-8288169984=-215945216
Arithmetic: 8072224768-8288092160=-215867392
Arithmetic: 8072224768-8293601280=-221376512
Arithmetic: 8072224768-8260710400=-188485632
Arithmetic: 8072224768-8227926016=-155701248
Arithmetic: 8072224768-8211337216=-139112448
Arithmetic: 8072224768-8185745408=-113520640
Arithmetic: 8072224768-7441920000=630304768
Arithmetic: 8071442432-8072224768=-782336
Arithmetic: 8071442432-7441920000=629522432
Arithmetic: 8071442432-8073437184=-1994752
Arithmetic: 8071442432-8073355264=-1912832
Arithmetic: 8071442432-8074383360=-2940928
Arithmetic: 8071442432-8082350080=-10907648
Arithmetic: 8071442432-8081694720=-10252288
Arithmetic: 356787644-356787644=0

| ASSETS125 now (start snapshot) | 8072224768 | — |
| ASSETS125 end snapshot | 8071442432 | -782336 |
| ASSETS125 vs 124 start baseline | 8073437184 | -1212416 |
| ASSETS125 vs 124 end baseline | 8073355264 | -1130496 |
| ASSETS125 vs 123 start baseline | 8081547264 | -9322496 |
| ASSETS125 vs 123 end baseline | 8080502784 | -8278016 |
| ASSETS125 vs TMPIMAGE127 probe baseline | 8074383360 | -2158592 |
| ASSETS125 vs TMPIMAGE126 probe baseline | 8082350080 | -10125312 |
| ASSETS125 vs TMPIMAGE125 probe baseline | 8081694720 | -9469952 |
| ASSETS125 vs 122 start baseline | 8083636224 | -11411456 |
| ASSETS125 vs 122 end baseline | 8082812928 | -10588160 |
| ASSETS125 vs TMPIMAGE126 probe baseline | 8082350080 | -10125312 |
| ASSETS125 vs TMPIMAGE125 probe baseline | 8081694720 | -9469952 |
| ASSETS125 vs 121 start baseline | 8090972160 | -18747392 |
| ASSETS125 vs 121 end baseline | 8092643328 | -20418560 |
| ASSETS125 vs 120 start baseline | 8099696640 | -27471872 |
| ASSETS125 vs 120 end baseline | 8097738752 | -25513984 |
| ASSETS125 vs TMPIMAGE123 probe baseline | 8096612352 | -24387584 |
| ASSETS125 vs 119 start baseline | 8107913216 | -35688448 |
| ASSETS125 vs 119 end baseline | 8107454464 | -35229696 |
| ASSETS125 vs TMPIMAGE122 probe baseline | 8106909696 | -34684928 |
| ASSETS125 vs 118 start baseline | 8110493696 | -38268928 |
| ASSETS125 vs 118 end baseline | 8109654016 | -37429248 |
| ASSETS125 vs 117 start baseline | 8114003968 | -41779200 |
| ASSETS125 vs 117 end baseline | 8113778688 | -41553920 |
| ASSETS125 vs 116 start baseline | 8120250368 | -48025600 |
| ASSETS125 vs 116 end baseline | 8120197120 | -47972352 |
| ASSETS125 vs 115 start baseline | 8129691648 | -57466880 |
| ASSETS125 vs 115 end baseline | 8124850176 | -52625408 |
| ASSETS125 vs 114 start baseline | 8134885376 | -62660608 |
| ASSETS125 vs 114 end baseline | 8134713344 | -62488576 |
| ASSETS125 vs 113 start baseline | 8144498688 | -72273920 |
| ASSETS125 vs 113 end baseline | 8144228352 | -72003584 |
| ASSETS125 vs 112 start baseline | 8146513920 | -74289152 |
| ASSETS125 vs 112 end baseline | 8146345984 | -74121216 |
| ASSETS125 vs 111 start baseline | 8157057024 | -84832256 |
| ASSETS125 vs 111 end baseline | 8156082176 | -83857408 |
| ASSETS125 vs 110 start baseline | 8159399936 | -87175168 |
| ASSETS125 vs 110 end baseline | 8158867456 | -86642688 |
| ASSETS125 vs 109 start baseline | 8168980480 | -96755712 |
| ASSETS125 vs 109 end baseline | 8172650496 | -100425728 |
| ASSETS125 vs 108 start baseline | 8174690304 | -102465536 |
| ASSETS125 vs 108 end baseline | 8174174208 | -101949440 |
| ASSETS125 vs 107 start baseline | 8180285440 | -108060672 |
| ASSETS125 vs 107 end baseline | 8178036736 | -105811968 |
| ASSETS125 vs 106 start baseline | 8189480960 | -117256192 |
| ASSETS125 vs 106 end baseline | 8188452864 | -116228096 |
| ASSETS125 vs 105 start baseline | 8192868352 | -120643584 |
| ASSETS125 vs 105 end baseline | 8195878912 | -123654144 |
| ASSETS125 vs 104 start baseline | 8200982528 | -128757760 |
| ASSETS125 vs 104 end baseline | 8192176128 | -119951360 |
| ASSETS125 vs 103 start baseline | 8207802368 | -135577600 |
| ASSETS125 vs 103 end baseline | 8206319616 | -134094848 |
| ASSETS125 vs 102 start baseline | 8214323200 | -142098432 |
| ASSETS125 vs 102 end baseline | 8214110208 | -141885440 |
| ASSETS125 vs 101 start baseline | 8226762752 | -154537984 |
| ASSETS125 vs 101 end baseline | 8224411648 | -152186880 |
| ASSETS125 vs 100 start baseline | 8238333952 | -166109184 |
| ASSETS125 vs 100 end baseline | 8232910848 | -160686080 |
| ASSETS125 vs 99 start baseline | 8245518336 | -173293568 |
| ASSETS125 vs 99 end baseline | 8241876992 | -169652224 |
| ASSETS125 vs 98 start baseline | 8247971840 | -175747072 |
| ASSETS125 vs 98 end baseline | 8245596160 | -173371392 |
| ASSETS125 vs 97 start baseline | 8225357824 | -153133056 |
| ASSETS125 vs 97 end baseline | 8256729088 | -184504320 |
| ASSETS125 vs 96 start baseline | 8269012992 | -196788224 |
| ASSETS125 vs 96 end baseline | 8262897664 | -190672896 |
| ASSETS125 vs 95 start baseline | 8267870208 | -195645440 |
| ASSETS125 vs 95 end baseline | 8267149312 | -194924544 |
| ASSETS125 vs 94 start baseline | 8272089088 | -199864320 |
| ASSETS125 vs 94 end baseline | 8271847424 | -199622656 |
| ASSETS125 vs 93 start baseline | 8273739776 | -201515008 |
| ASSETS125 vs 93 end baseline | 8273690624 | -201465856 |
| ASSETS125 vs 92 start baseline | 8288169984 | -215945216 |
| ASSETS125 vs 92 end baseline | 8288092160 | -215867392 |
| ASSETS125 vs 91 start baseline | 8293601280 | -221376512 |
| ASSETS125 vs 91 end baseline | 8260710400 | -188485632 |
| ASSETS125 vs TMPIMAGE100 probe baseline | 8227926016 | -155701248 |
| ASSETS125 vs TMPIMAGE102 probe baseline | 8211337216 | -139112448 |
| ASSETS125 vs TMPIMAGE107 probe baseline | 8185745408 | -113520640 |
| Build gate | 7441920000 | +630304768 margin now |

Gate verdict: live free 8072224768 B ≥ 7441920000 B build gate — PASS,
margin +630304768 B. Vs ASSETS124 start 8073437184: -1212416 B
(margin +631517184 at its start); vs ASSETS124 end
8073355264: -1130496 B (margin +631435264 at its end).

All baselines: 124 start margin +631517184; 124 end margin +631435264; 123 start margin +639627264; 123 end margin +638582784; TMPIMAGE127 probe margin +632463360; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 122 start margin +641716224; 122 end margin +640892928; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; TMPIMAGE123 probe margin +654692352; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8072224768 -> 8071442432 -782336 B, still PASS
margin +629522432 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~631MB declining series carried (ASSETS124 end +631435264);
this lane ~630304768 B ~630MB start / ~629522432 B ~629MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets125-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS124 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS124 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS124 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE128/STATUS107 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS124).

Live names at start snapshot (exact, `logs/phase-assets125-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS124/TMPIMAGE127. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets125-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS124 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE127,
now still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS124, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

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
at ASSETS117 start 14.496/16.0/14.499h remaining;
at ASSETS118 start 14.467/15.971/14.471h remaining;
at ASSETS119 start 14.432/15.937/14.436h remaining;
at TMPIMAGE122 probe 14.424/15.928/14.428h remaining;
at ASSETS120 start 14.407/15.911/14.410h remaining;
at TMPIMAGE123 probe 14.405/15.909/14.409h remaining;
at ASSETS121 start 14.373/15.877/14.377h remaining;
at ASSETS121 end 14.361/15.866/14.365h remaining;
at ASSETS122 start 14.337/15.841/14.34h remaining;
at ASSETS122 end 14.335/15.839/14.339h remaining;
at ASSETS123 start 14.302/15.806/14.306h remaining;
at ASSETS123 end 14.298/15.803/14.302h remaining;
at TMPIMAGE127 probe 14.285/15.789/14.289h remaining;
at ASSETS124 start 14.273/15.777/14.277h remaining;
at ASSETS124 end 14.273/15.777/14.276h remaining;
at this lane start 14.25/15.754/14.254h remaining;
at this lane end 14.249/15.753/14.253h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE128 sibling (this lane — absent start+end):
TMPIMAGE128/STATUS107/ASSETS124 sibling lines follow in section 3 lists below.

`TMPIMAGE128-AUDIT.md` ABSENT at start+end snapshots.
`TMPIMAGE127-AUDIT.md` PRESENT at start+end snapshots (21114 B).
`TMPIMAGE126-AUDIT.md` PRESENT at start+end snapshots (20616 B).
`TMPIMAGE125-AUDIT.md` PRESENT at start+end snapshots (20455 B).
`TMPIMAGE124-AUDIT.md` PRESENT at start+end snapshots (19844 B).
`TMPIMAGE123-AUDIT.md` PRESENT at start+end snapshots (19650 B).
`TMPIMAGE122-AUDIT.md` PRESENT at start+end snapshots (19651 B).
`TMPIMAGE121-AUDIT.md` PRESENT at start+end snapshots (19884 B).
`TMPIMAGE120-AUDIT.md` PRESENT at start+end snapshots (19143 B).
`TMPIMAGE119-AUDIT.md` PRESENT at start+end snapshots (18398 B).
`TMPIMAGE118-AUDIT.md` PRESENT at start+end snapshots (19018 B).
`TMPIMAGE117-AUDIT.md` PRESENT at start+end snapshots (19446 B).
`TMPIMAGE116-AUDIT.md` PRESENT at start+end snapshots (20512 B).
`TMPIMAGE115-AUDIT.md` PRESENT at start+end snapshots (20364 B).
`TMPIMAGE114-AUDIT.md` PRESENT at start+end snapshots (19865 B).
`TMPIMAGE113-AUDIT.md` PRESENT at start+end snapshots (19977 B).
`TMPIMAGE112-AUDIT.md` PRESENT at start+end snapshots (19555 B).
`STATUS107-AUDIT.md` ABSENT at start+end snapshots.
`STATUS106-AUDIT.md` PRESENT at start+end snapshots (52540 B).
`STATUS105-AUDIT.md` PRESENT at start+end snapshots (49923 B).
`STATUS104-AUDIT.md` PRESENT at start+end snapshots (50308 B).
`STATUS103-AUDIT.md` PRESENT at start+end snapshots (47490 B).
`STATUS102-AUDIT.md` PRESENT at start+end snapshots (46064 B).
`STATUS101-AUDIT.md` PRESENT at start+end snapshots (45560 B).
`STATUS100-AUDIT.md` PRESENT at start+end snapshots (43872 B).
`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B).
`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B).
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).
`ASSETS124-AUDIT.md` PRESENT at start+end snapshots (39033 B).
`ASSETS123-AUDIT.md` PRESENT at start+end snapshots (37155 B).
`ASSETS122-AUDIT.md` PRESENT at start+end snapshots (35888 B).
`ASSETS121-AUDIT.md` PRESENT at start+end snapshots (35177 B).
`ASSETS120-AUDIT.md` PRESENT at start+end snapshots (34031 B).
`ASSETS119-AUDIT.md` PRESENT at start+end snapshots (33056 B).
`ASSETS118-AUDIT.md` PRESENT at start+end snapshots (30870 B).
`ASSETS117-AUDIT.md` PRESENT at start+end snapshots (29795 B).
`ASSETS116-AUDIT.md` PRESENT at start+end snapshots (28846 B).
`ASSETS115-AUDIT.md` PRESENT at start+end snapshots (27334 B).
`ASSETS114-AUDIT.md` PRESENT at start+end snapshots (26824 B).
`ASSETS113-AUDIT.md` PRESENT at start+end snapshots (25932 B).
`ASSETS112-AUDIT.md` PRESENT at start+end snapshots (24997 B).
`ASSETS111-AUDIT.md` PRESENT at start+end snapshots (22948 B).
`ASSETS110-AUDIT.md` PRESENT at start+end snapshots (21894 B).
`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B).
`PUSH203-AUDIT.md` ABSENT at start+end snapshots.
`PUSH202-AUDIT.md` ABSENT at start+end snapshots.
`PUSH201-AUDIT.md` ABSENT at start+end snapshots.
`PUSH200-AUDIT.md` ABSENT at start+end snapshots.
`PUSH199-AUDIT.md` ABSENT at start+end snapshots.
`PUSH198-AUDIT.md` ABSENT at start+end snapshots.
`PUSH197-AUDIT.md` PRESENT at start+end snapshots (4107 B).
`PUSH196-AUDIT.md` PRESENT at start+end snapshots (4224 B).
`PUSH195-AUDIT.md` PRESENT at start+end snapshots (4271 B).
`PUSH194-AUDIT.md` PRESENT at start+end snapshots (4331 B).
`PUSH193-AUDIT.md` PRESENT at start+end snapshots (4402 B).
`PUSH192-AUDIT.md` PRESENT at start+end snapshots (4425 B).
`PUSH191-AUDIT.md` PRESENT at start+end snapshots (4346 B).
`PUSH190-AUDIT.md` PRESENT at start+end snapshots (4349 B).
`PUSH189-AUDIT.md` PRESENT at start+end snapshots (4190 B).
`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`HEALTH137-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH136-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH135-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH134-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH133-AUDIT.md` PRESENT at start+end snapshots (24468 B).
`HEALTH132-AUDIT.md` PRESENT at start+end snapshots (23841 B).
`HEALTH131-AUDIT.md` PRESENT at start+end snapshots (22600 B).
`HEALTH130-AUDIT.md` PRESENT at start+end snapshots (21829 B).
`HEALTH129-AUDIT.md` PRESENT at start+end snapshots (21874 B).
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
`RELEASE105-AUDIT.md` PRESENT at start+end snapshots (27107 B).
`RELEASE104-AUDIT.md` PRESENT at start+end snapshots (26530 B).
`RELEASE103-AUDIT.md` PRESENT at start+end snapshots (28334 B).
`RELEASE102-AUDIT.md` PRESENT at start+end snapshots (28313 B).
`RELEASE101-AUDIT.md` PRESENT at start+end snapshots (28275 B).
`RELEASE100-AUDIT.md` PRESENT at start+end snapshots (28594 B).
`RELEASE99-AUDIT.md` PRESENT at start+end snapshots (28418 B).
`RELEASE98-AUDIT.md` PRESENT at start+end snapshots (28264 B).
`RELEASE97-AUDIT.md` PRESENT at start+end snapshots (28660 B).
`RELEASE96-AUDIT.md` PRESENT at start+end snapshots (28462 B).
`RELEASE95-AUDIT.md` PRESENT at start+end snapshots (27935 B).
`RELEASE94-AUDIT.md` PRESENT at start+end snapshots (27691 B).
`RELEASE93-AUDIT.md` PRESENT at start+end snapshots (27626 B).
`RELEASE92-AUDIT.md` PRESENT at start+end snapshots (27897 B).
`RELEASE91-AUDIT.md` PRESENT at start+end snapshots (27941 B).
`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 24df06a6 per ASSETS124 (PUSH198 may land) — live HEAD at start snapshot 24df06a6, unchanged at end snapshot 24df06a69a2937cf9f18dbc8788b46e7671af0f1:
  parent 329b31ec857478b29510eb0e336f76d547dc5f0b token 329b31ec, grandparent
  2833b38d51106d1894d5cb548f5fa50b9e0f9c24 token 2833b38d.
  Briefed token 24df06a6 is HEAD this lane (PUSH197 record landed as HEAD 24df06a6);
  `PUSH197-AUDIT.md` PRESENT 4107 B at start+end snapshots and HEAD 24df06a6 subject
  `work: push196 record, status103, release97, health123, assets110, tmpimage98`;
  parent 329b31ec subject is
  `work: push195 record, status102, release96, health122, assets109, tmpimage97`.

- Recorded start snapshot (`logs/phase-assets125-snapshot.log`):
  HEAD_SHORT 24df06a, token 24df06a6, token 24df06a, HEAD_FULL
  `24df06a69a2937cf9f18dbc8788b46e7671af0f1`,
  parent
  `329b31ec857478b29510eb0e336f76d547dc5f0b` (token 329b31ec, short 329b31e),
  grandparent
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` (token 2833b38d, short 2833b38),
  subject
  `work: push196 record, status103, release97, health123, assets110, tmpimage98`.
  Parent subject
  `work: push195 record, status102, release96, health122, assets109, tmpimage97`.

- Recorded end snapshot (`logs/phase-assets125-snapshot-end.log`):
  HEAD_SHORT 24df06a, token 24df06a6, token 24df06a, HEAD_FULL
  `24df06a69a2937cf9f18dbc8788b46e7671af0f1`,
  parent
  `329b31ec857478b29510eb0e336f76d547dc5f0b` (token 329b31ec),
  grandparent
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` (token 2833b38d),
  subject
  `work: push196 record, status103, release97, health123, assets110, tmpimage98`.
  HEAD UNCHANGED between start and end snapshots (24df06a6 at both; PUSH198 may land):

`TMPIMAGE128-AUDIT.md` ABSENT at start+end snapshots.
`TMPIMAGE127-AUDIT.md` PRESENT at start+end snapshots (21114 B).
`TMPIMAGE126-AUDIT.md` PRESENT at start+end snapshots (20616 B).
`TMPIMAGE125-AUDIT.md` PRESENT at start+end snapshots (20455 B).
`TMPIMAGE124-AUDIT.md` PRESENT at start+end snapshots (19844 B).
`TMPIMAGE123-AUDIT.md` PRESENT at start+end snapshots (19650 B).
`TMPIMAGE122-AUDIT.md` PRESENT at start+end snapshots (19651 B).
`TMPIMAGE121-AUDIT.md` PRESENT at start+end snapshots (19884 B).
`TMPIMAGE120-AUDIT.md` PRESENT at start+end snapshots (19143 B).
`TMPIMAGE119-AUDIT.md` PRESENT at start+end snapshots (18398 B).
`TMPIMAGE118-AUDIT.md` PRESENT at start+end snapshots (19018 B).
`TMPIMAGE117-AUDIT.md` PRESENT at start+end snapshots (19446 B).
`TMPIMAGE116-AUDIT.md` PRESENT at start+end snapshots (20512 B).
`TMPIMAGE115-AUDIT.md` PRESENT at start+end snapshots (20364 B).
`TMPIMAGE114-AUDIT.md` PRESENT at start+end snapshots (19865 B).
`TMPIMAGE113-AUDIT.md` PRESENT at start+end snapshots (19977 B).
`TMPIMAGE112-AUDIT.md` PRESENT at start+end snapshots (19555 B).
`STATUS107-AUDIT.md` ABSENT at start+end snapshots.
`STATUS106-AUDIT.md` PRESENT at start+end snapshots (52540 B).
`STATUS105-AUDIT.md` PRESENT at start+end snapshots (49923 B).
`STATUS104-AUDIT.md` PRESENT at start+end snapshots (50308 B).
`STATUS103-AUDIT.md` PRESENT at start+end snapshots (47490 B).
`STATUS102-AUDIT.md` PRESENT at start+end snapshots (46064 B).
`STATUS101-AUDIT.md` PRESENT at start+end snapshots (45560 B).
`STATUS100-AUDIT.md` PRESENT at start+end snapshots (43872 B).
`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B).
`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B).
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).
`ASSETS124-AUDIT.md` PRESENT at start+end snapshots (39033 B).
`ASSETS123-AUDIT.md` PRESENT at start+end snapshots (37155 B).
`ASSETS122-AUDIT.md` PRESENT at start+end snapshots (35888 B).
`ASSETS121-AUDIT.md` PRESENT at start+end snapshots (35177 B).
`ASSETS120-AUDIT.md` PRESENT at start+end snapshots (34031 B).
`ASSETS119-AUDIT.md` PRESENT at start+end snapshots (33056 B).
`ASSETS118-AUDIT.md` PRESENT at start+end snapshots (30870 B).
`ASSETS117-AUDIT.md` PRESENT at start+end snapshots (29795 B).
`ASSETS116-AUDIT.md` PRESENT at start+end snapshots (28846 B).
`ASSETS115-AUDIT.md` PRESENT at start+end snapshots (27334 B).
`ASSETS114-AUDIT.md` PRESENT at start+end snapshots (26824 B).
`ASSETS113-AUDIT.md` PRESENT at start+end snapshots (25932 B).
`ASSETS112-AUDIT.md` PRESENT at start+end snapshots (24997 B).
`ASSETS111-AUDIT.md` PRESENT at start+end snapshots (22948 B).
`ASSETS110-AUDIT.md` PRESENT at start+end snapshots (21894 B).
`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B).
`PUSH203-AUDIT.md` ABSENT at start+end snapshots.
`PUSH202-AUDIT.md` ABSENT at start+end snapshots.
`PUSH201-AUDIT.md` ABSENT at start+end snapshots.
`PUSH200-AUDIT.md` ABSENT at start+end snapshots.
`PUSH199-AUDIT.md` ABSENT at start+end snapshots.
`PUSH198-AUDIT.md` ABSENT at start+end snapshots.
`PUSH197-AUDIT.md` PRESENT at start+end snapshots (4107 B).
`PUSH196-AUDIT.md` PRESENT at start+end snapshots (4224 B).
`PUSH195-AUDIT.md` PRESENT at start+end snapshots (4271 B).
`PUSH194-AUDIT.md` PRESENT at start+end snapshots (4331 B).
`PUSH193-AUDIT.md` PRESENT at start+end snapshots (4402 B).
`PUSH192-AUDIT.md` PRESENT at start+end snapshots (4425 B).
`PUSH191-AUDIT.md` PRESENT at start+end snapshots (4346 B).
`PUSH190-AUDIT.md` PRESENT at start+end snapshots (4349 B).
`PUSH189-AUDIT.md` PRESENT at start+end snapshots (4190 B).
`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`HEALTH137-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH136-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH135-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH134-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH133-AUDIT.md` PRESENT at start+end snapshots (24468 B).
`HEALTH132-AUDIT.md` PRESENT at start+end snapshots (23841 B).
`HEALTH131-AUDIT.md` PRESENT at start+end snapshots (22600 B).
`HEALTH130-AUDIT.md` PRESENT at start+end snapshots (21829 B).
`HEALTH129-AUDIT.md` PRESENT at start+end snapshots (21874 B).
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
`RELEASE105-AUDIT.md` PRESENT at start+end snapshots (27107 B).
`RELEASE104-AUDIT.md` PRESENT at start+end snapshots (26530 B).
`RELEASE103-AUDIT.md` PRESENT at start+end snapshots (28334 B).
`RELEASE102-AUDIT.md` PRESENT at start+end snapshots (28313 B).
`RELEASE101-AUDIT.md` PRESENT at start+end snapshots (28275 B).
`RELEASE100-AUDIT.md` PRESENT at start+end snapshots (28594 B).
`RELEASE99-AUDIT.md` PRESENT at start+end snapshots (28418 B).
`RELEASE98-AUDIT.md` PRESENT at start+end snapshots (28264 B).
`RELEASE97-AUDIT.md` PRESENT at start+end snapshots (28660 B).
`RELEASE96-AUDIT.md` PRESENT at start+end snapshots (28462 B).
`RELEASE95-AUDIT.md` PRESENT at start+end snapshots (27935 B).
`RELEASE94-AUDIT.md` PRESENT at start+end snapshots (27691 B).
`RELEASE93-AUDIT.md` PRESENT at start+end snapshots (27626 B).
`RELEASE92-AUDIT.md` PRESENT at start+end snapshots (27897 B).
`RELEASE91-AUDIT.md` PRESENT at start+end snapshots (27941 B).
`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B).
- HEAD actual: 24df06a6 at start snapshot and 24df06a6 at end snapshot —
  start full 24df06a69a2937cf9f18dbc8788b46e7671af0f1 verified above;
  end full 24df06a69a2937cf9f18dbc8788b46e7671af0f1 verified above;
  briefed token 24df06a6 is HEAD (PUSH197 bundle already HEAD 24df06a6, PUSH198 may land);
  tokens 24df06a69a2937cf9f18dbc8788b46e7671af0f1,24df06a6,24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b,329b31ec,329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24,2833b38d,2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b,afac6fd4,afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411,67566c6d,67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770,4eb0bd03,4eb0bd0, 977939417929662d845c80a97eacc12ce922d913,97793941,9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51,010b8177,010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d,734e6ab1,734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344,bab4323c,bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991,d89975f1,d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35,6ba012e9,6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4,fd10e1ea,fd10e1e, f126b665e9719c4106ae0d35727b0cf772b92724,f126b665,f126b66, 81a61ef697866bde912abf4cabe3df993bfe2d26,81a61ef6,81a61ef, c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2,c10d4bc4,c10d4bc carried;

- PUSH198 may land note: `PUSH198-AUDIT.md` ABSENT at start+end snapshots;
  PUSH198 record commit not yet HEAD at end snapshot (PUSH198 may land note, HEAD now 24df06a6);
  PUSH198 audit ABSENT but PUSH197 bundle is HEAD (HEAD 24df06a6 is PUSH196 record substrate + PUSH197 audit present), so a PUSH198 bundle may
  advance HEAD beyond 24df06a6 (PUSH198 may land; briefed 24df06a6 at lane start, now HEAD).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (24df06a6, 329b31ec, 2833b38d + full forms).

  PUSH203 may land note carried for continuity.
  PUSH202 may land note carried for continuity.
  PUSH201 may land note carried for continuity.
  PUSH200 may land note carried for continuity.
  PUSH199 may land note carried for continuity.
  PUSH198 may land note carried for continuity.
  PUSH197 may land note carried for continuity (audit PRESENT 4107 B, bundle HEAD 24df06a6).
  PUSH196 may land note carried for continuity (superseded, landed as HEAD 24df06a6).
  PUSH195 may land note carried for continuity.
  PUSH194 may land note carried for continuity.
  PUSH193 may land note carried for continuity.
  PUSH192 may land note carried for continuity.
  PUSH191 may land note carried for continuity.
  PUSH190 may land note carried for continuity.
  PUSH189 may land note carried for continuity.
  PUSH188 may land note carried for continuity.
  PUSH187 may land note carried for continuity.
  PUSH186 may land note carried for continuity.
  PUSH185 may land note carried for continuity.
  PUSH184 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets125.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8072224768`, ASSETS124 start
8073437184 delta -1212416 + arithmetic 8072224768-8073437184=-1212416,
ASSETS124 end 8073355264 delta -1130496 + arithmetic 8072224768-8073355264=-1130496,
gate 7441920000 + margin 630304768 + arithmetic
8072224768-7441920000=630304768 + PASS, end DF 8071442432 delta
-782336 + arithmetic 8071442432-8072224768=-782336 + end margin
629522432 + arithmetic 8071442432-7441920000=629522432,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 24df06a69a2937cf9f18dbc8788b46e7671af0f1 full
HEAD token + 24df06a6 token + 24df06a6 token + 329b31ec token +
24df06a token +
329b31ec857478b29510eb0e336f76d547dc5f0b full parent/329b31ec token + 329b31ec token + 329b31e token,
PUSH203 may land + PUSH202 may land + PUSH201 may land + PUSH200 may land + PUSH199 may land + PUSH198 may land + PUSH197 may land + PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land note + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
sibling PRESENT/ABSENT tokens as listed in section 3,
1366644356 HOLD reclaim token +
crossings + hours as listed in section 3,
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

- Normal: PASS rc0 (`logs/phase-assets125-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets125/seed-audit.md`, df
  token flipped `DF_FREE 8072224768`->`DF_FREE 8072224769`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets125-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets125-harness-postclean.log`), seed FAIL
  (`logs/phase-assets125-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets125-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets125.py`,
`logs/phase-assets125-*.log`.
