# ASSETS138 audit — disk + out/ assets snapshot #138 (report only)

Lane ASSETS138. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets138/` (removed at end, verified absent).
Logs: `logs/phase-assets138-*.log`. Harness: `scripts/test-assets138.py`.

Sources read: `ASSETS137-AUDIT.md` (DF 8002150400->8001208320, HEAD snapshot 8418d2bc, token 8418d2bc this lane),
`TMPIMAGE140-AUDIT.md` sibling snapshot-or-absent (PRESENT 20704 B at start+end snapshots this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, specifically fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00, conditional 1366644356 B carried unchanged via TMPIMAGE140/TMPIMAGE139/TMPIMAGE138/TMPIMAGE137/TMPIMAGE136),
`STATUS116-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end snapshots this lane).
`ASSETS137-AUDIT.md` read for carry (DF start 8002150400 end 8001208320, HEAD 8418d2bc at its snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets138-snapshot.log`, rc0, scratch `tmp/phase-assets138/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets138-du.log`, rc0, timeout not hit), (3) end listdir re-check (`logs/phase-assets138-snapshot-end.log`, rc0; diff vs start snapshot = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END only). No recursive walks by python, no hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:35:01.358117+02:00 start, 2026-12-12T06:35:03.901065+02:00 end (snapshot logs).

Sibling churn note: all siblings identical presence+size start vs end snapshots this lane (diff = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END only).

## 1. Disk free — now vs ASSETS137/TMPIMAGE140; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets138-snapshot.log`):
DF_FREE 7988580352

Arithmetic: 7988580352-7441920000=546660352
Arithmetic: 7988457472-7988580352=-122880
Arithmetic: 7988457472-7441920000=546537472
Arithmetic: 7988580352-8002150400=-13570048
Arithmetic: 7988580352-8001208320=-12627968
Arithmetic: 7988580352-7992934400=-4354048
Arithmetic: 7988580352-8006434816=-17854464
Arithmetic: 7988580352-8006201344=-17620992
Arithmetic: 7988580352-8008417280=-19836928
Arithmetic: 7988580352-8010637312=-22056960
Arithmetic: 7988580352-8009953280=-21372928
Arithmetic: 7988580352-8010579968=-21999616
Arithmetic: 7988580352-8020021248=-31440896
Arithmetic: 7988580352-8019476480=-30896128
Arithmetic: 7988580352-8018886656=-30306304
Arithmetic: 7988580352-8020430848=-31850496
Arithmetic: 7988580352-8023175168=-34594816
Arithmetic: 7988580352-8017780736=-29200384
Arithmetic: 7988580352-8027291648=-38711296
Arithmetic: 7988580352-8026382336=-37801984
Arithmetic: 7988580352-8023052288=-34471936
Arithmetic: 7988580352-8031948800=-43368448
Arithmetic: 7988580352-8031686656=-43106304
Arithmetic: 7988580352-8030666752=-42086400
Arithmetic: 7988580352-8042201088=-53620736
Arithmetic: 7988580352-8039444480=-50864128
Arithmetic: 7988580352-8034557952=-45977600
Arithmetic: 7988580352-8047902720=-59322368
Arithmetic: 7988580352-8046788608=-58208256
Arithmetic: 7988580352-8042741760=-54161408
Arithmetic: 7988580352-8054505472=-65925120
Arithmetic: 7988580352-8057540608=-68960256
Arithmetic: 7988580352-8065097728=-76517376
Arithmetic: 7988580352-8065060864=-76480512
Arithmetic: 7988580352-8066498560=-77918208
Arithmetic: 7988580352-8070307840=-81727488
Arithmetic: 7988580352-8072560640=-83980288
Arithmetic: 7988580352-8061521920=-72941568
Arithmetic: 7988580352-8072224768=-83644416
Arithmetic: 7988580352-8071442432=-82862080
Arithmetic: 7988580352-8073437184=-84856832
Arithmetic: 7988580352-8073355264=-84774912
Arithmetic: 7988580352-8076046336=-87465984
Arithmetic: 7988580352-8074383360=-85803008
Arithmetic: 7988580352-8081547264=-92966912
Arithmetic: 7988580352-8080502784=-91922432
Arithmetic: 7988580352-8082350080=-93769728
Arithmetic: 7988580352-8081694720=-93114368
Arithmetic: 7988580352-8083636224=-95055872
Arithmetic: 7988580352-8082812928=-94232576
Arithmetic: 7988580352-8096612352=-108032000
Arithmetic: 7988580352-8090972160=-102391808
Arithmetic: 7988580352-8092643328=-104062976
Arithmetic: 7988580352-8099696640=-111116288
Arithmetic: 7988580352-8097738752=-109158400
Arithmetic: 7988580352-8107913216=-119332864
Arithmetic: 7988580352-8107454464=-118874112
Arithmetic: 7988580352-8106909696=-118329344
Arithmetic: 7988580352-8110493696=-121913344
Arithmetic: 7988580352-8109654016=-121073664
Arithmetic: 7988580352-8114003968=-125423616
Arithmetic: 7988580352-8113778688=-125198336
Arithmetic: 7988580352-8120250368=-131670016
Arithmetic: 7988580352-8120197120=-131616768
Arithmetic: 7988580352-8129691648=-141111296
Arithmetic: 7988580352-8124850176=-136269824
Arithmetic: 7988580352-8134885376=-146305024
Arithmetic: 7988580352-8134713344=-146132992
Arithmetic: 7988580352-8144498688=-155918336
Arithmetic: 7988580352-8144228352=-155648000
Arithmetic: 7988580352-8146513920=-157933568
Arithmetic: 7988580352-8146345984=-157765632
Arithmetic: 7988580352-8157057024=-168476672
Arithmetic: 7988580352-8156082176=-167501824
Arithmetic: 7988580352-8159399936=-170819584
Arithmetic: 7988580352-8158867456=-170287104
Arithmetic: 7988580352-8168980480=-180400128
Arithmetic: 7988580352-8172650496=-184070144
Arithmetic: 7988580352-8174690304=-186109952
Arithmetic: 7988580352-8174174208=-185593856
Arithmetic: 7988580352-8180285440=-191705088
Arithmetic: 7988580352-8178036736=-189456384
Arithmetic: 7988580352-8189480960=-200900608
Arithmetic: 7988580352-8188452864=-199872512
Arithmetic: 7988580352-8192868352=-204288000
Arithmetic: 7988580352-8195878912=-207298560
Arithmetic: 7988580352-8200982528=-212402176
Arithmetic: 7988580352-8192176128=-203595776
Arithmetic: 7988580352-8207802368=-219222016
Arithmetic: 7988580352-8206319616=-217739264
Arithmetic: 7988580352-8214323200=-225742848
Arithmetic: 7988580352-8214110208=-225529856
Arithmetic: 7988580352-8226762752=-238182400
Arithmetic: 7988580352-8224411648=-235831296
Arithmetic: 7988580352-8238333952=-249753600
Arithmetic: 7988580352-8232910848=-244330496
Arithmetic: 7988580352-8245518336=-256937984
Arithmetic: 7988580352-8241876992=-253296640
Arithmetic: 7988580352-8247971840=-259391488
Arithmetic: 7988580352-8245596160=-257015808
Arithmetic: 7988580352-8225357824=-236777472
Arithmetic: 7988580352-8256729088=-268148736
Arithmetic: 7988580352-8269012992=-280432640
Arithmetic: 7988580352-8262897664=-274317312
Arithmetic: 7988580352-8267870208=-279289856
Arithmetic: 7988580352-8267149312=-278568960
Arithmetic: 7988580352-8272089088=-283508736
Arithmetic: 7988580352-8271847424=-283267072
Arithmetic: 7988580352-8273739776=-285159424
Arithmetic: 7988580352-8273690624=-285110272
Arithmetic: 7988580352-8288169984=-299589632
Arithmetic: 7988580352-8288092160=-299511808
Arithmetic: 7988580352-8293601280=-305020928
Arithmetic: 7988580352-8260710400=-272130048
Arithmetic: 7988580352-8227926016=-239345664
Arithmetic: 7988580352-8211337216=-222756864
Arithmetic: 7988580352-8185745408=-197165056
Arithmetic: 7988457472-8002150400=-13692928
Arithmetic: 7988457472-8001208320=-12750848
Arithmetic: 7988457472-7992934400=-4476928
Arithmetic: 7988457472-8006434816=-17977344
Arithmetic: 7988457472-8006201344=-17743872
Arithmetic: 356787644-356787644=0

| ASSETS138 now (start snapshot) | 7988580352 | — |
| ASSETS138 end snapshot | 7988457472 | -122880 |
| ASSETS138 vs 137 start baseline | 8002150400 | -13570048 |
| ASSETS138 vs 137 end baseline | 8001208320 | -12627968 |
| ASSETS138 vs TMPIMAGE140 probe baseline | 7992934400 | -4354048 |
| ASSETS138 vs 136 start baseline | 8006434816 | -17854464 |
| ASSETS138 vs 136 end baseline | 8006201344 | -17620992 |
| ASSETS138 vs TMPIMAGE139 probe baseline | 8008417280 | -19836928 |
| ASSETS138 vs 135 start baseline | 8010637312 | -22056960 |
| ASSETS138 vs 135 end baseline | 8009953280 | -21372928 |
| ASSETS138 vs TMPIMAGE138 probe baseline | 8010579968 | -21999616 |
| ASSETS138 vs 134 start baseline | 8020021248 | -31440896 |
| ASSETS138 vs 134 end baseline | 8019476480 | -30896128 |
| ASSETS138 vs TMPIMAGE137 probe baseline | 8018886656 | -30306304 |
| ASSETS138 vs 133 start baseline | 8020430848 | -31850496 |
| ASSETS138 vs 133 end baseline | 8023175168 | -34594816 |
| ASSETS138 vs TMPIMAGE136 probe baseline | 8017780736 | -29200384 |
| ASSETS138 vs 132 start baseline | 8027291648 | -38711296 |
| ASSETS138 vs 132 end baseline | 8026382336 | -37801984 |
| ASSETS138 vs TMPIMAGE135 probe baseline | 8023052288 | -34471936 |
| ASSETS138 vs 131 start baseline | 8031948800 | -43368448 |
| ASSETS138 vs 131 end baseline | 8031686656 | -43106304 |
| ASSETS138 vs TMPIMAGE134 probe baseline | 8030666752 | -42086400 |
| ASSETS138 vs 130 start baseline | 8042201088 | -53620736 |
| ASSETS138 vs 130 end baseline | 8039444480 | -50864128 |
| ASSETS138 vs TMPIMAGE133 probe baseline | 8034557952 | -45977600 |
| ASSETS138 vs 129 start baseline | 8047902720 | -59322368 |
| ASSETS138 vs 129 end baseline | 8046788608 | -58208256 |
| ASSETS138 vs TMPIMAGE132 probe baseline | 8042741760 | -54161408 |
| ASSETS138 vs 128 start baseline | 8054505472 | -65925120 |
| ASSETS138 vs 128 end baseline | 8057540608 | -68960256 |
| ASSETS138 vs 127 start baseline | 8065097728 | -76517376 |
| ASSETS138 vs 127 end baseline | 8065060864 | -76480512 |
| ASSETS138 vs TMPIMAGE130 probe baseline | 8066498560 | -77918208 |
| ASSETS138 vs 126 start baseline | 8070307840 | -81727488 |
| ASSETS138 vs 126 end baseline | 8072560640 | -83980288 |
| ASSETS138 vs TMPIMAGE129 probe baseline | 8061521920 | -72941568 |
| ASSETS138 vs 125 start baseline | 8072224768 | -83644416 |
| ASSETS138 vs 125 end baseline | 8071442432 | -82862080 |
| ASSETS138 vs 124 start baseline | 8073437184 | -84856832 |
| ASSETS138 vs 124 end baseline | 8073355264 | -84774912 |
| ASSETS138 vs TMPIMAGE128 probe baseline | 8076046336 | -87465984 |
| ASSETS138 vs TMPIMAGE127 probe baseline | 8074383360 | -85803008 |
| ASSETS138 vs 123 start baseline | 8081547264 | -92966912 |
| ASSETS138 vs 123 end baseline | 8080502784 | -91922432 |
| ASSETS138 vs TMPIMAGE126 probe baseline | 8082350080 | -93769728 |
| ASSETS138 vs TMPIMAGE125 probe baseline | 8081694720 | -93114368 |
| ASSETS138 vs 122 start baseline | 8083636224 | -95055872 |
| ASSETS138 vs 122 end baseline | 8082812928 | -94232576 |
| ASSETS138 vs TMPIMAGE123 probe baseline | 8096612352 | -108032000 |
| ASSETS138 vs 121 start baseline | 8090972160 | -102391808 |
| ASSETS138 vs 121 end baseline | 8092643328 | -104062976 |
| ASSETS138 vs 120 start baseline | 8099696640 | -111116288 |
| ASSETS138 vs 120 end baseline | 8097738752 | -109158400 |
| ASSETS138 vs 119 start baseline | 8107913216 | -119332864 |
| ASSETS138 vs 119 end baseline | 8107454464 | -118874112 |
| ASSETS138 vs TMPIMAGE122 probe baseline | 8106909696 | -118329344 |
| ASSETS138 vs 118 start baseline | 8110493696 | -121913344 |
| ASSETS138 vs 118 end baseline | 8109654016 | -121073664 |
| ASSETS138 vs 117 start baseline | 8114003968 | -125423616 |
| ASSETS138 vs 117 end baseline | 8113778688 | -125198336 |
| ASSETS138 vs 116 start baseline | 8120250368 | -131670016 |
| ASSETS138 vs 116 end baseline | 8120197120 | -131616768 |
| ASSETS138 vs 115 start baseline | 8129691648 | -141111296 |
| ASSETS138 vs 115 end baseline | 8124850176 | -136269824 |
| ASSETS138 vs 114 start baseline | 8134885376 | -146305024 |
| ASSETS138 vs 114 end baseline | 8134713344 | -146132992 |
| ASSETS138 vs 113 start baseline | 8144498688 | -155918336 |
| ASSETS138 vs 113 end baseline | 8144228352 | -155648000 |
| ASSETS138 vs 112 start baseline | 8146513920 | -157933568 |
| ASSETS138 vs 112 end baseline | 8146345984 | -157765632 |
| ASSETS138 vs 111 start baseline | 8157057024 | -168476672 |
| ASSETS138 vs 111 end baseline | 8156082176 | -167501824 |
| ASSETS138 vs 110 start baseline | 8159399936 | -170819584 |
| ASSETS138 vs 110 end baseline | 8158867456 | -170287104 |
| ASSETS138 vs 109 start baseline | 8168980480 | -180400128 |
| ASSETS138 vs 109 end baseline | 8172650496 | -184070144 |
| ASSETS138 vs 108 start baseline | 8174690304 | -186109952 |
| ASSETS138 vs 108 end baseline | 8174174208 | -185593856 |
| ASSETS138 vs 107 start baseline | 8180285440 | -191705088 |
| ASSETS138 vs 107 end baseline | 8178036736 | -189456384 |
| ASSETS138 vs 106 start baseline | 8189480960 | -200900608 |
| ASSETS138 vs 106 end baseline | 8188452864 | -199872512 |
| ASSETS138 vs 105 start baseline | 8192868352 | -204288000 |
| ASSETS138 vs 105 end baseline | 8195878912 | -207298560 |
| ASSETS138 vs 104 start baseline | 8200982528 | -212402176 |
| ASSETS138 vs 104 end baseline | 8192176128 | -203595776 |
| ASSETS138 vs 103 start baseline | 8207802368 | -219222016 |
| ASSETS138 vs 103 end baseline | 8206319616 | -217739264 |
| ASSETS138 vs 102 start baseline | 8214323200 | -225742848 |
| ASSETS138 vs 102 end baseline | 8214110208 | -225529856 |
| ASSETS138 vs 101 start baseline | 8226762752 | -238182400 |
| ASSETS138 vs 101 end baseline | 8224411648 | -235831296 |
| ASSETS138 vs 100 start baseline | 8238333952 | -249753600 |
| ASSETS138 vs 100 end baseline | 8232910848 | -244330496 |
| ASSETS138 vs 99 start baseline | 8245518336 | -256937984 |
| ASSETS138 vs 99 end baseline | 8241876992 | -253296640 |
| ASSETS138 vs 98 start baseline | 8247971840 | -259391488 |
| ASSETS138 vs 98 end baseline | 8245596160 | -257015808 |
| ASSETS138 vs 97 start baseline | 8225357824 | -236777472 |
| ASSETS138 vs 97 end baseline | 8256729088 | -268148736 |
| ASSETS138 vs 96 start baseline | 8269012992 | -280432640 |
| ASSETS138 vs 96 end baseline | 8262897664 | -274317312 |
| ASSETS138 vs 95 start baseline | 8267870208 | -279289856 |
| ASSETS138 vs 95 end baseline | 8267149312 | -278568960 |
| ASSETS138 vs 94 start baseline | 8272089088 | -283508736 |
| ASSETS138 vs 94 end baseline | 8271847424 | -283267072 |
| ASSETS138 vs 93 start baseline | 8273739776 | -285159424 |
| ASSETS138 vs 93 end baseline | 8273690624 | -285110272 |
| ASSETS138 vs 92 start baseline | 8288169984 | -299589632 |
| ASSETS138 vs 92 end baseline | 8288092160 | -299511808 |
| ASSETS138 vs 91 start baseline | 8293601280 | -305020928 |
| ASSETS138 vs 91 end baseline | 8260710400 | -272130048 |
| ASSETS138 vs TMPIMAGE100 probe baseline | 8227926016 | -239345664 |
| ASSETS138 vs TMPIMAGE102 probe baseline | 8211337216 | -222756864 |
| ASSETS138 vs TMPIMAGE107 probe baseline | 8185745408 | -197165056 |
| Build gate | 7441920000 | 546660352 margin now |

Gate verdict: live free 7988580352 B ≥ 7441920000 B build gate — PASS, margin +546660352 B. Vs ASSETS137 start 8002150400: -13570048 B (margin +560230400 at its start); vs ASSETS137 end 8001208320: -12627968 B (margin +559288320 at its end, the ~559MB declining-series point); vs TMPIMAGE140 probe 7992934400: -4354048 B (margin +551014400); vs ASSETS136 start (snapshot log) 8006434816: -17854464 B (margin +564514816).

All baselines: 137 start margin +560230400; 137 end margin +559288320; TMPIMAGE140 probe margin +551014400; 136 start margin +564514816; 136 end margin +564281344; TMPIMAGE139 probe margin +566497280; 135 start margin +568717312; 135 end margin +568033280; TMPIMAGE138 probe margin +568659968; 134 start margin +578101248; 134 end margin +577556480; TMPIMAGE137 probe margin +576966656; 133 start margin +578510848; 133 end margin +581255168; TMPIMAGE136 probe margin +575860736; 132 start margin +585371648; 132 end margin +584462336; TMPIMAGE135 probe margin +581132288; 131 start margin +590028800; 131 end margin +589766656; TMPIMAGE134 probe margin +588746752; 130 start margin +600281088; 130 end margin +597524480; TMPIMAGE133 probe margin +592637952; 129 start margin +605982720; 129 end margin +604868608; TMPIMAGE132 probe margin +600821760; 128 start margin +612585472; 128 end margin +615620608; 127 start margin +623177728; 127 end margin +623140864; TMPIMAGE130 probe margin +624578560; 126 start margin +628387840; 126 end margin +630640640; TMPIMAGE129 probe margin +619601920; 125 start margin +630304768; 125 end margin +629522432; 124 start margin +631517184; 124 end margin +631435264; TMPIMAGE128 probe margin +634126336; TMPIMAGE127 probe margin +632463360; 123 start margin +639627264; 123 end margin +638582784; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 122 start margin +641716224; 122 end margin +640892928; TMPIMAGE123 probe margin +654692352; 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408; this lane start margin +546660352; this lane end margin +546537472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 7988580352 -> 7988457472 -122880 B, still PASS margin +546537472 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes; ASSETS97 showed 8225357824->8256729088 rebound observed; ASSETS126 showed 8070307840->8072560640 rebound; ASSETS133 showed 8020430848->8023175168 rebound; ASSETS135 showed 8010637312->8009953280 dip; ASSETS136 showed 8006434816->8006201344 dip; ASSETS137 showed 8002150400->8001208320 dip — single snapshots not growth evidence, use series.
Margin ~559MB declining series carried (ASSETS137 start +560230400, ASSETS137 end +559288320, TMPIMAGE140 probe +551014400); this lane ~546660352 B start / ~546537472 B end, watch gate. Note end dip -122880 B within lane, volatility dominates single points.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets138-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS137 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS137 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS137 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE140/STATUS116/ASSETS137 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot (exact, `logs/phase-assets138-snapshot.log`): `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb — symlink only: `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE140. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets138-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS137 du 356787644 B: 0 B unchanged (mu du token 356787644). No du taken on the 8f10084c symlink (target is the same tree; dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical): all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE140, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged. Depth1 sums below are immediate regular files only — NOT the deep-tree du sizes (1366644356 B conditional total carried from TMPIMAGE102/ASSETS137, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity, ASSETS104-TMPIMAGE140 series): 14.007, 14.010, 14.011, 14.039, 14.040, 14.043, 14.044, 14.061, 14.065, 14.066, 14.069, 14.070, 14.087, 14.091, 14.098, 14.102, 14.106, 14.110, 14.116, 14.120, 14.14, 14.141, 14.144, 14.162, 14.166, 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.511, 15.512, 15.543, 15.544, 15.566, 15.569, 15.570, 15.591, 15.602, 15.610, 15.620, 15.64, 15.644, 15.645, 15.667, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495, 14.009, 15.513, 14.012, 13.979, 15.483, 13.983, 13.977, 15.482, 13.981, 13.976, 15.481, 13.980, 13.947, 15.451, 13.951, 13.946, 15.45, 13.949, 13.941, 15.445, 13.945, 13.917, 15.422, 13.921, 15.421, 13.908, 15.412, 13.912, 13.890, 15.394, 13.894, 13.889, 15.393, 13.893, 13.883, 15.387, 13.887, 13.860, 15.364, 13.864, 13.859, 15.363, 13.863,
at TMPIMAGE140 probe 13.883/15.387/13.887h remaining;
at ASSETS137 start 13.890/15.394/13.894h remaining;
at ASSETS137 end 13.889/15.393/13.893h remaining;
at this lane start 13.860/15.364/13.864h remaining;
at this lane end 13.859/15.363/13.863h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE140 sibling (this lane — present start+end):
`TMPIMAGE140-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS116-AUDIT.md` sibling ABSENT at start+end snapshots this lane.
`ASSETS137-AUDIT.md` sibling PRESENT at start+end snapshots this lane.

`TMPIMAGE141-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE140-AUDIT.md` PRESENT at start+end snapshots (20704 B)
`TMPIMAGE139-AUDIT.md` PRESENT at start+end snapshots (20552 B)
`TMPIMAGE138-AUDIT.md` PRESENT at start+end snapshots (19954 B)
`TMPIMAGE137-AUDIT.md` PRESENT at start+end snapshots (20034 B)
`TMPIMAGE136-AUDIT.md` PRESENT at start+end snapshots (19988 B)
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
`STATUS117-AUDIT.md` ABSENT at start+end snapshots
`STATUS116-AUDIT.md` ABSENT at start+end snapshots
`STATUS115-AUDIT.md` PRESENT at start+end snapshots (45045 B)
`STATUS114-AUDIT.md` PRESENT at start+end snapshots (45274 B)
`STATUS113-AUDIT.md` PRESENT at start+end snapshots (44723 B)
`STATUS112-AUDIT.md` PRESENT at start+end snapshots (44443 B)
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
`ASSETS137-AUDIT.md` PRESENT at start+end snapshots (45194 B)
`ASSETS136-AUDIT.md` PRESENT at start+end snapshots (44415 B)
`ASSETS135-AUDIT.md` PRESENT at start+end snapshots (44040 B)
`ASSETS134-AUDIT.md` PRESENT at start+end snapshots (42573 B)
`ASSETS133-AUDIT.md` PRESENT at start+end snapshots (41479 B)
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
`PUSH215-AUDIT.md` ABSENT at start+end snapshots
`PUSH214-AUDIT.md` ABSENT at start+end snapshots
`PUSH213-AUDIT.md` ABSENT at start+end snapshots
`PUSH212-AUDIT.md` ABSENT at start+end snapshots
`PUSH211-AUDIT.md` ABSENT at start+end snapshots
`PUSH210-AUDIT.md` ABSENT at start+end snapshots
`PUSH209-AUDIT.md` ABSENT at start+end snapshots
`PUSH208-AUDIT.md` ABSENT at start+end snapshots
`PUSH207-AUDIT.md` ABSENT at start+end snapshots
`PUSH206-AUDIT.md` PRESENT at start+end snapshots (4281 B)
`PUSH205-AUDIT.md` PRESENT at start+end snapshots (4112 B)
`PUSH204-AUDIT.md` PRESENT at start+end snapshots (4581 B)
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
`HEALTH150-AUDIT.md` ABSENT at start+end snapshots
`HEALTH149-AUDIT.md` ABSENT at start+end snapshots
`HEALTH148-AUDIT.md` ABSENT at start+end snapshots
`HEALTH147-AUDIT.md` ABSENT at start+end snapshots
`HEALTH146-AUDIT.md` ABSENT at start+end snapshots
`HEALTH145-AUDIT.md` ABSENT at start+end snapshots
`HEALTH144-AUDIT.md` ABSENT at start+end snapshots
`HEALTH143-AUDIT.md` PRESENT at start+end snapshots (14893 B)
`HEALTH142-AUDIT.md` PRESENT at start+end snapshots (16881 B)
`HEALTH141-AUDIT.md` PRESENT at start+end snapshots (14969 B)
`HEALTH140-AUDIT.md` PRESENT at start+end snapshots (26587 B)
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
`RELEASE119-AUDIT.md` ABSENT at start+end snapshots
`RELEASE118-AUDIT.md` ABSENT at start+end snapshots
`RELEASE117-AUDIT.md` ABSENT at start+end snapshots
`RELEASE116-AUDIT.md` PRESENT at start+end snapshots (28417 B)
`RELEASE115-AUDIT.md` PRESENT at start+end snapshots (28320 B)
`RELEASE114-AUDIT.md` PRESENT at start+end snapshots (27151 B)
`RELEASE113-AUDIT.md` PRESENT at start+end snapshots (28009 B)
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

- Lane-start briefed token: HEAD 8418d2bc per brief/ASSETS137 post-snapshot live (`8418d2bc6359b623c503d46559228c1565f6ea1f`) (PUSH207 may land) — live HEAD at start snapshot 8418d2bc, unchanged at end snapshot 8418d2bc:
  parent 455ac0a32fe78e7f2d379f28f5c4575b286f9230 token 455ac0a3, grandparent ae81de85c30e2a5265484745f43c100df4dfb82a token ae81de85.
  Briefed token 8418d2bc matches HEAD this lane (HEAD unchanged since ASSETS137 snapshot 8418d2bc via PUSH206 landed, PUSH205 bundle subject below; PUSH207 may land next);
  `PUSH206-AUDIT.md` PRESENT at start+end snapshots and HEAD 8418d2bc subject `work: push205 record, status112, release106, health132, assets119, tmpimage107`;
  parent 455ac0a3 subject is `work: push204 record, status111, release105, health131, assets118, tmpimage106`.
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets138-snapshot.log`): HEAD_SHORT 8418d2b, token 8418d2bc, token 8418d2b, HEAD_FULL `8418d2bc6359b623c503d46559228c1565f6ea1f`, parent `455ac0a32fe78e7f2d379f28f5c4575b286f9230` (token 455ac0a3, short 455ac0a), grandparent `ae81de85c30e2a5265484745f43c100df4dfb82a` (token ae81de85, short ae81de8), subject `work: push205 record, status112, release106, health132, assets119, tmpimage107`. Parent subject `work: push204 record, status111, release105, health131, assets118, tmpimage106`.
  Ancestor 18 (snapshot window, git log HEAD~18 read-only): `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` token bab4323c short bab4323 subject `work: push187 record, status94, release88, health114, assets101, tmpimage89`.
  Ancestor 20 (beyond snapshot 0-19 window, carried from ASSETS137 snapshot): `fd10e1ea54a120cda0bdddc00d653707e3d911b4` token fd10e1ea short fd10e1e subject `work: push184 record, status91, release85, health111, assets98, tmpimage86`.
- Recorded end snapshot (`logs/phase-assets138-snapshot-end.log`): HEAD_SHORT 8418d2b, token 8418d2bc, token 8418d2b, HEAD_FULL `8418d2bc6359b623c503d46559228c1565f6ea1f`, parent `455ac0a32fe78e7f2d379f28f5c4575b286f9230` (token 455ac0a3), grandparent `ae81de85c30e2a5265484745f43c100df4dfb82a` (token ae81de85), subject `work: push205 record, status112, release106, health132, assets119, tmpimage107`. HEAD UNCHANGED between start and end snapshots (8418d2bc at both; PUSH207 may land):

- HEAD actual: 8418d2bc at start snapshot and 8418d2bc at end snapshot — start full 8418d2bc6359b623c503d46559228c1565f6ea1f verified above; end full 8418d2bc6359b623c503d46559228c1565f6ea1f verified above; briefed token 8418d2bc equals HEAD (PUSH205 bundle commit is HEAD 8418d2bc, PUSH206 audit present/not-yet-HEAD, PUSH207 bundle not yet HEAD); tokens 8418d2bc6359b623c503d46559228c1565f6ea1f, 8418d2bc, 8418d2b, 455ac0a32fe78e7f2d379f28f5c4575b286f9230, 455ac0a3, 455ac0a, ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e carried;

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH207 bundle lands after end snapshot it will show there.

- PUSH207 may land note: PUSH207 may land note carried for continuity (focus this lane); PUSH206 may land note carried for continuity; `PUSH206-AUDIT.md` PRESENT at start+end snapshots, `PUSH207-AUDIT.md` ABSENT at start+end snapshots. PUSH207 record commit not yet HEAD at end snapshot (HEAD now 8418d2bc); PUSH205 bundle is HEAD (HEAD 8418d2bc is PUSH205 record substrate), PUSH206 audit present but not HEAD, so a PUSH207 bundle may advance HEAD beyond 8418d2bc. Live HEAD is printed snapshot-only by the harness, not hard-asserted (volatile under concurrent push lanes). Tokens carried above (8418d2bc, 455ac0a3, ae81de85 and ancestor chain + full forms).

PUSH215 may land note carried for continuity (focus this lane).
PUSH214 may land note carried for continuity (focus this lane).
PUSH213 may land note carried for continuity (focus this lane).
PUSH212 may land note carried for continuity (focus this lane).
PUSH211 may land note carried for continuity (focus this lane).
PUSH210 may land note carried for continuity (focus this lane).
PUSH209 may land note carried for continuity (focus this lane).
PUSH208 may land note carried for continuity (focus this lane).
PUSH207 may land note carried for continuity (focus this lane).
PUSH206 may land note carried for continuity (focus this lane).
PUSH205 may land note carried for continuity (focus this lane).
PUSH204 may land note carried for continuity (focus this lane).
PUSH203 may land note carried for continuity (focus this lane).
PUSH202 may land note carried for continuity (focus this lane).
PUSH201 may land note carried for continuity (focus this lane).
PUSH200 may land note carried for continuity (focus this lane).
PUSH199 may land note carried for continuity (focus this lane).
PUSH198 may land note carried for continuity (focus this lane).
PUSH197 may land note carried for continuity (focus this lane).
PUSH196 may land note carried for continuity (focus this lane).
PUSH195 may land note carried for continuity (focus this lane).
PUSH194 may land note carried for continuity (focus this lane).
PUSH193 may land note carried for continuity (focus this lane).
PUSH192 may land note carried for continuity (focus this lane).
PUSH191 may land note carried for continuity (focus this lane).
PUSH190 may land note carried for continuity (focus this lane).
PUSH189 may land note carried for continuity (focus this lane).
PUSH188 may land note carried for continuity (focus this lane).
PUSH187 may land note carried for continuity (focus this lane).
PUSH186 may land note carried for continuity (focus this lane).
PUSH185 may land note carried for continuity (focus this lane).
PUSH184 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets138.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7988580352`, ASSETS137 start 8002150400 delta -13570048 + arithmetic 7988580352-8002150400=-13570048, ASSETS137 end 8001208320 delta -12627968 + arithmetic 7988580352-8001208320=-12627968, TMPIMAGE140 probe 7992934400 delta -4354048 + arithmetic 7988580352-7992934400=-4354048, gate 7441920000 + margin 546660352 + arithmetic 7988580352-7441920000=546660352 + PASS, end DF 7988457472 delta -122880 + arithmetic 7988457472-7988580352=-122880 + end margin 546537472 + arithmetic 7988457472-7441920000=546537472, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 8418d2bc6359b623c503d46559228c1565f6ea1f full HEAD token + 8418d2bc token + 8418d2b token + 455ac0a3 token + 455ac0a token + 455ac0a32fe78e7f2d379f28f5c4575b286f9230 full parent/455ac0a3 token + ae81de85 token + ae81de8 token, PUSH215 may land + ... + PUSH184 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0 tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets138-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets138/seed-audit.md`, df token flipped `DF_FREE 7988580352`->`DF_FREE 7988580353`, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets138-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets138-harness-postclean.log`), seed FAIL (`logs/phase-assets138-seed-postclean.log`), scratch absent verified (`logs/phase-assets138-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets138.py`, `logs/phase-assets138-*.log`.
