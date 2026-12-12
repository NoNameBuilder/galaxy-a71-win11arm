# ASSETS141 audit — disk + out/ assets snapshot #141 (report only)

Lane ASSETS141. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets141/` (removed at end, verified absent).
Logs: `logs/phase-assets141-*.log`. Harness: `scripts/test-assets141.py`.

Sources read: `ASSETS140-AUDIT.md` (DF 7972077568->7971864576, HEAD fba9b95d PUSH208, margin ~530157568 start / ~529944576 end ~529MB declining series),
`TMPIMAGE143-AUDIT.md` sibling snapshot-or-absent (PRESENT 19692 B at start snapshot this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, specifically fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00, conditional 1366644356 B carried unchanged via TMPIMAGE143/TMPIMAGE142; probe DF 7971840000, hours 13.812/15.316/13.816),
`STATUS118-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end snapshots this lane; STATUS117 PRESENT 49481 B, start DF 7981473792 end 7981416448 there).
`ASSETS140-AUDIT.md` read for carry (DF start 7972077568 end 7971864576, HEAD fba9b95d at its snapshots, token fba9b95d then; live HEAD a978ebad PUSH208 record landed this lane, PUSH209 may land).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets141-snapshot.log`, rc0, scratch `tmp/phase-assets141/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets141-du.log`, rc0, timeout not hit), (3) end listdir re-check (`logs/phase-assets141-snapshot-end.log`, rc0; diff vs start snapshot = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END + PUSH209-AUDIT.md sibling ABSENT->PRESENT 4480 B only). No recursive walks by python, no hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:40:12.660803+02:00 start, 2026-12-12T06:40:23.651297+02:00 end (snapshot logs).

Sibling churn note: siblings identical presence start vs end snapshots this lane except `PUSH209-AUDIT.md` ABSENT start -> PRESENT 4480 B end (in-flight lane writing); diff otherwise = SNAPSHOT_TIME + DF_FREE + HOURS rounding + SNAPSHOT_END only. Start sizes govern audit sibling list below, PUSH209 end size noted there. Also vs ASSETS140: TMPIMAGE143 now PRESENT 19692 B, STATUS117 size 49481 B (was 49421 B ASSETS140), RELEASE119 now PRESENT 27975 B, RELEASE118 26208 B (ASSETS140 end size), ASSETS140 size 48248 B at start here.

## 1. Disk free — now vs ASSETS140/TMPIMAGE143; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets141-snapshot.log`):
DF_FREE 7970516992

Arithmetic: 7970516992-7441920000=528596992
Arithmetic: 7968858112-7970516992=-1658880
Arithmetic: 7968858112-7441920000=526938112
Arithmetic: 7970516992-7972077568=-1560576
Arithmetic: 7970516992-7971864576=-1347584
Arithmetic: 7970516992-7971840000=-1323008
Arithmetic: 7970516992-7980871680=-10354688
Arithmetic: 7970516992-7984287744=-13770752
Arithmetic: 7970516992-7979261952=-8744960
Arithmetic: 7970516992-7981473792=-10956800
Arithmetic: 7970516992-7981416448=-10899456
Arithmetic: 7970516992-7988580352=-18063360
Arithmetic: 7970516992-7988457472=-17940480
Arithmetic: 7970516992-7990595584=-20078592
Arithmetic: 7970516992-8002150400=-31633408
Arithmetic: 7970516992-8001208320=-30691328
Arithmetic: 7970516992-7992934400=-22417408
Arithmetic: 7970516992-8006434816=-35917824
Arithmetic: 7970516992-8006201344=-35684352
Arithmetic: 7970516992-8008417280=-37900288
Arithmetic: 7970516992-8010637312=-40120320
Arithmetic: 7970516992-8009953280=-39436288
Arithmetic: 7970516992-8010579968=-40062976
Arithmetic: 7970516992-8020021248=-49504256
Arithmetic: 7970516992-8019476480=-48959488
Arithmetic: 7970516992-8018886656=-48369664
Arithmetic: 7970516992-8020430848=-49913856
Arithmetic: 7970516992-8023175168=-52658176
Arithmetic: 7970516992-8017780736=-47263744
Arithmetic: 7970516992-8027291648=-56774656
Arithmetic: 7970516992-8026382336=-55865344
Arithmetic: 7970516992-8023052288=-52535296
Arithmetic: 7970516992-8031948800=-61431808
Arithmetic: 7970516992-8031686656=-61169664
Arithmetic: 7970516992-8030666752=-60149760
Arithmetic: 7970516992-8042201088=-71684096
Arithmetic: 7970516992-8039444480=-68927488
Arithmetic: 7970516992-8034557952=-64040960
Arithmetic: 7970516992-8047902720=-77385728
Arithmetic: 7970516992-8046788608=-76271616
Arithmetic: 7970516992-8042741760=-72224768
Arithmetic: 7970516992-8054505472=-83988480
Arithmetic: 7970516992-8057540608=-87023616
Arithmetic: 7970516992-8065097728=-94580736
Arithmetic: 7970516992-8065060864=-94543872
Arithmetic: 7970516992-8066498560=-95981568
Arithmetic: 7970516992-8070307840=-99790848
Arithmetic: 7970516992-8072560640=-102043648
Arithmetic: 7970516992-8061521920=-91004928
Arithmetic: 7970516992-8072224768=-101707776
Arithmetic: 7970516992-8071442432=-100925440
Arithmetic: 7970516992-8073437184=-102920192
Arithmetic: 7970516992-8073355264=-102838272
Arithmetic: 7970516992-8076046336=-105529344
Arithmetic: 7970516992-8074383360=-103866368
Arithmetic: 7970516992-8081547264=-111030272
Arithmetic: 7970516992-8080502784=-109985792
Arithmetic: 7970516992-8082350080=-111833088
Arithmetic: 7970516992-8081694720=-111177728
Arithmetic: 7970516992-8083636224=-113119232
Arithmetic: 7970516992-8082812928=-112295936
Arithmetic: 7970516992-8096612352=-126095360
Arithmetic: 7970516992-8090972160=-120455168
Arithmetic: 7970516992-8092643328=-122126336
Arithmetic: 7970516992-8099696640=-129179648
Arithmetic: 7970516992-8097738752=-127221760
Arithmetic: 7970516992-8107913216=-137396224
Arithmetic: 7970516992-8107454464=-136937472
Arithmetic: 7970516992-8106909696=-136392704
Arithmetic: 7970516992-8110493696=-139976704
Arithmetic: 7970516992-8109654016=-139137024
Arithmetic: 7970516992-8114003968=-143486976
Arithmetic: 7970516992-8113778688=-143261696
Arithmetic: 7970516992-8120250368=-149733376
Arithmetic: 7970516992-8120197120=-149680128
Arithmetic: 7970516992-8129691648=-159174656
Arithmetic: 7970516992-8124850176=-154333184
Arithmetic: 7970516992-8134885376=-164368384
Arithmetic: 7970516992-8134713344=-164196352
Arithmetic: 7970516992-8144498688=-173981696
Arithmetic: 7970516992-8144228352=-173711360
Arithmetic: 7970516992-8146513920=-175996928
Arithmetic: 7970516992-8146345984=-175828992
Arithmetic: 7970516992-8157057024=-186540032
Arithmetic: 7970516992-8156082176=-185565184
Arithmetic: 7970516992-8159399936=-188882944
Arithmetic: 7970516992-8158867456=-188350464
Arithmetic: 7970516992-8168980480=-198463488
Arithmetic: 7970516992-8172650496=-202133504
Arithmetic: 7970516992-8174690304=-204173312
Arithmetic: 7970516992-8174174208=-203657216
Arithmetic: 7970516992-8180285440=-209768448
Arithmetic: 7970516992-8178036736=-207519744
Arithmetic: 7970516992-8189480960=-218963968
Arithmetic: 7970516992-8188452864=-217935872
Arithmetic: 7970516992-8192868352=-222351360
Arithmetic: 7970516992-8195878912=-225361920
Arithmetic: 7970516992-8200982528=-230465536
Arithmetic: 7970516992-8192176128=-221659136
Arithmetic: 7970516992-8207802368=-237285376
Arithmetic: 7970516992-8206319616=-235802624
Arithmetic: 7970516992-8214323200=-243806208
Arithmetic: 7970516992-8214110208=-243593216
Arithmetic: 7970516992-8226762752=-256245760
Arithmetic: 7970516992-8224411648=-253894656
Arithmetic: 7970516992-8238333952=-267816960
Arithmetic: 7970516992-8232910848=-262393856
Arithmetic: 7970516992-8245518336=-275001344
Arithmetic: 7970516992-8241876992=-271360000
Arithmetic: 7970516992-8247971840=-277454848
Arithmetic: 7970516992-8245596160=-275079168
Arithmetic: 7970516992-8225357824=-254840832
Arithmetic: 7970516992-8256729088=-286212096
Arithmetic: 7970516992-8269012992=-298496000
Arithmetic: 7970516992-8262897664=-292380672
Arithmetic: 7970516992-8267870208=-297353216
Arithmetic: 7970516992-8267149312=-296632320
Arithmetic: 7970516992-8272089088=-301572096
Arithmetic: 7970516992-8271847424=-301330432
Arithmetic: 7970516992-8273739776=-303222784
Arithmetic: 7970516992-8273690624=-303173632
Arithmetic: 7970516992-8288169984=-317652992
Arithmetic: 7970516992-8288092160=-317575168
Arithmetic: 7970516992-8293601280=-323084288
Arithmetic: 7970516992-8260710400=-290193408
Arithmetic: 7970516992-8227926016=-257409024
Arithmetic: 7970516992-8211337216=-240820224
Arithmetic: 7970516992-8185745408=-215228416
Arithmetic: 7968858112-7972077568=-3219456
Arithmetic: 7968858112-7971864576=-3006464
Arithmetic: 7968858112-7971840000=-2981888
Arithmetic: 7968858112-7981473792=-12615680
Arithmetic: 7968858112-7981416448=-12558336
Arithmetic: 356787644-356787644=0

| ASSETS141 now (start snapshot) | 7970516992 | — |
| ASSETS141 end snapshot | 7968858112 | -1658880 |
| ASSETS140 start baseline | 7972077568 | -1560576 |
| ASSETS140 end baseline | 7971864576 | -1347584 |
| TMPIMAGE143 probe baseline | 7971840000 | -1323008 |
| ASSETS141 vs 139 start baseline | 7980871680 | -10354688 |
| ASSETS141 vs 139 end baseline | 7984287744 | -13770752 |
| ASSETS141 vs TMPIMAGE142 probe baseline | 7979261952 | -8744960 |
| STATUS117 start baseline | 7981473792 | -10956800 |
| STATUS117 end baseline | 7981416448 | -10899456 |
| ASSETS141 vs 138 start baseline | 7988580352 | -18063360 |
| ASSETS141 vs 138 end baseline | 7988457472 | -17940480 |
| ASSETS141 vs TMPIMAGE141 probe baseline | 7990595584 | -20078592 |
| ASSETS141 vs 137 start baseline | 8002150400 | -31633408 |
| ASSETS141 vs 137 end baseline | 8001208320 | -30691328 |
| ASSETS141 vs TMPIMAGE140 probe baseline | 7992934400 | -22417408 |
| ASSETS141 vs 136 start baseline | 8006434816 | -35917824 |
| ASSETS141 vs 136 end baseline | 8006201344 | -35684352 |
| ASSETS141 vs TMPIMAGE139 probe baseline | 8008417280 | -37900288 |
| ASSETS141 vs 135 start baseline | 8010637312 | -40120320 |
| ASSETS141 vs 135 end baseline | 8009953280 | -39436288 |
| ASSETS141 vs TMPIMAGE138 probe baseline | 8010579968 | -40062976 |
| ASSETS141 vs 134 start baseline | 8020021248 | -49504256 |
| ASSETS141 vs 134 end baseline | 8019476480 | -48959488 |
| ASSETS141 vs TMPIMAGE137 probe baseline | 8018886656 | -48369664 |
| ASSETS141 vs 133 start baseline | 8020430848 | -49913856 |
| ASSETS141 vs 133 end baseline | 8023175168 | -52658176 |
| ASSETS141 vs TMPIMAGE136 probe baseline | 8017780736 | -47263744 |
| ASSETS141 vs 132 start baseline | 8027291648 | -56774656 |
| ASSETS141 vs 132 end baseline | 8026382336 | -55865344 |
| ASSETS141 vs TMPIMAGE135 probe baseline | 8023052288 | -52535296 |
| ASSETS141 vs 131 start baseline | 8031948800 | -61431808 |
| ASSETS141 vs 131 end baseline | 8031686656 | -61169664 |
| ASSETS141 vs TMPIMAGE134 probe baseline | 8030666752 | -60149760 |
| ASSETS141 vs 130 start baseline | 8042201088 | -71684096 |
| ASSETS141 vs 130 end baseline | 8039444480 | -68927488 |
| ASSETS141 vs TMPIMAGE133 probe baseline | 8034557952 | -64040960 |
| ASSETS141 vs 129 start baseline | 8047902720 | -77385728 |
| ASSETS141 vs 129 end baseline | 8046788608 | -76271616 |
| ASSETS141 vs TMPIMAGE132 probe baseline | 8042741760 | -72224768 |
| ASSETS141 vs 128 start baseline | 8054505472 | -83988480 |
| ASSETS141 vs 128 end baseline | 8057540608 | -87023616 |
| ASSETS141 vs 127 start baseline | 8065097728 | -94580736 |
| ASSETS141 vs 127 end baseline | 8065060864 | -94543872 |
| ASSETS141 vs TMPIMAGE130 probe baseline | 8066498560 | -95981568 |
| ASSETS141 vs 126 start baseline | 8070307840 | -99790848 |
| ASSETS141 vs 126 end baseline | 8072560640 | -102043648 |
| ASSETS141 vs TMPIMAGE129 probe baseline | 8061521920 | -91004928 |
| ASSETS141 vs 125 start baseline | 8072224768 | -101707776 |
| ASSETS141 vs 125 end baseline | 8071442432 | -100925440 |
| ASSETS141 vs 124 start baseline | 8073437184 | -102920192 |
| ASSETS141 vs 124 end baseline | 8073355264 | -102838272 |
| ASSETS141 vs TMPIMAGE128 probe baseline | 8076046336 | -105529344 |
| ASSETS141 vs TMPIMAGE127 probe baseline | 8074383360 | -103866368 |
| ASSETS141 vs 123 start baseline | 8081547264 | -111030272 |
| ASSETS141 vs 123 end baseline | 8080502784 | -109985792 |
| ASSETS141 vs TMPIMAGE126 probe baseline | 8082350080 | -111833088 |
| ASSETS141 vs TMPIMAGE125 probe baseline | 8081694720 | -111177728 |
| ASSETS141 vs 122 start baseline | 8083636224 | -113119232 |
| ASSETS141 vs 122 end baseline | 8082812928 | -112295936 |
| ASSETS141 vs TMPIMAGE123 probe baseline | 8096612352 | -126095360 |
| ASSETS141 vs 121 start baseline | 8090972160 | -120455168 |
| ASSETS141 vs 121 end baseline | 8092643328 | -122126336 |
| ASSETS141 vs 120 start baseline | 8099696640 | -129179648 |
| ASSETS141 vs 120 end baseline | 8097738752 | -127221760 |
| ASSETS141 vs 119 start baseline | 8107913216 | -137396224 |
| ASSETS141 vs 119 end baseline | 8107454464 | -136937472 |
| ASSETS141 vs TMPIMAGE122 probe baseline | 8106909696 | -136392704 |
| ASSETS141 vs 118 start baseline | 8110493696 | -139976704 |
| ASSETS141 vs 118 end baseline | 8109654016 | -139137024 |
| ASSETS141 vs 117 start baseline | 8114003968 | -143486976 |
| ASSETS141 vs 117 end baseline | 8113778688 | -143261696 |
| ASSETS141 vs 116 start baseline | 8120250368 | -149733376 |
| ASSETS141 vs 116 end baseline | 8120197120 | -149680128 |
| ASSETS141 vs 115 start baseline | 8129691648 | -159174656 |
| ASSETS141 vs 115 end baseline | 8124850176 | -154333184 |
| ASSETS141 vs 114 start baseline | 8134885376 | -164368384 |
| ASSETS141 vs 114 end baseline | 8134713344 | -164196352 |
| ASSETS141 vs 113 start baseline | 8144498688 | -173981696 |
| ASSETS141 vs 113 end baseline | 8144228352 | -173711360 |
| ASSETS141 vs 112 start baseline | 8146513920 | -175996928 |
| ASSETS141 vs 112 end baseline | 8146345984 | -175828992 |
| ASSETS141 vs 111 start baseline | 8157057024 | -186540032 |
| ASSETS141 vs 111 end baseline | 8156082176 | -185565184 |
| ASSETS141 vs 110 start baseline | 8159399936 | -188882944 |
| ASSETS141 vs 110 end baseline | 8158867456 | -188350464 |
| ASSETS141 vs 109 start baseline | 8168980480 | -198463488 |
| ASSETS141 vs 109 end baseline | 8172650496 | -202133504 |
| ASSETS141 vs 108 start baseline | 8174690304 | -204173312 |
| ASSETS141 vs 108 end baseline | 8174174208 | -203657216 |
| ASSETS141 vs 107 start baseline | 8180285440 | -209768448 |
| ASSETS141 vs 107 end baseline | 8178036736 | -207519744 |
| ASSETS141 vs 106 start baseline | 8189480960 | -218963968 |
| ASSETS141 vs 106 end baseline | 8188452864 | -217935872 |
| ASSETS141 vs 105 start baseline | 8192868352 | -222351360 |
| ASSETS141 vs 105 end baseline | 8195878912 | -225361920 |
| ASSETS141 vs 104 start baseline | 8200982528 | -230465536 |
| ASSETS141 vs 104 end baseline | 8192176128 | -221659136 |
| ASSETS141 vs 103 start baseline | 8207802368 | -237285376 |
| ASSETS141 vs 103 end baseline | 8206319616 | -235802624 |
| ASSETS141 vs 102 start baseline | 8214323200 | -243806208 |
| ASSETS141 vs 102 end baseline | 8214110208 | -243593216 |
| ASSETS141 vs 101 start baseline | 8226762752 | -256245760 |
| ASSETS141 vs 101 end baseline | 8224411648 | -253894656 |
| ASSETS141 vs 100 start baseline | 8238333952 | -267816960 |
| ASSETS141 vs 100 end baseline | 8232910848 | -262393856 |
| ASSETS141 vs 99 start baseline | 8245518336 | -275001344 |
| ASSETS141 vs 99 end baseline | 8241876992 | -271360000 |
| ASSETS141 vs 98 start baseline | 8247971840 | -277454848 |
| ASSETS141 vs 98 end baseline | 8245596160 | -275079168 |
| ASSETS141 vs 97 start baseline | 8225357824 | -254840832 |
| ASSETS141 vs 97 end baseline | 8256729088 | -286212096 |
| ASSETS141 vs 96 start baseline | 8269012992 | -298496000 |
| ASSETS141 vs 96 end baseline | 8262897664 | -292380672 |
| ASSETS141 vs 95 start baseline | 8267870208 | -297353216 |
| ASSETS141 vs 95 end baseline | 8267149312 | -296632320 |
| ASSETS141 vs 94 start baseline | 8272089088 | -301572096 |
| ASSETS141 vs 94 end baseline | 8271847424 | -301330432 |
| ASSETS141 vs 93 start baseline | 8273739776 | -303222784 |
| ASSETS141 vs 93 end baseline | 8273690624 | -303173632 |
| ASSETS141 vs 92 start baseline | 8288169984 | -317652992 |
| ASSETS141 vs 92 end baseline | 8288092160 | -317575168 |
| ASSETS141 vs 91 start baseline | 8293601280 | -323084288 |
| ASSETS141 vs 91 end baseline | 8260710400 | -290193408 |
| ASSETS141 vs TMPIMAGE100 probe baseline | 8227926016 | -257409024 |
| ASSETS141 vs TMPIMAGE102 probe baseline | 8211337216 | -240820224 |
| ASSETS141 vs TMPIMAGE107 probe baseline | 8185745408 | -215228416 |
| Build gate | 7441920000 | 528596992 margin now |

Gate verdict: live free 7970516992 B ≥ 7441920000 B build gate — PASS, margin +528596992 B. Vs ASSETS140 start 7972077568: -1560576 B (margin +530157568 at its start); vs ASSETS140 end 7971864576: -1347584 B (margin +529944576 at its end, the ~529MB declining-series point); vs TMPIMAGE143 probe 7971840000: -1323008 B (margin +529920000); vs STATUS117 start 7981473792: -10956800 B (margin +539553792); vs STATUS117 end 7981416448: -10899456 B (margin +539496448).

All baselines: 140 start margin +530157568; 140 end margin +529944576; TMPIMAGE143 probe margin +529920000; 139 start margin +538951680; 139 end margin +542367744; TMPIMAGE142 probe margin +537341952; STATUS117 start margin +539553792; STATUS117 end margin +539496448; 138 start margin +546660352; 138 end margin +546537472; TMPIMAGE141 probe margin +548675584; 137 start margin +560230400; 137 end margin +559288320; TMPIMAGE140 probe margin +551014400; 136 start margin +564514816; 136 end margin +564281344; TMPIMAGE139 probe margin +566497280; 135 start margin +568717312; 135 end margin +568033280; TMPIMAGE138 probe margin +568659968; 134 start margin +578101248; 134 end margin +577556480; TMPIMAGE137 probe margin +576966656; 133 start margin +578510848; 133 end margin +581255168; TMPIMAGE136 probe margin +575860736; 132 start margin +585371648; 132 end margin +584462336; TMPIMAGE135 probe margin +581132288; 131 start margin +590028800; 131 end margin +589766656; TMPIMAGE134 probe margin +588746752; 130 start margin +600281088; 130 end margin +597524480; TMPIMAGE133 probe margin +592637952; 129 start margin +605982720; 129 end margin +604868608; TMPIMAGE132 probe margin +600821760; 128 start margin +612585472; 128 end margin +615620608; 127 start margin +623177728; 127 end margin +623140864; TMPIMAGE130 probe margin +624578560; 126 start margin +628387840; 126 end margin +630640640; TMPIMAGE129 probe margin +619601920; 125 start margin +630304768; 125 end margin +629522432; 124 start margin +631517184; 124 end margin +631435264; TMPIMAGE128 probe margin +634126336; TMPIMAGE127 probe margin +632463360; 123 start margin +639627264; 123 end margin +638582784; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 122 start margin +641716224; 122 end margin +640892928; TMPIMAGE123 probe margin +654692352; 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408; this lane start margin +528596992; this lane end margin +526938112.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots.

Start→end within lane: 7970516992 -> 7968858112 -1658880 B, still PASS margin +526938112 B end. DF volatile, re-measure live before any build.

Not growth evidence: ASSETS140 showed 7972077568->7971864576 dip; ASSETS139 showed 7980871680->7984287744 rebound; ASSETS138 showed 7988580352->7988457472 dip — single snapshots not growth evidence, use series.

Margin ~529MB declining series carried (ASSETS140 start +530157568, ASSETS140 end +529944576, TMPIMAGE143 probe +529920000, STATUS117 start +539553792); this lane ~528596992 B start / ~526938112 B end, watch gate. Note end dip -1658880 B within lane, volatility dominates single points.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets141-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.

- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS140 (no hash this lane, listdir+stat only).

- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane (boot12 stat token).

- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS140 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS140 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE143/STATUS118/ASSETS140 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot (exact, `logs/phase-assets141-snapshot.log`): `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb — symlink only: `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE143. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets141-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS140 du 356787644 B: 0 B unchanged (mu du token 356787644). No du taken on the 8f10084c symlink (target is the same tree; dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical): all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE143, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged. Depth1 sums below are immediate regular files only — NOT the deep-tree du sizes (1366644356 B conditional total carried from TMPIMAGE102/ASSETS140, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity, ASSETS104-TMPIMAGE143 series): 14.007, 14.010, 14.011, 14.039, 14.040, 14.043, 14.044, 14.061, 14.065, 14.066, 14.069, 14.070, 14.087, 14.091, 14.098, 14.102, 14.106, 14.110, 14.116, 14.120, 14.14, 14.141, 14.144, 14.162, 14.166, 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.511, 15.512, 15.543, 15.544, 15.566, 15.569, 15.570, 15.591, 15.602, 15.610, 15.620, 15.64, 15.644, 15.645, 15.667, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495, 14.009, 15.513, 14.012, 13.979, 15.483, 13.983, 13.977, 15.482, 13.981, 13.976, 15.481, 13.980, 13.947, 15.451, 13.951, 13.946, 15.45, 13.949, 13.941, 15.445, 13.945, 13.917, 15.422, 13.921, 15.421, 13.908, 15.412, 13.912, 13.890, 15.394, 13.894, 13.889, 15.393, 13.893, 13.883, 15.387, 13.887, 13.860, 15.364, 13.864, 13.859, 15.363, 13.863, 13.857, 15.361, 13.861, 13.826, 15.330, 13.829, 13.825, 15.329, 13.812, 15.316, 13.816, 13.799, 15.303, 13.803, 13.798, 15.302, 13.802, 13.773, 15.278, 13.777, 13.770, 15.275, 13.774;
at TMPIMAGE143 probe 13.812/15.316/13.816h remaining;
at ASSETS140 start 13.799/15.303/13.803h remaining;
at ASSETS140 end 13.798/15.302/13.802h remaining;
at this lane start 13.773/15.278/13.777h remaining;
at this lane end 13.770/15.275/13.774h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE143 sibling (this lane — present start+end):
`TMPIMAGE143-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS118-AUDIT.md` sibling ABSENT at start+end snapshots this lane.
`ASSETS140-AUDIT.md` sibling PRESENT at start+end snapshots this lane.

`TMPIMAGE143-AUDIT.md` PRESENT at start+end snapshots (19692 B)
`TMPIMAGE142-AUDIT.md` PRESENT at start+end snapshots (21643 B)
`TMPIMAGE141-AUDIT.md` PRESENT at start+end snapshots (21021 B)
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
`STATUS118-AUDIT.md` ABSENT at start+end snapshots
`STATUS117-AUDIT.md` PRESENT at start+end snapshots (49481 B)
`STATUS116-AUDIT.md` PRESENT at start+end snapshots (47664 B)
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
`ASSETS140-AUDIT.md` PRESENT at start+end snapshots (48248 B)
`ASSETS139-AUDIT.md` PRESENT at start+end snapshots (47450 B)
`ASSETS138-AUDIT.md` PRESENT at start+end snapshots (46511 B)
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
`PUSH217-AUDIT.md` ABSENT at start+end snapshots
`PUSH216-AUDIT.md` ABSENT at start+end snapshots
`PUSH215-AUDIT.md` ABSENT at start+end snapshots
`PUSH214-AUDIT.md` ABSENT at start+end snapshots
`PUSH213-AUDIT.md` ABSENT at start+end snapshots
`PUSH212-AUDIT.md` ABSENT at start+end snapshots
`PUSH211-AUDIT.md` ABSENT at start+end snapshots
`PUSH210-AUDIT.md` ABSENT at start+end snapshots
`PUSH209-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (4480 B at end)
`PUSH208-AUDIT.md` PRESENT at start+end snapshots (4556 B)
`PUSH207-AUDIT.md` PRESENT at start+end snapshots (4392 B)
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
`HEALTH151-AUDIT.md` ABSENT at start+end snapshots
`HEALTH150-AUDIT.md` ABSENT at start+end snapshots
`HEALTH149-AUDIT.md` ABSENT at start+end snapshots
`HEALTH148-AUDIT.md` ABSENT at start+end snapshots
`HEALTH147-AUDIT.md` ABSENT at start+end snapshots
`HEALTH146-AUDIT.md` ABSENT at start+end snapshots
`HEALTH145-AUDIT.md` PRESENT at start+end snapshots (16955 B)
`HEALTH144-AUDIT.md` PRESENT at start+end snapshots (16006 B)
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
`RELEASE120-AUDIT.md` ABSENT at start+end snapshots
`RELEASE119-AUDIT.md` PRESENT at start+end snapshots (27975 B)
`RELEASE118-AUDIT.md` PRESENT at start+end snapshots (26208 B)
`RELEASE117-AUDIT.md` PRESENT at start+end snapshots (27918 B)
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

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD fba9b95d per brief/ASSETS140 (`fba9b95da71113e90fa38c6813ecdde2b51949cd`) (PUSH209 may land) — live HEAD at start snapshot a978ebad, unchanged at end snapshot a978ebad: PUSH208 record landed, HEAD advanced fba9b95d -> a978ebad:
  parent fba9b95da71113e90fa38c6813ecdde2b51949cd token fba9b95d, grandparent ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 token ee6509f2.
  Briefed token fba9b95d is now parent (HEAD advanced since ASSETS140 snapshot fba9b95d via PUSH208 record landed, PUSH207 bundle subject below; PUSH209 may land next);
  `PUSH208-AUDIT.md` PRESENT at start+end snapshots and HEAD a978ebad subject `work: push208 record, status115, release109, health135, assets122, tmpimage110`;
  parent fba9b95d subject is `work: push207 record, status114, release108, health134, assets121, tmpimage109`.
  `PUSH209-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (4480 B at end) — its record commit not yet HEAD at end snapshot.
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets141-snapshot.log`): HEAD_SHORT a978eba, token a978ebad, token a978eba, token fba9b95d, token fba9b95, HEAD_FULL `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`, parent `fba9b95da71113e90fa38c6813ecdde2b51949cd` (token fba9b95d, short fba9b95), grandparent `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (token ee6509f2, short ee6509f), subject `work: push208 record, status115, release109, health135, assets122, tmpimage110`. Parent subject `work: push207 record, status114, release108, health134, assets121, tmpimage109`.
  Ancestor 19 (snapshot window, git log HEAD~19 read-only): `010b8177d0ba24b3c1a23accaa5e1540a7774f51` token 010b8177 short 010b817 subject `work: push189 record, status96, release90, health116, assets103, tmpimage91`.
  Ancestor 20 (beyond snapshot 0-19 window, carried from ASSETS140 snapshot): `734e6ab1271e2e0bb0a49171027612666fdbaa8d` token 734e6ab1 short 734e6ab subject `work: push188 record, status95, release89, health115, assets102, tmpimage90`.
- Recorded end snapshot (`logs/phase-assets141-snapshot-end.log`): HEAD_SHORT a978eba, token a978ebad, token a978eba, token fba9b95d, HEAD_FULL `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`, parent `fba9b95da71113e90fa38c6813ecdde2b51949cd` (token fba9b95d), grandparent `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (token ee6509f2), subject `work: push208 record, status115, release109, health135, assets122, tmpimage110`. HEAD UNCHANGED between start and end snapshots (a978ebad at both; PUSH209 may land):

- HEAD actual: a978ebad at start snapshot and a978ebad at end snapshot — start full a978ebad7b1bcfffa6ca84c35cf84f5949951e99 verified above; end full a978ebad7b1bcfffa6ca84c35cf84f5949951e99 verified above; briefed token fba9b95d equals parent (PUSH207 bundle commit is parent fba9b95d, PUSH208 record commit a978ebad is HEAD, PUSH209 bundle not yet HEAD); tokens a978ebad7b1bcfffa6ca84c35cf84f5949951e99, a978ebad, a978eba, fba9b95da71113e90fa38c6813ecdde2b51949cd, fba9b95d, fba9b95, ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, ee6509f2, ee6509f, 8418d2bc6359b623c503d46559228c1565f6ea1f, 8418d2bc, 8418d2b, 455ac0a32fe78e7f2d379f28f5c4575b286f9230, 455ac0a3, 455ac0a, ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e carried;

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH209 bundle lands after end snapshot it will show there.

- PUSH209 may land note: PUSH208 record landed this lane (HEAD a978ebad), PUSH209 may land next; `PUSH208-AUDIT.md` PRESENT at start+end snapshots, `PUSH209-AUDIT.md` ABSENT at start snapshot PRESENT at end snapshot (4480 B at end). PUSH209 record commit not yet HEAD at end snapshot (HEAD now a978ebad); PUSH207 bundle is parent fba9b95d (HEAD a978ebad is PUSH208 record substrate), PUSH209 audit present at end and its bundle may advance HEAD beyond a978ebad. Live HEAD is printed snapshot-only by the harness, not hard-asserted (volatile under concurrent push lanes). Tokens carried above (a978ebad, fba9b95d, ee6509f2, 8418d2bc and ancestor chain + full forms).

PUSH217 may land note carried for continuity (focus this lane).
PUSH216 may land note carried for continuity (focus this lane).
PUSH215 may land note carried for continuity (focus this lane).
PUSH214 may land note carried for continuity (focus this lane).
PUSH213 may land note carried for continuity (focus this lane).
PUSH212 may land note carried for continuity (focus this lane).
PUSH211 may land note carried for continuity (focus this lane).
PUSH210 may land note carried for continuity (focus this lane).
PUSH209 may land note carried for continuity (focus this lane).
PUSH208 may land note carried for continuity (focus this lane).
PUSH207 may land note carried for continuity.
PUSH206 may land note carried for continuity.
PUSH205 may land note carried for continuity.
PUSH204 may land note carried for continuity.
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

## Harness / seed / cleanup

`scripts/test-assets141.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7970516992`, ASSETS140 start 7972077568 delta -1560576 + arithmetic 7970516992-7972077568=-1560576, ASSETS140 end 7971864576 delta -1347584 + arithmetic 7970516992-7971864576=-1347584, TMPIMAGE143 probe 7971840000 delta -1323008 + arithmetic 7970516992-7971840000=-1323008, STATUS117 start 7981473792 delta -10956800 + arithmetic 7970516992-7981473792=-10956800, STATUS117 end 7981416448 delta -10899456 + arithmetic 7970516992-7981416448=-10899456, gate 7441920000 + margin 528596992 + arithmetic 7970516992-7441920000=528596992 + PASS, end DF 7968858112 delta -1658880 + arithmetic 7968858112-7970516992=-1658880 + end margin 526938112 + arithmetic 7968858112-7441920000=526938112, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, a978ebad7b1bcfffa6ca84c35cf84f5949951e99 full HEAD token + a978ebad token + a978eba token + fba9b95d token + fba9b95 token + ee6509f2 token + ee6509f token + 8418d2bc token + 8418d2b token + fba9b95da71113e90fa38c6813ecdde2b51949cd full parent/fba9b95d token, PUSH217 may land + ... + PUSH184 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0 tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets141-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets141/seed-audit.md`, df token flipped `DF_FREE 7970516992`->`DF_FREE 7970516993`, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets141-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets141-harness-postclean.log`), seed FAIL (`logs/phase-assets141-seed-postclean.log`), scratch absent verified (`logs/phase-assets141-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets141.py`, `logs/phase-assets141-*.log`.
