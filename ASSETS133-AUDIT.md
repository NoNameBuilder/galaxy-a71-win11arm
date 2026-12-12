# ASSETS133 audit — disk + out/ assets snapshot #133 (report only)

Lane ASSETS133. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets133/` (removed at end, verified absent).
Logs: `logs/phase-assets133-*.log`. Harness: `scripts/test-assets133.py`.

Sources read: `ASSETS132-AUDIT.md` (DF 8027291648->8026382336, HEAD 4481fe66 PUSH203 token, live HEAD at its snapshots 4481fe66),
`TMPIMAGE136-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end snapshots this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, specifically fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00, conditional 1366644356 B carried unchanged via TMPIMAGE135/TMPIMAGE134/TMPIMAGE102),
`TMPIMAGE135-AUDIT.md` sibling snapshot-or-absent (PRESENT 19442 B at start+end snapshots this lane; probe DF_FREE_LIVE 8023052288),
`STATUS112-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end snapshots this lane).
`ASSETS132-AUDIT.md` read for carry (DF start 8027291648 end 8026382336, HEAD 4481fe66 at its snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets133-snapshot.log`, rc0, scratch `tmp/phase-assets133/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets133-du.log`, rc0, timeout not hit), (3) end listdir re-check (`logs/phase-assets133-snapshot-end.log`, rc0; diff vs start snapshot = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END only). No recursive walks by python, no hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:26:10.159117+02:00 start, 2026-12-12T06:26:13.502413+02:00 end (snapshot logs).

Sibling churn note: all siblings identical presence+size start vs end snapshots this lane (diff = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END only).

## 1. Disk free — now vs ASSETS132/ASSETS131; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets133-snapshot.log`):
DF_FREE 8020430848

Arithmetic: 8020430848-7441920000=578510848
Arithmetic: 8023175168-8020430848=2744320
Arithmetic: 8023175168-7441920000=581255168
Arithmetic: 8020430848-8027291648=-6860800
Arithmetic: 8020430848-8026382336=-5951488
Arithmetic: 8020430848-8023052288=-2621440
Arithmetic: 8020430848-8031948800=-11517952
Arithmetic: 8020430848-8031686656=-11255808
Arithmetic: 8020430848-8030666752=-10235904
Arithmetic: 8020430848-8042201088=-21770240
Arithmetic: 8020430848-8039444480=-19013632
Arithmetic: 8020430848-8034557952=-14127104
Arithmetic: 8020430848-8047902720=-27471872
Arithmetic: 8020430848-8046788608=-26357760
Arithmetic: 8020430848-8042741760=-22310912
Arithmetic: 8020430848-8054505472=-34074624
Arithmetic: 8020430848-8057540608=-37109760
Arithmetic: 8020430848-8065097728=-44666880
Arithmetic: 8020430848-8065060864=-44630016
Arithmetic: 8020430848-8066498560=-46067712
Arithmetic: 8020430848-8070307840=-49876992
Arithmetic: 8020430848-8072560640=-52129792
Arithmetic: 8020430848-8061521920=-41091072
Arithmetic: 8020430848-8072224768=-51793920
Arithmetic: 8020430848-8071442432=-51011584
Arithmetic: 8020430848-8073437184=-53006336
Arithmetic: 8020430848-8073355264=-52924416
Arithmetic: 8020430848-8076046336=-55615488
Arithmetic: 8020430848-8074383360=-53952512
Arithmetic: 8020430848-8081547264=-61116416
Arithmetic: 8020430848-8080502784=-60071936
Arithmetic: 8020430848-8082350080=-61919232
Arithmetic: 8020430848-8081694720=-61263872
Arithmetic: 8020430848-8083636224=-63205376
Arithmetic: 8020430848-8082812928=-62382080
Arithmetic: 8020430848-8090972160=-70541312
Arithmetic: 8020430848-8092643328=-72212480
Arithmetic: 8020430848-8099696640=-79265792
Arithmetic: 8020430848-8097738752=-77307904
Arithmetic: 8020430848-8096612352=-76181504
Arithmetic: 8020430848-8107913216=-87482368
Arithmetic: 8020430848-8107454464=-87023616
Arithmetic: 8020430848-8106909696=-86478848
Arithmetic: 8020430848-8110493696=-90062848
Arithmetic: 8020430848-8109654016=-89223168
Arithmetic: 8020430848-8114003968=-93573120
Arithmetic: 8020430848-8113778688=-93347840
Arithmetic: 8020430848-8120250368=-99819520
Arithmetic: 8020430848-8120197120=-99766272
Arithmetic: 8020430848-8129691648=-109260800
Arithmetic: 8020430848-8124850176=-104419328
Arithmetic: 8020430848-8134885376=-114454528
Arithmetic: 8020430848-8134713344=-114282496
Arithmetic: 8020430848-8144498688=-124067840
Arithmetic: 8020430848-8144228352=-123797504
Arithmetic: 8020430848-8146513920=-126083072
Arithmetic: 8020430848-8146345984=-125915136
Arithmetic: 8020430848-8157057024=-136626176
Arithmetic: 8020430848-8156082176=-135651328
Arithmetic: 8020430848-8159399936=-138969088
Arithmetic: 8020430848-8158867456=-138436608
Arithmetic: 8020430848-8168980480=-148549632
Arithmetic: 8020430848-8172650496=-152219648
Arithmetic: 8020430848-8174690304=-154259456
Arithmetic: 8020430848-8174174208=-153743360
Arithmetic: 8020430848-8180285440=-159854592
Arithmetic: 8020430848-8178036736=-157605888
Arithmetic: 8020430848-8189480960=-169050112
Arithmetic: 8020430848-8188452864=-168022016
Arithmetic: 8020430848-8192868352=-172437504
Arithmetic: 8020430848-8195878912=-175448064
Arithmetic: 8020430848-8200982528=-180551680
Arithmetic: 8020430848-8192176128=-171745280
Arithmetic: 8020430848-8207802368=-187371520
Arithmetic: 8020430848-8206319616=-185888768
Arithmetic: 8020430848-8214323200=-193892352
Arithmetic: 8020430848-8214110208=-193679360
Arithmetic: 8020430848-8226762752=-206331904
Arithmetic: 8020430848-8224411648=-203980800
Arithmetic: 8020430848-8238333952=-217903104
Arithmetic: 8020430848-8232910848=-212480000
Arithmetic: 8020430848-8245518336=-225087488
Arithmetic: 8020430848-8241876992=-221446144
Arithmetic: 8020430848-8247971840=-227540992
Arithmetic: 8020430848-8245596160=-225165312
Arithmetic: 8020430848-8225357824=-204926976
Arithmetic: 8020430848-8256729088=-236298240
Arithmetic: 8020430848-8269012992=-248582144
Arithmetic: 8020430848-8262897664=-242466816
Arithmetic: 8020430848-8267870208=-247439360
Arithmetic: 8020430848-8267149312=-246718464
Arithmetic: 8020430848-8272089088=-251658240
Arithmetic: 8020430848-8271847424=-251416576
Arithmetic: 8020430848-8273739776=-253308928
Arithmetic: 8020430848-8273690624=-253259776
Arithmetic: 8020430848-8288169984=-267739136
Arithmetic: 8020430848-8288092160=-267661312
Arithmetic: 8020430848-8293601280=-273170432
Arithmetic: 8020430848-8260710400=-240279552
Arithmetic: 8020430848-8227926016=-207495168
Arithmetic: 8020430848-8211337216=-190906368
Arithmetic: 8020430848-8185745408=-165314560
Arithmetic: 8023175168-8027291648=-4116480
Arithmetic: 8023175168-8026382336=-3207168
Arithmetic: 8023175168-8023052288=122880
Arithmetic: 8023175168-8031948800=-8773632
Arithmetic: 8023175168-8031686656=-8511488
Arithmetic: 356787644-356787644=0

| ASSETS133 now (start snapshot) | 8020430848 | — |
| ASSETS133 end snapshot | 8023175168 | 2744320 |
| ASSETS133 vs 132 start baseline | 8027291648 | -6860800 |
| ASSETS133 vs 132 end baseline | 8026382336 | -5951488 |
| ASSETS133 vs TMPIMAGE135 probe baseline | 8023052288 | -2621440 |
| ASSETS133 vs 131 start baseline | 8031948800 | -11517952 |
| ASSETS133 vs 131 end baseline | 8031686656 | -11255808 |
| ASSETS133 vs TMPIMAGE134 probe baseline | 8030666752 | -10235904 |
| ASSETS133 vs 130 start baseline | 8042201088 | -21770240 |
| ASSETS133 vs 130 end baseline | 8039444480 | -19013632 |
| ASSETS133 vs TMPIMAGE133 probe baseline | 8034557952 | -14127104 |
| ASSETS133 vs 129 start baseline | 8047902720 | -27471872 |
| ASSETS133 vs 129 end baseline | 8046788608 | -26357760 |
| ASSETS133 vs TMPIMAGE132 probe baseline | 8042741760 | -22310912 |
| ASSETS133 vs 128 start baseline | 8054505472 | -34074624 |
| ASSETS133 vs 128 end baseline | 8057540608 | -37109760 |
| ASSETS133 vs 127 start baseline | 8065097728 | -44666880 |
| ASSETS133 vs 127 end baseline | 8065060864 | -44630016 |
| ASSETS133 vs TMPIMAGE130 probe baseline | 8066498560 | -46067712 |
| ASSETS133 vs 126 start baseline | 8070307840 | -49876992 |
| ASSETS133 vs 126 end baseline | 8072560640 | -52129792 |
| ASSETS133 vs TMPIMAGE129 probe baseline | 8061521920 | -41091072 |
| ASSETS133 vs 125 start baseline | 8072224768 | -51793920 |
| ASSETS133 vs 125 end baseline | 8071442432 | -51011584 |
| ASSETS133 vs 124 start baseline | 8073437184 | -53006336 |
| ASSETS133 vs 124 end baseline | 8073355264 | -52924416 |
| ASSETS133 vs TMPIMAGE128 probe baseline | 8076046336 | -55615488 |
| ASSETS133 vs TMPIMAGE127 probe baseline | 8074383360 | -53952512 |
| ASSETS133 vs 123 start baseline | 8081547264 | -61116416 |
| ASSETS133 vs 123 end baseline | 8080502784 | -60071936 |
| ASSETS133 vs TMPIMAGE126 probe baseline | 8082350080 | -61919232 |
| ASSETS133 vs TMPIMAGE125 probe baseline | 8081694720 | -61263872 |
| ASSETS133 vs 122 start baseline | 8083636224 | -63205376 |
| ASSETS133 vs 122 end baseline | 8082812928 | -62382080 |
| ASSETS133 vs 121 start baseline | 8090972160 | -70541312 |
| ASSETS133 vs 121 end baseline | 8092643328 | -72212480 |
| ASSETS133 vs 120 start baseline | 8099696640 | -79265792 |
| ASSETS133 vs 120 end baseline | 8097738752 | -77307904 |
| ASSETS133 vs TMPIMAGE123 probe baseline | 8096612352 | -76181504 |
| ASSETS133 vs 119 start baseline | 8107913216 | -87482368 |
| ASSETS133 vs 119 end baseline | 8107454464 | -87023616 |
| ASSETS133 vs TMPIMAGE122 probe baseline | 8106909696 | -86478848 |
| ASSETS133 vs 118 start baseline | 8110493696 | -90062848 |
| ASSETS133 vs 118 end baseline | 8109654016 | -89223168 |
| ASSETS133 vs 117 start baseline | 8114003968 | -93573120 |
| ASSETS133 vs 117 end baseline | 8113778688 | -93347840 |
| ASSETS133 vs 116 start baseline | 8120250368 | -99819520 |
| ASSETS133 vs 116 end baseline | 8120197120 | -99766272 |
| ASSETS133 vs 115 start baseline | 8129691648 | -109260800 |
| ASSETS133 vs 115 end baseline | 8124850176 | -104419328 |
| ASSETS133 vs 114 start baseline | 8134885376 | -114454528 |
| ASSETS133 vs 114 end baseline | 8134713344 | -114282496 |
| ASSETS133 vs 113 start baseline | 8144498688 | -124067840 |
| ASSETS133 vs 113 end baseline | 8144228352 | -123797504 |
| ASSETS133 vs 112 start baseline | 8146513920 | -126083072 |
| ASSETS133 vs 112 end baseline | 8146345984 | -125915136 |
| ASSETS133 vs 111 start baseline | 8157057024 | -136626176 |
| ASSETS133 vs 111 end baseline | 8156082176 | -135651328 |
| ASSETS133 vs 110 start baseline | 8159399936 | -138969088 |
| ASSETS133 vs 110 end baseline | 8158867456 | -138436608 |
| ASSETS133 vs 109 start baseline | 8168980480 | -148549632 |
| ASSETS133 vs 109 end baseline | 8172650496 | -152219648 |
| ASSETS133 vs 108 start baseline | 8174690304 | -154259456 |
| ASSETS133 vs 108 end baseline | 8174174208 | -153743360 |
| ASSETS133 vs 107 start baseline | 8180285440 | -159854592 |
| ASSETS133 vs 107 end baseline | 8178036736 | -157605888 |
| ASSETS133 vs 106 start baseline | 8189480960 | -169050112 |
| ASSETS133 vs 106 end baseline | 8188452864 | -168022016 |
| ASSETS133 vs 105 start baseline | 8192868352 | -172437504 |
| ASSETS133 vs 105 end baseline | 8195878912 | -175448064 |
| ASSETS133 vs 104 start baseline | 8200982528 | -180551680 |
| ASSETS133 vs 104 end baseline | 8192176128 | -171745280 |
| ASSETS133 vs 103 start baseline | 8207802368 | -187371520 |
| ASSETS133 vs 103 end baseline | 8206319616 | -185888768 |
| ASSETS133 vs 102 start baseline | 8214323200 | -193892352 |
| ASSETS133 vs 102 end baseline | 8214110208 | -193679360 |
| ASSETS133 vs 101 start baseline | 8226762752 | -206331904 |
| ASSETS133 vs 101 end baseline | 8224411648 | -203980800 |
| ASSETS133 vs 100 start baseline | 8238333952 | -217903104 |
| ASSETS133 vs 100 end baseline | 8232910848 | -212480000 |
| ASSETS133 vs 99 start baseline | 8245518336 | -225087488 |
| ASSETS133 vs 99 end baseline | 8241876992 | -221446144 |
| ASSETS133 vs 98 start baseline | 8247971840 | -227540992 |
| ASSETS133 vs 98 end baseline | 8245596160 | -225165312 |
| ASSETS133 vs 97 start baseline | 8225357824 | -204926976 |
| ASSETS133 vs 97 end baseline | 8256729088 | -236298240 |
| ASSETS133 vs 96 start baseline | 8269012992 | -248582144 |
| ASSETS133 vs 96 end baseline | 8262897664 | -242466816 |
| ASSETS133 vs 95 start baseline | 8267870208 | -247439360 |
| ASSETS133 vs 95 end baseline | 8267149312 | -246718464 |
| ASSETS133 vs 94 start baseline | 8272089088 | -251658240 |
| ASSETS133 vs 94 end baseline | 8271847424 | -251416576 |
| ASSETS133 vs 93 start baseline | 8273739776 | -253308928 |
| ASSETS133 vs 93 end baseline | 8273690624 | -253259776 |
| ASSETS133 vs 92 start baseline | 8288169984 | -267739136 |
| ASSETS133 vs 92 end baseline | 8288092160 | -267661312 |
| ASSETS133 vs 91 start baseline | 8293601280 | -273170432 |
| ASSETS133 vs 91 end baseline | 8260710400 | -240279552 |
| ASSETS133 vs TMPIMAGE100 probe baseline | 8227926016 | -207495168 |
| ASSETS133 vs TMPIMAGE102 probe baseline | 8211337216 | -190906368 |
| ASSETS133 vs TMPIMAGE107 probe baseline | 8185745408 | -165314560 |
| Build gate | 7441920000 | 578510848 margin now |

Gate verdict: live free 8020430848 B ≥ 7441920000 B build gate — PASS, margin +578510848 B. Vs ASSETS132 start 8027291648: -6860800 B (margin +585371648 at its start); vs ASSETS132 end 8026382336: -5951488 B (margin +584462336 at its end); vs TMPIMAGE135 probe 8023052288: -2621440 B (margin +581132288); vs ASSETS131 start (snapshot log) 8031948800: -11517952 B (margin +590028800).

All baselines: 132 start margin +585371648; 132 end margin +584462336; TMPIMAGE135 probe margin +581132288; 131 start margin +590028800; 131 end margin +589766656; TMPIMAGE134 probe margin +588746752; 130 start margin +600281088; 130 end margin +597524480; TMPIMAGE133 probe margin +592637952; 129 start margin +605982720; 129 end margin +604868608; TMPIMAGE132 probe margin +600821760; 128 start margin +612585472; 128 end margin +615620608; 127 start margin +623177728; 127 end margin +623140864; TMPIMAGE130 probe margin +624578560; 126 start margin +628387840; 126 end margin +630640640; TMPIMAGE129 probe margin +619601920; 125 start margin +630304768; 125 end margin +629522432; 124 start margin +631517184; 124 end margin +631435264; TMPIMAGE128 probe margin +634126336; TMPIMAGE127 probe margin +632463360; 123 start margin +639627264; 123 end margin +638582784; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 122 start margin +641716224; 122 end margin +640892928; 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; TMPIMAGE123 probe margin +654692352; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408; this lane start margin +578510848; this lane end margin +581255168.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8020430848 -> 8023175168 2744320 B, still PASS margin +581255168 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes; ASSETS97 showed 8225357824->8256729088 rebound observed; ASSETS126 showed 8070307840->8072560640 rebound; ASSETS132 showed 8027291648->8026382336 — single snapshots not growth evidence, use series.
Margin ~584MB declining series carried (ASSETS132 start +585371648, ASSETS132 end +584462336, TMPIMAGE135 probe +581132288); this lane ~578510848 B start / ~581255168 B end, watch gate. Note start dip below 132 then end rebound +2744320 B within lane, volatility dominates single points.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets133-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS132 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS132 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS132 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE136/STATUS112/ASSETS132 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot (exact, `logs/phase-assets133-snapshot.log`): `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb — symlink only: `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE135. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets133-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS132 du 356787644 B: 0 B unchanged (mu du token 356787644). No du taken on the 8f10084c symlink (target is the same tree; dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical): all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE135, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged. Depth1 sums below are immediate regular files only — NOT the deep-tree du sizes (1366644356 B conditional total carried from TMPIMAGE102/ASSETS132, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity, ASSETS104-TMPIMAGE135 series): 14.007, 14.010, 14.011, 14.039, 14.040, 14.043, 14.044, 14.061, 14.065, 14.066, 14.069, 14.070, 14.087, 14.091, 14.098, 14.102, 14.106, 14.110, 14.116, 14.120, 14.14, 14.141, 14.144, 14.162, 14.166, 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.511, 15.512, 15.543, 15.544, 15.566, 15.569, 15.570, 15.591, 15.602, 15.610, 15.620, 15.64, 15.644, 15.645, 15.667, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495
at TMPIMAGE135 probe (see its audit);
at ASSETS132 start 14.040/15.544/14.044h remaining;
at ASSETS132 end 14.039/15.543/14.043h remaining;
at this lane start 14.007/15.512/14.011h remaining;
at this lane end 14.007/15.511/14.010h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE136 sibling (this lane — absent start+end):
`TMPIMAGE136-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS112-AUDIT.md` sibling ABSENT at start+end snapshots this lane.
`ASSETS132-AUDIT.md` sibling PRESENT at start+end snapshots this lane.

`TMPIMAGE136-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE135-AUDIT.md` PRESENT at start+end snapshots (19442 B)
`TMPIMAGE134-AUDIT.md` PRESENT at start+end snapshots (19373 B)
`TMPIMAGE133-AUDIT.md` PRESENT at start+end snapshots (19600 B)
`TMPIMAGE132-AUDIT.md` PRESENT at start+end snapshots (21852 B)
`TMPIMAGE131-AUDIT.md` PRESENT at start+end snapshots (21927 B)
`TMPIMAGE130-AUDIT.md` PRESENT at start+end snapshots (21382 B)
`TMPIMAGE129-AUDIT.md` PRESENT at start+end snapshots (21004 B)
`TMPIMAGE128-AUDIT.md` PRESENT at start+end snapshots (20853 B)
`TMPIMAGE127-AUDIT.md` PRESENT at start+end snapshots (21114 B)
`TMPIMAGE126-AUDIT.md` PRESENT at start+end snapshots (20616 B)
`TMPIMAGE125-AUDIT.md` PRESENT at start+end snapshots (20455 B)
`TMPIMAGE124-AUDIT.md` PRESENT at start+end snapshots (19844 B)
`TMPIMAGE123-AUDIT.md` PRESENT at start+end snapshots (19650 B)
`TMPIMAGE122-AUDIT.md` PRESENT at start+end snapshots (19651 B)
`TMPIMAGE121-AUDIT.md` PRESENT at start+end snapshots (19884 B)
`TMPIMAGE120-AUDIT.md` PRESENT at start+end snapshots (19143 B)
`TMPIMAGE119-AUDIT.md` PRESENT at start+end snapshots (18398 B)
`TMPIMAGE118-AUDIT.md` PRESENT at start+end snapshots (19018 B)
`TMPIMAGE117-AUDIT.md` PRESENT at start+end snapshots (19446 B)
`TMPIMAGE116-AUDIT.md` PRESENT at start+end snapshots (20512 B)
`TMPIMAGE115-AUDIT.md` PRESENT at start+end snapshots (20364 B)
`TMPIMAGE114-AUDIT.md` PRESENT at start+end snapshots (19865 B)
`TMPIMAGE113-AUDIT.md` PRESENT at start+end snapshots (19977 B)
`TMPIMAGE112-AUDIT.md` PRESENT at start+end snapshots (19555 B)
`STATUS112-AUDIT.md` ABSENT at start+end snapshots
`STATUS111-AUDIT.md` PRESENT at start+end snapshots (43666 B)
`STATUS110-AUDIT.md` PRESENT at start+end snapshots (45658 B)
`STATUS109-AUDIT.md` PRESENT at start+end snapshots (46411 B)
`STATUS108-AUDIT.md` PRESENT at start+end snapshots (43976 B)
`STATUS107-AUDIT.md` PRESENT at start+end snapshots (47117 B)
`STATUS106-AUDIT.md` PRESENT at start+end snapshots (52540 B)
`STATUS105-AUDIT.md` PRESENT at start+end snapshots (49923 B)
`STATUS104-AUDIT.md` PRESENT at start+end snapshots (50308 B)
`STATUS103-AUDIT.md` PRESENT at start+end snapshots (47490 B)
`STATUS102-AUDIT.md` PRESENT at start+end snapshots (46064 B)
`STATUS101-AUDIT.md` PRESENT at start+end snapshots (45560 B)
`STATUS100-AUDIT.md` PRESENT at start+end snapshots (43872 B)
`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B)
`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B)
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B)
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B)
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B)
`ASSETS132-AUDIT.md` PRESENT at start+end snapshots (41093 B)
`ASSETS131-AUDIT.md` PRESENT at start+end snapshots (40413 B)
`ASSETS130-AUDIT.md` PRESENT at start+end snapshots (39668 B)
`ASSETS129-AUDIT.md` PRESENT at start+end snapshots (38396 B)
`ASSETS128-AUDIT.md` PRESENT at start+end snapshots (38347 B)
`ASSETS127-AUDIT.md` PRESENT at start+end snapshots (36431 B)
`ASSETS126-AUDIT.md` PRESENT at start+end snapshots (36114 B)
`ASSETS125-AUDIT.md` PRESENT at start+end snapshots (39710 B)
`ASSETS124-AUDIT.md` PRESENT at start+end snapshots (39033 B)
`ASSETS123-AUDIT.md` PRESENT at start+end snapshots (37155 B)
`ASSETS122-AUDIT.md` PRESENT at start+end snapshots (35888 B)
`ASSETS121-AUDIT.md` PRESENT at start+end snapshots (35177 B)
`ASSETS120-AUDIT.md` PRESENT at start+end snapshots (34031 B)
`ASSETS119-AUDIT.md` PRESENT at start+end snapshots (33056 B)
`ASSETS118-AUDIT.md` PRESENT at start+end snapshots (30870 B)
`ASSETS117-AUDIT.md` PRESENT at start+end snapshots (29795 B)
`ASSETS116-AUDIT.md` PRESENT at start+end snapshots (28846 B)
`ASSETS115-AUDIT.md` PRESENT at start+end snapshots (27334 B)
`ASSETS114-AUDIT.md` PRESENT at start+end snapshots (26824 B)
`ASSETS113-AUDIT.md` PRESENT at start+end snapshots (25932 B)
`ASSETS112-AUDIT.md` PRESENT at start+end snapshots (24997 B)
`ASSETS111-AUDIT.md` PRESENT at start+end snapshots (22948 B)
`ASSETS110-AUDIT.md` PRESENT at start+end snapshots (21894 B)
`ASSETS109-AUDIT.md` PRESENT at start+end snapshots (20802 B)
`PUSH210-AUDIT.md` ABSENT at start+end snapshots
`PUSH209-AUDIT.md` ABSENT at start+end snapshots
`PUSH208-AUDIT.md` ABSENT at start+end snapshots
`PUSH207-AUDIT.md` ABSENT at start+end snapshots
`PUSH206-AUDIT.md` ABSENT at start+end snapshots
`PUSH205-AUDIT.md` ABSENT at start+end snapshots
`PUSH204-AUDIT.md` ABSENT at start+end snapshots
`PUSH203-AUDIT.md` PRESENT at start+end snapshots (4366 B)
`PUSH202-AUDIT.md` PRESENT at start+end snapshots (4409 B)
`PUSH201-AUDIT.md` PRESENT at start+end snapshots (4677 B)
`PUSH200-AUDIT.md` PRESENT at start+end snapshots (4605 B)
`PUSH199-AUDIT.md` PRESENT at start+end snapshots (4541 B)
`PUSH198-AUDIT.md` PRESENT at start+end snapshots (4367 B)
`PUSH197-AUDIT.md` PRESENT at start+end snapshots (4107 B)
`PUSH196-AUDIT.md` PRESENT at start+end snapshots (4224 B)
`PUSH195-AUDIT.md` PRESENT at start+end snapshots (4271 B)
`PUSH194-AUDIT.md` PRESENT at start+end snapshots (4331 B)
`PUSH193-AUDIT.md` PRESENT at start+end snapshots (4402 B)
`PUSH192-AUDIT.md` PRESENT at start+end snapshots (4425 B)
`PUSH191-AUDIT.md` PRESENT at start+end snapshots (4346 B)
`PUSH190-AUDIT.md` PRESENT at start+end snapshots (4349 B)
`PUSH189-AUDIT.md` PRESENT at start+end snapshots (4190 B)
`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B)
`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B)
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B)
`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B)
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B)
`HEALTH145-AUDIT.md` ABSENT at start+end snapshots
`HEALTH144-AUDIT.md` ABSENT at start+end snapshots
`HEALTH143-AUDIT.md` ABSENT at start+end snapshots
`HEALTH142-AUDIT.md` ABSENT at start+end snapshots
`HEALTH141-AUDIT.md` ABSENT at start+end snapshots
`HEALTH140-AUDIT.md` ABSENT at start+end snapshots
`HEALTH139-AUDIT.md` PRESENT at start+end snapshots (23660 B)
`HEALTH138-AUDIT.md` PRESENT at start+end snapshots (21948 B)
`HEALTH137-AUDIT.md` PRESENT at start+end snapshots (26569 B)
`HEALTH136-AUDIT.md` PRESENT at start+end snapshots (24142 B)
`HEALTH135-AUDIT.md` PRESENT at start+end snapshots (23193 B)
`HEALTH134-AUDIT.md` PRESENT at start+end snapshots (24112 B)
`HEALTH133-AUDIT.md` PRESENT at start+end snapshots (24468 B)
`HEALTH132-AUDIT.md` PRESENT at start+end snapshots (23841 B)
`HEALTH131-AUDIT.md` PRESENT at start+end snapshots (22600 B)
`HEALTH130-AUDIT.md` PRESENT at start+end snapshots (21829 B)
`HEALTH129-AUDIT.md` PRESENT at start+end snapshots (21874 B)
`HEALTH128-AUDIT.md` PRESENT at start+end snapshots (17912 B)
`HEALTH127-AUDIT.md` PRESENT at start+end snapshots (16779 B)
`HEALTH126-AUDIT.md` PRESENT at start+end snapshots (16628 B)
`HEALTH125-AUDIT.md` PRESENT at start+end snapshots (19081 B)
`HEALTH124-AUDIT.md` PRESENT at start+end snapshots (17588 B)
`HEALTH123-AUDIT.md` PRESENT at start+end snapshots (16375 B)
`HEALTH122-AUDIT.md` PRESENT at start+end snapshots (16358 B)
`HEALTH121-AUDIT.md` PRESENT at start+end snapshots (16072 B)
`HEALTH120-AUDIT.md` PRESENT at start+end snapshots (15443 B)
`HEALTH119-AUDIT.md` PRESENT at start+end snapshots (15904 B)
`HEALTH118-AUDIT.md` PRESENT at start+end snapshots (16210 B)
`RELEASE114-AUDIT.md` ABSENT at start+end snapshots
`RELEASE113-AUDIT.md` ABSENT at start+end snapshots
`RELEASE112-AUDIT.md` PRESENT at start+end snapshots (27741 B)
`RELEASE111-AUDIT.md` PRESENT at start+end snapshots (27646 B)
`RELEASE110-AUDIT.md` PRESENT at start+end snapshots (27730 B)
`RELEASE109-AUDIT.md` PRESENT at start+end snapshots (27745 B)
`RELEASE108-AUDIT.md` PRESENT at start+end snapshots (27718 B)
`RELEASE107-AUDIT.md` PRESENT at start+end snapshots (26744 B)
`RELEASE106-AUDIT.md` PRESENT at start+end snapshots (27701 B)
`RELEASE105-AUDIT.md` PRESENT at start+end snapshots (27107 B)
`RELEASE104-AUDIT.md` PRESENT at start+end snapshots (26530 B)
`RELEASE103-AUDIT.md` PRESENT at start+end snapshots (28334 B)
`RELEASE102-AUDIT.md` PRESENT at start+end snapshots (28313 B)
`RELEASE101-AUDIT.md` PRESENT at start+end snapshots (28275 B)
`RELEASE100-AUDIT.md` PRESENT at start+end snapshots (28594 B)
`RELEASE99-AUDIT.md` PRESENT at start+end snapshots (28418 B)
`RELEASE98-AUDIT.md` PRESENT at start+end snapshots (28264 B)
`RELEASE97-AUDIT.md` PRESENT at start+end snapshots (28660 B)
`RELEASE96-AUDIT.md` PRESENT at start+end snapshots (28462 B)
`RELEASE95-AUDIT.md` PRESENT at start+end snapshots (27935 B)
`RELEASE94-AUDIT.md` PRESENT at start+end snapshots (27691 B)
`RELEASE93-AUDIT.md` PRESENT at start+end snapshots (27626 B)
`RELEASE92-AUDIT.md` PRESENT at start+end snapshots (27897 B)
`RELEASE91-AUDIT.md` PRESENT at start+end snapshots (27941 B)
`RELEASE90-AUDIT.md` PRESENT at start+end snapshots (27835 B)

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 4481fe66 per ASSETS132 (`4481fe66e71a1f7cd4d0548ef80120da930c76ce`) (PUSH204 may land) — live HEAD at start snapshot ae81de85, unchanged at end snapshot ae81de85:
  parent 4481fe66e71a1f7cd4d0548ef80120da930c76ce token 4481fe66, grandparent 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e token 5fa9171a.
  Briefed token 4481fe66 matches parent this lane (HEAD advanced past briefed token: PUSH203 bundle landed as HEAD ae81de85, PUSH204 may land next);
  `PUSH203-AUDIT.md` PRESENT at start+end snapshots and HEAD ae81de85 subject `work: push203 record, status110, release104, health130, assets117, tmpimage105`;
  parent 4481fe66 subject is `work: push202 record, status109, release103, health129, assets116, tmpimage104`.
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets133-snapshot.log`): HEAD_SHORT ae81de8, token ae81de85, token ae81de8, HEAD_FULL `ae81de85c30e2a5265484745f43c100df4dfb82a`, parent `4481fe66e71a1f7cd4d0548ef80120da930c76ce` (token 4481fe66, short 4481fe6), grandparent `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` (token 5fa9171a, short 5fa9171), subject `work: push203 record, status110, release104, health130, assets117, tmpimage105`. Parent subject `work: push202 record, status109, release103, health129, assets116, tmpimage104`.
  Ancestor 17 (beyond snapshot 0-16 window, git log HEAD~17 read-only): `d89975f1b3abdb7c7eabf63c33137f122be85991` token d89975f1 short d89975f subject `work: push186 record, status93, release87, health113, assets100, tmpimage88`.
  Ancestor 19 (beyond snapshot 0-16 window, git log HEAD~19 read-only): `fd10e1ea54a120cda0bdddc00d653707e3d911b4` token fd10e1ea short fd10e1e subject `work: push184 record, status91, release85, health111, assets98, tmpimage86`.
- Recorded end snapshot (`logs/phase-assets133-snapshot-end.log`): HEAD_SHORT ae81de8, token ae81de85, token ae81de8, HEAD_FULL `ae81de85c30e2a5265484745f43c100df4dfb82a`, parent `4481fe66e71a1f7cd4d0548ef80120da930c76ce` (token 4481fe66), grandparent `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` (token 5fa9171a), subject `work: push203 record, status110, release104, health130, assets117, tmpimage105`. HEAD UNCHANGED between start and end snapshots (ae81de85 at both; PUSH204 may land):

- HEAD actual: ae81de85 at start snapshot and ae81de85 at end snapshot — start full ae81de85c30e2a5265484745f43c100df4dfb82a verified above; end full ae81de85c30e2a5265484745f43c100df4dfb82a verified above; briefed token 4481fe66 equals parent (PUSH203 bundle commit is HEAD ae81de85, PUSH204 bundle not yet HEAD); tokens ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e carried;

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH204 bundle lands after end snapshot it will show there.

- PUSH204 may land note: PUSH204 may land note carried for continuity (focus this lane); PUSH203 may land note carried for continuity; `PUSH203-AUDIT.md` PRESENT at start+end snapshots, `PUSH204-AUDIT.md` ABSENT at start+end snapshots. PUSH204 record commit not yet HEAD at end snapshot (HEAD now ae81de85); PUSH203 bundle is HEAD (HEAD ae81de85 is PUSH203 record substrate), so a PUSH204 bundle may advance HEAD beyond ae81de85. Live HEAD is printed snapshot-only by the harness, not hard-asserted (volatile under concurrent push lanes). Tokens carried above (ae81de85, 4481fe66, 5fa9171a and ancestor chain + full forms).

PUSH210 may land note carried for continuity.
PUSH209 may land note carried for continuity.
PUSH208 may land note carried for continuity.
PUSH207 may land note carried for continuity.
PUSH206 may land note carried for continuity.
PUSH205 may land note carried for continuity.
PUSH204 may land note carried for continuity. (focus this lane)
PUSH203 may land note carried for continuity.
PUSH202 may land note carried for continuity.
PUSH201 may land note carried for continuity.
PUSH200 may land note carried for continuity.
PUSH199 may land note carried for continuity.
PUSH198 may land note carried for continuity.
PUSH197 may land note carried for continuity.
PUSH196 may land note carried for continuity.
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
  PUSH204 may land note carried for continuity (focus this lane).
  PUSH203 may land note carried for continuity (focus this lane).
  PUSH202 may land note carried for continuity (superseded by PUSH204 note; bundle is parent).

## Harness / seed / cleanup

`scripts/test-assets133.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 8020430848`, ASSETS132 start 8027291648 delta -6860800 + arithmetic 8020430848-8027291648=-6860800, ASSETS132 end 8026382336 delta -5951488 + arithmetic 8020430848-8026382336=-5951488, TMPIMAGE135 probe 8023052288 delta -2621440 + arithmetic 8020430848-8023052288=-2621440, gate 7441920000 + margin 578510848 + arithmetic 8020430848-7441920000=578510848 + PASS, end DF 8023175168 delta 2744320 + arithmetic 8023175168-8020430848=2744320 + end margin 581255168 + arithmetic 8023175168-7441920000=581255168, mu du 356787644 delta-0 arithmetic 356787644-356787644=0, 1564672 size token, ae81de85c30e2a5265484745f43c100df4dfb82a full HEAD token + ae81de85 token + ae81de8 token + 4481fe66 token + 4481fe6 token + 4481fe66e71a1f7cd4d0548ef80120da930c76ce full parent/4481fe66 token + 5fa9171a token + 5fa9171 token, PUSH210 may land + ... + PUSH184 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0 tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets133-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets133/seed-audit.md`, df token flipped `DF_FREE 8020430848`->`DF_FREE 8020430849`, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets133-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets133-harness-postclean.log`), seed FAIL (`logs/phase-assets133-seed-postclean.log`), scratch absent verified (`logs/phase-assets133-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets133.py`, `logs/phase-assets133-*.log`.
