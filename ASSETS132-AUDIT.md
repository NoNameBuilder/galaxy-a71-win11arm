# ASSETS132 audit — disk + out/ assets snapshot #132 (report only)

Lane ASSETS132. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets132/` (removed at end, verified absent).
Logs: `logs/phase-assets132-*.log`. Harness: `scripts/test-assets132.py`.

Sources read: `ASSETS131-AUDIT.md` (DF 8031948800->8031686656, HEAD snapshot 5fa9171a PUSH202, live drift 4481fe6),
`TMPIMAGE134-AUDIT.md` sibling snapshot-or-absent (PRESENT 19373 B at start+end snapshots this lane; probe DF_FREE_LIVE 8030666752 at 2026-12-12T06:22:56+02:00; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, specifically fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00, conditional 1366644356 B carried unchanged via TMPIMAGE134/TMPIMAGE133/TMPIMAGE102),
`STATUS111-AUDIT.md` sibling snapshot-or-absent (PRESENT 43666 B at start+end snapshots this lane; was ABSENT at TMPIMAGE134 probe and at lane initial read, churn noted).
`ASSETS131-AUDIT.md` read for carry (DF start 8031948800 end 8031686656, HEAD 5fa9171a at its snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets132-snapshot.log`, rc0, scratch `tmp/phase-assets132/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets132-du.log`, rc0, timeout not hit), (3) end listdir re-check (`logs/phase-assets132-snapshot-end.log`, rc0; diff vs start snapshot = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END only). No recursive walks by python, no hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:24:12.918376+02:00 start, 2026-12-12T06:24:15.485312+02:00 end (snapshot logs).

Sibling churn note: all siblings identical presence+size start vs end snapshots this lane (diff = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END only).

## 1. Disk free — now vs ASSETS131/ASSETS130; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets132-snapshot.log`):
DF_FREE 8027291648

Arithmetic: 8027291648-7441920000=585371648
Arithmetic: 8026382336-8027291648=-909312
Arithmetic: 8026382336-7441920000=584462336
Arithmetic: 8027291648-8031948800=-4657152
Arithmetic: 8027291648-8031686656=-4395008
Arithmetic: 8027291648-8030666752=-3375104
Arithmetic: 8027291648-8042201088=-14909440
Arithmetic: 8027291648-8039444480=-12152832
Arithmetic: 8027291648-8034557952=-7266304
Arithmetic: 8027291648-8047902720=-20611072
Arithmetic: 8027291648-8046788608=-19496960
Arithmetic: 8027291648-8042741760=-15450112
Arithmetic: 8027291648-8054505472=-27213824
Arithmetic: 8027291648-8057540608=-30248960
Arithmetic: 8027291648-8065097728=-37806080
Arithmetic: 8027291648-8065060864=-37769216
Arithmetic: 8027291648-8066498560=-39206912
Arithmetic: 8027291648-8070307840=-43016192
Arithmetic: 8027291648-8072560640=-45268992
Arithmetic: 8027291648-8061521920=-34230272
Arithmetic: 8027291648-8072224768=-44933120
Arithmetic: 8027291648-8071442432=-44150784
Arithmetic: 8027291648-8073437184=-46145536
Arithmetic: 8027291648-8073355264=-46063616
Arithmetic: 8027291648-8076046336=-48754688
Arithmetic: 8027291648-8074383360=-47091712
Arithmetic: 8027291648-8081547264=-54255616
Arithmetic: 8027291648-8080502784=-53211136
Arithmetic: 8027291648-8082350080=-55058432
Arithmetic: 8027291648-8081694720=-54403072
Arithmetic: 8027291648-8083636224=-56344576
Arithmetic: 8027291648-8082812928=-55521280
Arithmetic: 8027291648-8090972160=-63680512
Arithmetic: 8027291648-8092643328=-65351680
Arithmetic: 8027291648-8099696640=-72404992
Arithmetic: 8027291648-8097738752=-70447104
Arithmetic: 8027291648-8096612352=-69320704
Arithmetic: 8027291648-8107913216=-80621568
Arithmetic: 8027291648-8107454464=-80162816
Arithmetic: 8027291648-8106909696=-79618048
Arithmetic: 8027291648-8110493696=-83202048
Arithmetic: 8027291648-8109654016=-82362368
Arithmetic: 8027291648-8114003968=-86712320
Arithmetic: 8027291648-8113778688=-86487040
Arithmetic: 8027291648-8120250368=-92958720
Arithmetic: 8027291648-8120197120=-92905472
Arithmetic: 8027291648-8129691648=-102400000
Arithmetic: 8027291648-8124850176=-97558528
Arithmetic: 8027291648-8134885376=-107593728
Arithmetic: 8027291648-8134713344=-107421696
Arithmetic: 8027291648-8144498688=-117207040
Arithmetic: 8027291648-8144228352=-116936704
Arithmetic: 8027291648-8146513920=-119222272
Arithmetic: 8027291648-8146345984=-119054336
Arithmetic: 8027291648-8157057024=-129765376
Arithmetic: 8027291648-8156082176=-128790528
Arithmetic: 8027291648-8159399936=-132108288
Arithmetic: 8027291648-8158867456=-131575808
Arithmetic: 8027291648-8168980480=-141688832
Arithmetic: 8027291648-8172650496=-145358848
Arithmetic: 8027291648-8174690304=-147398656
Arithmetic: 8027291648-8174174208=-146882560
Arithmetic: 8027291648-8180285440=-152993792
Arithmetic: 8027291648-8178036736=-150745088
Arithmetic: 8027291648-8189480960=-162189312
Arithmetic: 8027291648-8188452864=-161161216
Arithmetic: 8027291648-8192868352=-165576704
Arithmetic: 8027291648-8195878912=-168587264
Arithmetic: 8027291648-8200982528=-173690880
Arithmetic: 8027291648-8192176128=-164884480
Arithmetic: 8027291648-8207802368=-180510720
Arithmetic: 8027291648-8206319616=-179027968
Arithmetic: 8027291648-8214323200=-187031552
Arithmetic: 8027291648-8214110208=-186818560
Arithmetic: 8027291648-8226762752=-199471104
Arithmetic: 8027291648-8224411648=-197120000
Arithmetic: 8027291648-8238333952=-211042304
Arithmetic: 8027291648-8232910848=-205619200
Arithmetic: 8027291648-8245518336=-218226688
Arithmetic: 8027291648-8241876992=-214585344
Arithmetic: 8027291648-8247971840=-220680192
Arithmetic: 8027291648-8245596160=-218304512
Arithmetic: 8027291648-8225357824=-198066176
Arithmetic: 8027291648-8256729088=-229437440
Arithmetic: 8027291648-8269012992=-241721344
Arithmetic: 8027291648-8262897664=-235606016
Arithmetic: 8027291648-8267870208=-240578560
Arithmetic: 8027291648-8267149312=-239857664
Arithmetic: 8027291648-8272089088=-244797440
Arithmetic: 8027291648-8271847424=-244555776
Arithmetic: 8027291648-8273739776=-246448128
Arithmetic: 8027291648-8273690624=-246398976
Arithmetic: 8027291648-8288169984=-260878336
Arithmetic: 8027291648-8288092160=-260800512
Arithmetic: 8027291648-8293601280=-266309632
Arithmetic: 8027291648-8260710400=-233418752
Arithmetic: 8027291648-8227926016=-200634368
Arithmetic: 8027291648-8211337216=-184045568
Arithmetic: 8027291648-8185745408=-158453760
Arithmetic: 8026382336-8031948800=-5566464
Arithmetic: 8026382336-8031686656=-5304320
Arithmetic: 8026382336-8030666752=-4284416
Arithmetic: 8026382336-8042201088=-15818752
Arithmetic: 8026382336-8039444480=-13062144
Arithmetic: 356787644-356787644=0

| ASSETS132 now (start snapshot) | 8027291648 | — |
| ASSETS132 end snapshot | 8026382336 | -909312 |
| ASSETS132 vs 131 start baseline | 8031948800 | -4657152 |
| ASSETS132 vs 131 end baseline | 8031686656 | -4395008 |
| ASSETS132 vs TMPIMAGE134 probe baseline | 8030666752 | -3375104 |
| ASSETS132 vs 130 start baseline | 8042201088 | -14909440 |
| ASSETS132 vs 130 end baseline | 8039444480 | -12152832 |
| ASSETS132 vs TMPIMAGE133 probe baseline | 8034557952 | -7266304 |
| ASSETS132 vs 129 start baseline | 8047902720 | -20611072 |
| ASSETS132 vs 129 end baseline | 8046788608 | -19496960 |
| ASSETS132 vs TMPIMAGE132 probe baseline | 8042741760 | -15450112 |
| ASSETS132 vs 128 start baseline | 8054505472 | -27213824 |
| ASSETS132 vs 128 end baseline | 8057540608 | -30248960 |
| ASSETS132 vs 127 start baseline | 8065097728 | -37806080 |
| ASSETS132 vs 127 end baseline | 8065060864 | -37769216 |
| ASSETS132 vs TMPIMAGE130 probe baseline | 8066498560 | -39206912 |
| ASSETS132 vs 126 start baseline | 8070307840 | -43016192 |
| ASSETS132 vs 126 end baseline | 8072560640 | -45268992 |
| ASSETS132 vs TMPIMAGE129 probe baseline | 8061521920 | -34230272 |
| ASSETS132 vs 125 start baseline | 8072224768 | -44933120 |
| ASSETS132 vs 125 end baseline | 8071442432 | -44150784 |
| ASSETS132 vs 124 start baseline | 8073437184 | -46145536 |
| ASSETS132 vs 124 end baseline | 8073355264 | -46063616 |
| ASSETS132 vs TMPIMAGE128 probe baseline | 8076046336 | -48754688 |
| ASSETS132 vs TMPIMAGE127 probe baseline | 8074383360 | -47091712 |
| ASSETS132 vs 123 start baseline | 8081547264 | -54255616 |
| ASSETS132 vs 123 end baseline | 8080502784 | -53211136 |
| ASSETS132 vs TMPIMAGE126 probe baseline | 8082350080 | -55058432 |
| ASSETS132 vs TMPIMAGE125 probe baseline | 8081694720 | -54403072 |
| ASSETS132 vs 122 start baseline | 8083636224 | -56344576 |
| ASSETS132 vs 122 end baseline | 8082812928 | -55521280 |
| ASSETS132 vs 121 start baseline | 8090972160 | -63680512 |
| ASSETS132 vs 121 end baseline | 8092643328 | -65351680 |
| ASSETS132 vs 120 start baseline | 8099696640 | -72404992 |
| ASSETS132 vs 120 end baseline | 8097738752 | -70447104 |
| ASSETS132 vs TMPIMAGE123 probe baseline | 8096612352 | -69320704 |
| ASSETS132 vs 119 start baseline | 8107913216 | -80621568 |
| ASSETS132 vs 119 end baseline | 8107454464 | -80162816 |
| ASSETS132 vs TMPIMAGE122 probe baseline | 8106909696 | -79618048 |
| ASSETS132 vs 118 start baseline | 8110493696 | -83202048 |
| ASSETS132 vs 118 end baseline | 8109654016 | -82362368 |
| ASSETS132 vs 117 start baseline | 8114003968 | -86712320 |
| ASSETS132 vs 117 end baseline | 8113778688 | -86487040 |
| ASSETS132 vs 116 start baseline | 8120250368 | -92958720 |
| ASSETS132 vs 116 end baseline | 8120197120 | -92905472 |
| ASSETS132 vs 115 start baseline | 8129691648 | -102400000 |
| ASSETS132 vs 115 end baseline | 8124850176 | -97558528 |
| ASSETS132 vs 114 start baseline | 8134885376 | -107593728 |
| ASSETS132 vs 114 end baseline | 8134713344 | -107421696 |
| ASSETS132 vs 113 start baseline | 8144498688 | -117207040 |
| ASSETS132 vs 113 end baseline | 8144228352 | -116936704 |
| ASSETS132 vs 112 start baseline | 8146513920 | -119222272 |
| ASSETS132 vs 112 end baseline | 8146345984 | -119054336 |
| ASSETS132 vs 111 start baseline | 8157057024 | -129765376 |
| ASSETS132 vs 111 end baseline | 8156082176 | -128790528 |
| ASSETS132 vs 110 start baseline | 8159399936 | -132108288 |
| ASSETS132 vs 110 end baseline | 8158867456 | -131575808 |
| ASSETS132 vs 109 start baseline | 8168980480 | -141688832 |
| ASSETS132 vs 109 end baseline | 8172650496 | -145358848 |
| ASSETS132 vs 108 start baseline | 8174690304 | -147398656 |
| ASSETS132 vs 108 end baseline | 8174174208 | -146882560 |
| ASSETS132 vs 107 start baseline | 8180285440 | -152993792 |
| ASSETS132 vs 107 end baseline | 8178036736 | -150745088 |
| ASSETS132 vs 106 start baseline | 8189480960 | -162189312 |
| ASSETS132 vs 106 end baseline | 8188452864 | -161161216 |
| ASSETS132 vs 105 start baseline | 8192868352 | -165576704 |
| ASSETS132 vs 105 end baseline | 8195878912 | -168587264 |
| ASSETS132 vs 104 start baseline | 8200982528 | -173690880 |
| ASSETS132 vs 104 end baseline | 8192176128 | -164884480 |
| ASSETS132 vs 103 start baseline | 8207802368 | -180510720 |
| ASSETS132 vs 103 end baseline | 8206319616 | -179027968 |
| ASSETS132 vs 102 start baseline | 8214323200 | -187031552 |
| ASSETS132 vs 102 end baseline | 8214110208 | -186818560 |
| ASSETS132 vs 101 start baseline | 8226762752 | -199471104 |
| ASSETS132 vs 101 end baseline | 8224411648 | -197120000 |
| ASSETS132 vs 100 start baseline | 8238333952 | -211042304 |
| ASSETS132 vs 100 end baseline | 8232910848 | -205619200 |
| ASSETS132 vs 99 start baseline | 8245518336 | -218226688 |
| ASSETS132 vs 99 end baseline | 8241876992 | -214585344 |
| ASSETS132 vs 98 start baseline | 8247971840 | -220680192 |
| ASSETS132 vs 98 end baseline | 8245596160 | -218304512 |
| ASSETS132 vs 97 start baseline | 8225357824 | -198066176 |
| ASSETS132 vs 97 end baseline | 8256729088 | -229437440 |
| ASSETS132 vs 96 start baseline | 8269012992 | -241721344 |
| ASSETS132 vs 96 end baseline | 8262897664 | -235606016 |
| ASSETS132 vs 95 start baseline | 8267870208 | -240578560 |
| ASSETS132 vs 95 end baseline | 8267149312 | -239857664 |
| ASSETS132 vs 94 start baseline | 8272089088 | -244797440 |
| ASSETS132 vs 94 end baseline | 8271847424 | -244555776 |
| ASSETS132 vs 93 start baseline | 8273739776 | -246448128 |
| ASSETS132 vs 93 end baseline | 8273690624 | -246398976 |
| ASSETS132 vs 92 start baseline | 8288169984 | -260878336 |
| ASSETS132 vs 92 end baseline | 8288092160 | -260800512 |
| ASSETS132 vs 91 start baseline | 8293601280 | -266309632 |
| ASSETS132 vs 91 end baseline | 8260710400 | -233418752 |
| ASSETS132 vs TMPIMAGE100 probe baseline | 8227926016 | -200634368 |
| ASSETS132 vs TMPIMAGE102 probe baseline | 8211337216 | -184045568 |
| ASSETS132 vs TMPIMAGE107 probe baseline | 8185745408 | -158453760 |
| Build gate | 7441920000 | 585371648 margin now |

Gate verdict: live free 8027291648 B ≥ 7441920000 B build gate — PASS, margin +585371648 B. Vs ASSETS131 start 8031948800: -4657152 B (margin +590028800 at its start); vs ASSETS131 end 8031686656: -4395008 B (margin +589766656 at its end); vs TMPIMAGE134 probe 8030666752: -3375104 B (margin +588746752); vs ASSETS130 start (snapshot log) 8042201088: -14909440 B (margin +600281088).

All baselines: 131 start margin +590028800; 131 end margin +589766656; TMPIMAGE134 probe margin +588746752; 130 start margin +600281088; 130 end margin +597524480; TMPIMAGE133 probe margin +592637952; 129 start margin +605982720; 129 end margin +604868608; TMPIMAGE132 probe margin +600821760; 128 start margin +612585472; 128 end margin +615620608; 127 start margin +623177728; 127 end margin +623140864; TMPIMAGE130 probe margin +624578560; 126 start margin +628387840; 126 end margin +630640640; TMPIMAGE129 probe margin +619601920; 125 start margin +630304768; 125 end margin +629522432; 124 start margin +631517184; 124 end margin +631435264; TMPIMAGE128 probe margin +634126336; TMPIMAGE127 probe margin +632463360; 123 start margin +639627264; 123 end margin +638582784; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 122 start margin +641716224; 122 end margin +640892928; 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; TMPIMAGE123 probe margin +654692352; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408; this lane start margin +585371648; this lane end margin +584462336.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8027291648 -> 8026382336 -909312 B, still PASS margin +584462336 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes; ASSETS97 showed 8225357824->8256729088 rebound observed; ASSETS126 showed 8070307840->8072560640 rebound; ASSETS131 showed 8031948800->8031686656 — single snapshots not growth evidence, use series.
Margin ~589MB declining series carried (ASSETS131 start +590028800, ASSETS131 end +589766656, TMPIMAGE134 probe +588746752); this lane ~585371648 B start / ~584462336 B end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets132-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS131 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS131 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS131 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE134/STATUS111/ASSETS131 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot (exact, `logs/phase-assets132-snapshot.log`): `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb — symlink only: `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE134. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets132-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS131 du 356787644 B: 0 B unchanged (mu du token 356787644). No du taken on the 8f10084c symlink (target is the same tree; dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical): all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE134, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged. Depth1 sums below are immediate regular files only — NOT the deep-tree du sizes (1366644356 B conditional total carried from TMPIMAGE102/ASSETS131, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity, ASSETS104-TMPIMAGE134 series): 14.039, 14.040, 14.043, 14.044, 14.061, 14.065, 14.066, 14.069, 14.070, 14.087, 14.091, 14.098, 14.102, 14.106, 14.110, 14.116, 14.120, 14.14, 14.141, 14.144, 14.162, 14.166, 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.543, 15.544, 15.566, 15.569, 15.570, 15.591, 15.602, 15.610, 15.620, 15.64, 15.644, 15.645, 15.667, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495
at TMPIMAGE134 probe 14.061/15.566/14.065h remaining (TMPIMAGE134 probe 14.061/15.566/14.065);
at TMPIMAGE133 probe 14.087/15.591/14.091h remaining;
at ASSETS131 start 14.066/15.570/14.070h remaining;
at ASSETS131 end 14.065/15.569/14.069h remaining;
at this lane start 14.040/15.544/14.044h remaining;
at this lane end 14.039/15.543/14.043h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE134 sibling (this lane — present start+end):
`TMPIMAGE134-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS111-AUDIT.md` sibling PRESENT at start+end snapshots this lane.
`ASSETS131-AUDIT.md` sibling PRESENT at start+end snapshots this lane.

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
`PUSH209-AUDIT.md` ABSENT at start+end snapshots
`PUSH208-AUDIT.md` ABSENT at start+end snapshots
`PUSH207-AUDIT.md` ABSENT at start+end snapshots
`PUSH206-AUDIT.md` ABSENT at start+end snapshots
`PUSH205-AUDIT.md` ABSENT at start+end snapshots
`PUSH204-AUDIT.md` ABSENT at start+end snapshots
`PUSH203-AUDIT.md` ABSENT at start+end snapshots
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
`HEALTH144-AUDIT.md` ABSENT at start+end snapshots
`HEALTH143-AUDIT.md` ABSENT at start+end snapshots
`HEALTH142-AUDIT.md` ABSENT at start+end snapshots
`HEALTH141-AUDIT.md` ABSENT at start+end snapshots
`HEALTH140-AUDIT.md` ABSENT at start+end snapshots
`HEALTH139-AUDIT.md` ABSENT at start+end snapshots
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
`RELEASE113-AUDIT.md` ABSENT at start+end snapshots
`RELEASE112-AUDIT.md` ABSENT at start+end snapshots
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

- Lane-start briefed token: HEAD 5fa9171a per ASSETS131 (`5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`) (PUSH203/204 may land) — live HEAD at start snapshot 4481fe66, unchanged at end snapshot 4481fe66:
  parent 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e token 5fa9171a, grandparent 6231dd3d31c28a9bc84118d822d6ab51a1738b3c token 6231dd3d.
  Briefed token 5fa9171a matches parent this lane (HEAD advanced past briefed token: PUSH202 bundle landed as HEAD 4481fe66, PUSH203/204 may land next);
  `PUSH202-AUDIT.md` PRESENT at start+end snapshots and HEAD 4481fe66 subject `work: push202 record, status109, release103, health129, assets116, tmpimage104`;
  parent 5fa9171a subject is `work: push201 record, status108, release102, health128, assets115, tmpimage103`.
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets132-snapshot.log`): HEAD_SHORT 4481fe6, token 4481fe66, token 4481fe6, HEAD_FULL `4481fe66e71a1f7cd4d0548ef80120da930c76ce`, parent `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` (token 5fa9171a, short 5fa9171), grandparent `6231dd3d31c28a9bc84118d822d6ab51a1738b3c` (token 6231dd3d, short 6231dd3), subject `work: push202 record, status109, release103, health129, assets116, tmpimage104`. Parent subject `work: push201 record, status108, release102, health128, assets115, tmpimage103`.
  Ancestor 17 (beyond snapshot 0-16 window, git log HEAD~17 read-only): `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` token 6ba012e9 short 6ba012e subject `work: push185 record, status92, release86, health112, assets99, tmpimage87`.
  Ancestor 19: `f126b665e9719c4106ae0d35727b0cf772b92724` token f126b665 short f126b66 subject `work: push183 record, status90, release84, health110, assets97, tmpimage85`.

- Recorded end snapshot (`logs/phase-assets132-snapshot-end.log`): HEAD_SHORT 4481fe6, token 4481fe66, token 4481fe6, HEAD_FULL `4481fe66e71a1f7cd4d0548ef80120da930c76ce`, parent `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` (token 5fa9171a), grandparent `6231dd3d31c28a9bc84118d822d6ab51a1738b3c` (token 6231dd3d), subject `work: push202 record, status109, release103, health129, assets116, tmpimage104`. HEAD UNCHANGED between start and end snapshots (4481fe66 at both; PUSH203/204 may land):

- HEAD actual: 4481fe66 at start snapshot and 4481fe66 at end snapshot — start full 4481fe66e71a1f7cd4d0548ef80120da930c76ce verified above; end full 4481fe66e71a1f7cd4d0548ef80120da930c76ce verified above; briefed token 5fa9171a equals parent (PUSH202 bundle commit is HEAD 4481fe66, PUSH203/204 bundle not yet HEAD); tokens 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e, f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66 carried;

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH203/204 bundle lands after end snapshot it will show there.

- PUSH203/204 may land note: PUSH203 may land note carried for continuity; PUSH204 may land note carried for continuity (focus this lane); `PUSH203-AUDIT.md` ABSENT at start+end snapshots, `PUSH204-AUDIT.md` ABSENT at start+end snapshots. PUSH203/204 record commit not yet HEAD at end snapshot (HEAD now 4481fe66); PUSH202 bundle is HEAD (HEAD 4481fe66 is PUSH202 record substrate), so a PUSH203/204 bundle may advance HEAD beyond 4481fe66. Live HEAD is printed snapshot-only by the harness, not hard-asserted (volatile under concurrent push lanes). Tokens carried above (4481fe66, 5fa9171a, 6231dd3d and ancestor chain + full forms).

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
  PUSH202 may land note carried for continuity (superseded by PUSH203/204 note; bundle is HEAD).

## Harness / seed / cleanup

`scripts/test-assets132.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 8027291648`, ASSETS131 start 8031948800 delta -4657152 + arithmetic 8027291648-8031948800=-4657152, ASSETS131 end 8031686656 delta -4395008 + arithmetic 8027291648-8031686656=-4395008, TMPIMAGE134 probe 8030666752 delta -3375104 + arithmetic 8027291648-8030666752=-3375104, ASSETS130 start 8042201088 delta -14909440 + arithmetic 8027291648-8042201088=-14909440, gate 7441920000 + margin 585371648 + arithmetic 8027291648-7441920000=585371648 + PASS, end DF 8026382336 delta -909312 + arithmetic 8026382336-8027291648=-909312 + end margin 584462336 + arithmetic 8026382336-7441920000=584462336, mu du 356787644 delta-0 arithmetic 356787644-356787644=0, 1564672 size token, 4481fe66e71a1f7cd4d0548ef80120da930c76ce full HEAD token + 4481fe66 token + 4481fe6 token + 5fa9171a token + 5fa9171 token + 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e full parent/5fa9171a token + 6231dd3d token + 6231dd3 token, PUSH209 may land + PUSH208 may land + PUSH207 may land + PUSH206 may land + PUSH205 may land + PUSH204 may land + PUSH203 may land + PUSH202 may land + PUSH201 may land + PUSH200 may land + PUSH199 may land + PUSH198 may land + PUSH197 may land + PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land + PUSH187 may land + PUSH186 may land + PUSH185 may land + PUSH184 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0 tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets132-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets132/seed-audit.md`, df token flipped `DF_FREE 8027291648`->`DF_FREE 8027291649`, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets132-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets132-harness-postclean.log`), seed FAIL (`logs/phase-assets132-seed-postclean.log`), scratch absent verified (`logs/phase-assets132-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets132.py`, `logs/phase-assets132-*.log`.
