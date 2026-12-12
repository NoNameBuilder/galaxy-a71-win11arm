# ASSETS130 audit — disk + out/ assets snapshot #130 (report only)

Lane ASSETS130. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets130/` (removed at end, verified absent).
Logs: `logs/phase-assets130-*.log`. Harness: `scripts/test-assets130.py`.

Sources read: `ASSETS129-AUDIT.md` (DF 8047902720->8046788608,
HEAD snapshot 72398650, full `7239865004e928306c729bdf495ce47e1eb37e12`),
`TMPIMAGE132-AUDIT.md` sibling snapshot-or-absent (PRESENT 21852 B at
start+end snapshots this lane; probe DF_FREE_LIVE 8042741760 at
2026-12-12T06:19:39+02:00; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00,
specifically fd10 2026-12-12T20:26:37+02:00, drivers2
2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00, conditional
1366644356 B carried unchanged via TMPIMAGE132/TMPIMAGE131/TMPIMAGE102),
`STATUS110-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; `STATUS109-AUDIT.md` PRESENT 46411 B).
`ASSETS129-AUDIT.md` read for carry (DF start
8047902720 end 8046788608, HEAD 72398650 at its snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets130-snapshot.log`, rc0, scratch
`tmp/phase-assets130/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets130-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets130-snapshot-end.log`, rc0; diff vs start
snapshot = SNAPSHOT_TIME + DF_FREE + HEALTH137 size 26289->26523 only).
No recursive walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate entries
only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:20:15.050601+02:00 start,
2026-12-12T06:20:45.582169+02:00 end (snapshot logs).

Health137 churn note: `HEALTH137-AUDIT.md` PRESENT at start snapshot
(26289 B), PRESENT at end snapshot (26523 B) — size grew between start
and end snapshots this lane (concurrent lane); all other siblings
identical presence start vs end.

## 1. Disk free — now vs ASSETS129/ASSETS128; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets130-snapshot.log`):
DF_FREE 8042201088

Arithmetic: 8042201088-7441920000=600281088
Arithmetic: 8039444480-8042201088=-2756608
Arithmetic: 8039444480-7441920000=597524480
Arithmetic: 8042201088-8047902720=-5701632
Arithmetic: 8042201088-8046788608=-4587520
Arithmetic: 8042201088-8042741760=-540672
Arithmetic: 8042201088-8054505472=-12304384
Arithmetic: 8042201088-8057540608=-15339520
Arithmetic: 8042201088-8065097728=-22896640
Arithmetic: 8042201088-8065060864=-22859776
Arithmetic: 8042201088-8066498560=-24297472
Arithmetic: 8042201088-8070307840=-28106752
Arithmetic: 8042201088-8072560640=-30359552
Arithmetic: 8042201088-8061521920=-19320832
Arithmetic: 8042201088-8072224768=-30023680
Arithmetic: 8042201088-8071442432=-29241344
Arithmetic: 8042201088-8073437184=-31236096
Arithmetic: 8042201088-8073355264=-31154176
Arithmetic: 8042201088-8076046336=-33845248
Arithmetic: 8042201088-8074383360=-32182272
Arithmetic: 8042201088-8081547264=-39346176
Arithmetic: 8042201088-8080502784=-38301696
Arithmetic: 8042201088-8082350080=-40148992
Arithmetic: 8042201088-8081694720=-39493632
Arithmetic: 8042201088-8083636224=-41435136
Arithmetic: 8042201088-8082812928=-40611840
Arithmetic: 8042201088-8090972160=-48771072
Arithmetic: 8042201088-8092643328=-50442240
Arithmetic: 8042201088-8099696640=-57495552
Arithmetic: 8042201088-8097738752=-55537664
Arithmetic: 8042201088-8096612352=-54411264
Arithmetic: 8042201088-8107913216=-65712128
Arithmetic: 8042201088-8107454464=-65253376
Arithmetic: 8042201088-8106909696=-64708608
Arithmetic: 8042201088-8110493696=-68292608
Arithmetic: 8042201088-8109654016=-67452928
Arithmetic: 8042201088-8114003968=-71802880
Arithmetic: 8042201088-8113778688=-71577600
Arithmetic: 8042201088-8120250368=-78049280
Arithmetic: 8042201088-8120197120=-77996032
Arithmetic: 8042201088-8129691648=-87490560
Arithmetic: 8042201088-8124850176=-82649088
Arithmetic: 8042201088-8134885376=-92684288
Arithmetic: 8042201088-8134713344=-92512256
Arithmetic: 8042201088-8144498688=-102297600
Arithmetic: 8042201088-8144228352=-102027264
Arithmetic: 8042201088-8146513920=-104312832
Arithmetic: 8042201088-8146345984=-104144896
Arithmetic: 8042201088-8157057024=-114855936
Arithmetic: 8042201088-8156082176=-113881088
Arithmetic: 8042201088-8159399936=-117198848
Arithmetic: 8042201088-8158867456=-116666368
Arithmetic: 8042201088-8168980480=-126779392
Arithmetic: 8042201088-8172650496=-130449408
Arithmetic: 8042201088-8174690304=-132489216
Arithmetic: 8042201088-8174174208=-131973120
Arithmetic: 8042201088-8180285440=-138084352
Arithmetic: 8042201088-8178036736=-135835648
Arithmetic: 8042201088-8189480960=-147279872
Arithmetic: 8042201088-8188452864=-146251776
Arithmetic: 8042201088-8192868352=-150667264
Arithmetic: 8042201088-8195878912=-153677824
Arithmetic: 8042201088-8200982528=-158781440
Arithmetic: 8042201088-8192176128=-149975040
Arithmetic: 8042201088-8207802368=-165601280
Arithmetic: 8042201088-8206319616=-164118528
Arithmetic: 8042201088-8214323200=-172122112
Arithmetic: 8042201088-8214110208=-171909120
Arithmetic: 8042201088-8226762752=-184561664
Arithmetic: 8042201088-8224411648=-182210560
Arithmetic: 8042201088-8238333952=-196132864
Arithmetic: 8042201088-8232910848=-190709760
Arithmetic: 8042201088-8245518336=-203317248
Arithmetic: 8042201088-8241876992=-199675904
Arithmetic: 8042201088-8247971840=-205770752
Arithmetic: 8042201088-8245596160=-203395072
Arithmetic: 8042201088-8225357824=-183156736
Arithmetic: 8042201088-8256729088=-214528000
Arithmetic: 8042201088-8269012992=-226811904
Arithmetic: 8042201088-8262897664=-220696576
Arithmetic: 8042201088-8267870208=-225669120
Arithmetic: 8042201088-8267149312=-224948224
Arithmetic: 8042201088-8272089088=-229888000
Arithmetic: 8042201088-8271847424=-229646336
Arithmetic: 8042201088-8273739776=-231538688
Arithmetic: 8042201088-8273690624=-231489536
Arithmetic: 8042201088-8288169984=-245968896
Arithmetic: 8042201088-8288092160=-245891072
Arithmetic: 8042201088-8293601280=-251400192
Arithmetic: 8042201088-8260710400=-218509312
Arithmetic: 8042201088-8227926016=-185724928
Arithmetic: 8042201088-8211337216=-169136128
Arithmetic: 8042201088-8185745408=-143544320
Arithmetic: 8039444480-8047902720=-8458240
Arithmetic: 8039444480-8046788608=-7344128
Arithmetic: 8039444480-8042741760=-3297280
Arithmetic: 8039444480-8054505472=-15060992
Arithmetic: 8039444480-8057540608=-18096128
Arithmetic: 356787644-356787644=0

| ASSETS130 now (start snapshot) | 8042201088 | — |
| ASSETS130 end snapshot | 8039444480 | -2756608 |
| ASSETS130 vs 129 start baseline | 8047902720 | -5701632 |
| ASSETS130 vs 129 end baseline | 8046788608 | -4587520 |
| ASSETS130 vs TMPIMAGE132 probe baseline | 8042741760 | -540672 |
| ASSETS130 vs 128 start baseline | 8054505472 | -12304384 |
| ASSETS130 vs 128 end baseline | 8057540608 | -15339520 |
| ASSETS130 vs 127 start baseline | 8065097728 | -22896640 |
| ASSETS130 vs 127 end baseline | 8065060864 | -22859776 |
| ASSETS130 vs TMPIMAGE130 probe baseline | 8066498560 | -24297472 |
| ASSETS130 vs 126 start baseline | 8070307840 | -28106752 |
| ASSETS130 vs 126 end baseline | 8072560640 | -30359552 |
| ASSETS130 vs TMPIMAGE129 probe baseline | 8061521920 | -19320832 |
| ASSETS130 vs 125 start baseline | 8072224768 | -30023680 |
| ASSETS130 vs 125 end baseline | 8071442432 | -29241344 |
| ASSETS130 vs 124 start baseline | 8073437184 | -31236096 |
| ASSETS130 vs 124 end baseline | 8073355264 | -31154176 |
| ASSETS130 vs TMPIMAGE128 probe baseline | 8076046336 | -33845248 |
| ASSETS130 vs TMPIMAGE127 probe baseline | 8074383360 | -32182272 |
| ASSETS130 vs 123 start baseline | 8081547264 | -39346176 |
| ASSETS130 vs 123 end baseline | 8080502784 | -38301696 |
| ASSETS130 vs TMPIMAGE126 probe baseline | 8082350080 | -40148992 |
| ASSETS130 vs TMPIMAGE125 probe baseline | 8081694720 | -39493632 |
| ASSETS130 vs 122 start baseline | 8083636224 | -41435136 |
| ASSETS130 vs 122 end baseline | 8082812928 | -40611840 |
| ASSETS130 vs 121 start baseline | 8090972160 | -48771072 |
| ASSETS130 vs 121 end baseline | 8092643328 | -50442240 |
| ASSETS130 vs 120 start baseline | 8099696640 | -57495552 |
| ASSETS130 vs 120 end baseline | 8097738752 | -55537664 |
| ASSETS130 vs TMPIMAGE123 probe baseline | 8096612352 | -54411264 |
| ASSETS130 vs 119 start baseline | 8107913216 | -65712128 |
| ASSETS130 vs 119 end baseline | 8107454464 | -65253376 |
| ASSETS130 vs TMPIMAGE122 probe baseline | 8106909696 | -64708608 |
| ASSETS130 vs 118 start baseline | 8110493696 | -68292608 |
| ASSETS130 vs 118 end baseline | 8109654016 | -67452928 |
| ASSETS130 vs 117 start baseline | 8114003968 | -71802880 |
| ASSETS130 vs 117 end baseline | 8113778688 | -71577600 |
| ASSETS130 vs 116 start baseline | 8120250368 | -78049280 |
| ASSETS130 vs 116 end baseline | 8120197120 | -77996032 |
| ASSETS130 vs 115 start baseline | 8129691648 | -87490560 |
| ASSETS130 vs 115 end baseline | 8124850176 | -82649088 |
| ASSETS130 vs 114 start baseline | 8134885376 | -92684288 |
| ASSETS130 vs 114 end baseline | 8134713344 | -92512256 |
| ASSETS130 vs 113 start baseline | 8144498688 | -102297600 |
| ASSETS130 vs 113 end baseline | 8144228352 | -102027264 |
| ASSETS130 vs 112 start baseline | 8146513920 | -104312832 |
| ASSETS130 vs 112 end baseline | 8146345984 | -104144896 |
| ASSETS130 vs 111 start baseline | 8157057024 | -114855936 |
| ASSETS130 vs 111 end baseline | 8156082176 | -113881088 |
| ASSETS130 vs 110 start baseline | 8159399936 | -117198848 |
| ASSETS130 vs 110 end baseline | 8158867456 | -116666368 |
| ASSETS130 vs 109 start baseline | 8168980480 | -126779392 |
| ASSETS130 vs 109 end baseline | 8172650496 | -130449408 |
| ASSETS130 vs 108 start baseline | 8174690304 | -132489216 |
| ASSETS130 vs 108 end baseline | 8174174208 | -131973120 |
| ASSETS130 vs 107 start baseline | 8180285440 | -138084352 |
| ASSETS130 vs 107 end baseline | 8178036736 | -135835648 |
| ASSETS130 vs 106 start baseline | 8189480960 | -147279872 |
| ASSETS130 vs 106 end baseline | 8188452864 | -146251776 |
| ASSETS130 vs 105 start baseline | 8192868352 | -150667264 |
| ASSETS130 vs 105 end baseline | 8195878912 | -153677824 |
| ASSETS130 vs 104 start baseline | 8200982528 | -158781440 |
| ASSETS130 vs 104 end baseline | 8192176128 | -149975040 |
| ASSETS130 vs 103 start baseline | 8207802368 | -165601280 |
| ASSETS130 vs 103 end baseline | 8206319616 | -164118528 |
| ASSETS130 vs 102 start baseline | 8214323200 | -172122112 |
| ASSETS130 vs 102 end baseline | 8214110208 | -171909120 |
| ASSETS130 vs 101 start baseline | 8226762752 | -184561664 |
| ASSETS130 vs 101 end baseline | 8224411648 | -182210560 |
| ASSETS130 vs 100 start baseline | 8238333952 | -196132864 |
| ASSETS130 vs 100 end baseline | 8232910848 | -190709760 |
| ASSETS130 vs 99 start baseline | 8245518336 | -203317248 |
| ASSETS130 vs 99 end baseline | 8241876992 | -199675904 |
| ASSETS130 vs 98 start baseline | 8247971840 | -205770752 |
| ASSETS130 vs 98 end baseline | 8245596160 | -203395072 |
| ASSETS130 vs 97 start baseline | 8225357824 | -183156736 |
| ASSETS130 vs 97 end baseline | 8256729088 | -214528000 |
| ASSETS130 vs 96 start baseline | 8269012992 | -226811904 |
| ASSETS130 vs 96 end baseline | 8262897664 | -220696576 |
| ASSETS130 vs 95 start baseline | 8267870208 | -225669120 |
| ASSETS130 vs 95 end baseline | 8267149312 | -224948224 |
| ASSETS130 vs 94 start baseline | 8272089088 | -229888000 |
| ASSETS130 vs 94 end baseline | 8271847424 | -229646336 |
| ASSETS130 vs 93 start baseline | 8273739776 | -231538688 |
| ASSETS130 vs 93 end baseline | 8273690624 | -231489536 |
| ASSETS130 vs 92 start baseline | 8288169984 | -245968896 |
| ASSETS130 vs 92 end baseline | 8288092160 | -245891072 |
| ASSETS130 vs 91 start baseline | 8293601280 | -251400192 |
| ASSETS130 vs 91 end baseline | 8260710400 | -218509312 |
| ASSETS130 vs TMPIMAGE100 probe baseline | 8227926016 | -185724928 |
| ASSETS130 vs TMPIMAGE102 probe baseline | 8211337216 | -169136128 |
| ASSETS130 vs TMPIMAGE107 probe baseline | 8185745408 | -143544320 |
| Build gate | 7441920000 | 600281088 margin now |

Gate verdict: live free 8042201088 B ≥ 7441920000 B build gate — PASS,
margin +600281088 B. Vs ASSETS129 start 8047902720:
-5701632 B (margin +605982720 at its start); vs ASSETS129 end
8046788608: -4587520 B (margin +604868608 at its end);
vs TMPIMAGE132 probe 8042741760: -540672 B (margin +600821760);
vs ASSETS128 start (snapshot log) 8054505472: -12304384 B (margin +612585472).

All baselines: 129 start margin +605982720; 129 end margin +604868608; TMPIMAGE132 probe margin +600821760; 128 start margin +612585472; 128 end margin +615620608; 127 start margin +623177728; 127 end margin +623140864; TMPIMAGE130 probe margin +624578560; 126 start margin +628387840; 126 end margin +630640640; TMPIMAGE129 probe margin +619601920; 125 start margin +630304768; 125 end margin +629522432; 124 start margin +631517184; 124 end margin +631435264; TMPIMAGE128 probe margin +634126336; TMPIMAGE127 probe margin +632463360; 123 start margin +639627264; 123 end margin +638582784; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 122 start margin +641716224; 122 end margin +640892928; 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; TMPIMAGE123 probe margin +654692352; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408; this lane start margin +600281088; this lane end margin +597524480.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8042201088 -> 8039444480 -2756608 B, still PASS
margin +597524480 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS126 showed 8070307840->8072560640 rebound;
ASSETS129 showed 8047902720->8046788608 —
single snapshots not growth evidence, use series.
Margin ~604MB declining series carried (ASSETS129 start +605982720,
ASSETS129 end +604868608, TMPIMAGE132 probe +600821760); this lane ~600281088 B start / ~597524480 B end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets130-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS129 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS129 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS129 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE132/STATUS110/ASSETS129 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot (exact, `logs/phase-assets130-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE132. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets130-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS129 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE132,
now still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS129, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity, ASSETS104-TMPIMAGE132 series): 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495
at TMPIMAGE132 probe 14.116/15.620/14.120h remaining (TMPIMAGE132 probe 14.116/15.620/14.120);
at TMPIMAGE131 probe 14.162/15.667/14.166h remaining;
at ASSETS129 start 14.141/15.645/14.144h remaining;
at ASSETS129 end 14.14/15.644/14.144h remaining;
at this lane start 14.106/15.610/14.110h remaining;
at this lane end 14.098/15.602/14.102h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE132 sibling (this lane — present start+end):
`TMPIMAGE132-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS110-AUDIT.md` sibling ABSENT at start+end snapshots this lane.
`ASSETS129-AUDIT.md` sibling PRESENT at start+end snapshots this lane.

`TMPIMAGE132-AUDIT.md` PRESENT at start+end snapshots (21852 B).
`TMPIMAGE131-AUDIT.md` PRESENT at start+end snapshots (21927 B).
`TMPIMAGE130-AUDIT.md` PRESENT at start+end snapshots (21382 B).
`TMPIMAGE129-AUDIT.md` PRESENT at start+end snapshots (21004 B).
`TMPIMAGE128-AUDIT.md` PRESENT at start+end snapshots (20853 B).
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
`STATUS110-AUDIT.md` ABSENT at start+end snapshots.
`STATUS109-AUDIT.md` PRESENT at start+end snapshots (46411 B).
`STATUS108-AUDIT.md` PRESENT at start+end snapshots (43976 B).
`STATUS107-AUDIT.md` PRESENT at start+end snapshots (47117 B).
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
`ASSETS129-AUDIT.md` PRESENT at start+end snapshots (38396 B).
`ASSETS128-AUDIT.md` PRESENT at start+end snapshots (38347 B).
`ASSETS127-AUDIT.md` PRESENT at start+end snapshots (36431 B).
`ASSETS126-AUDIT.md` PRESENT at start+end snapshots (36114 B).
`ASSETS125-AUDIT.md` PRESENT at start+end snapshots (39710 B).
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
`PUSH207-AUDIT.md` ABSENT at start+end snapshots.
`PUSH206-AUDIT.md` ABSENT at start+end snapshots.
`PUSH205-AUDIT.md` ABSENT at start+end snapshots.
`PUSH204-AUDIT.md` ABSENT at start+end snapshots.
`PUSH203-AUDIT.md` ABSENT at start+end snapshots.
`PUSH202-AUDIT.md` ABSENT at start+end snapshots.
`PUSH201-AUDIT.md` PRESENT at start+end snapshots (4677 B).
`PUSH200-AUDIT.md` PRESENT at start+end snapshots (4605 B).
`PUSH199-AUDIT.md` PRESENT at start+end snapshots (4541 B).
`PUSH198-AUDIT.md` PRESENT at start+end snapshots (4367 B).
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
`PUSH185-AUDIT.md` PRESENT at start+end snapshots (4280 B).
`PUSH184-AUDIT.md` PRESENT at start+end snapshots (4131 B).
`HEALTH142-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH141-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH140-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH139-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH138-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH137-AUDIT.md` PRESENT at start+end snapshots (26289 B start, 26523 B end).
`HEALTH136-AUDIT.md` PRESENT at start+end snapshots (24142 B).
`HEALTH135-AUDIT.md` PRESENT at start+end snapshots (23193 B).
`HEALTH134-AUDIT.md` PRESENT at start+end snapshots (24112 B).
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
`RELEASE111-AUDIT.md` ABSENT at start+end snapshots.
`RELEASE110-AUDIT.md` ABSENT at start+end snapshots.
`RELEASE109-AUDIT.md` PRESENT at start+end snapshots (27745 B).
`RELEASE108-AUDIT.md` PRESENT at start+end snapshots (27718 B).
`RELEASE107-AUDIT.md` PRESENT at start+end snapshots (26744 B).
`RELEASE106-AUDIT.md` PRESENT at start+end snapshots (27701 B).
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

- Lane-start briefed token: HEAD 72398650 per ASSETS129 (`7239865004e928306c729bdf495ce47e1eb37e12`) (PUSH201 may land) — live HEAD at start snapshot 6231dd3d, unchanged at end snapshot 6231dd3d:
  parent 7239865004e928306c729bdf495ce47e1eb37e12 token 72398650, grandparent
  96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 token 96d31c0a.
  Briefed token 72398650 matches parent this lane (HEAD advanced past briefed token: PUSH200 bundle landed as HEAD 6231dd3d, PUSH201 may land next);
  `PUSH201-AUDIT.md` PRESENT at start+end snapshots and HEAD 6231dd3d subject
  `work: push200 record, status107, release101, health127, assets114, tmpimage102`;
  parent 72398650 subject is `work: push199 record, status106, release100, health126, assets113, tmpimage101`.
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets130-snapshot.log`):
  HEAD_SHORT 6231dd3, token 6231dd3d, token 6231dd3, HEAD_FULL
  `6231dd3d31c28a9bc84118d822d6ab51a1738b3c`,
  parent `7239865004e928306c729bdf495ce47e1eb37e12` (token 72398650, short 7239865),
  grandparent `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (token 96d31c0a, short 96d31c0),
  subject `work: push200 record, status107, release101, health127, assets114, tmpimage102`.
  Parent subject `work: push199 record, status106, release100, health126, assets113, tmpimage101`.
  Ancestor 17 (beyond snapshot 0-16 window, git log HEAD~17 read-only):
  `f126b665e9719c4106ae0d35727b0cf772b92724` token f126b665 short f126b66 subject `work: push183 record, status90, release84, health110, assets97, tmpimage85`.
  Ancestor 19: `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` token c10d4bc4 short c10d4bc subject `work: push181 record, status88, release82, health108, assets95, tmpimage83`.

- Recorded end snapshot (`logs/phase-assets130-snapshot-end.log`):
  HEAD_SHORT 6231dd3, token 6231dd3d, token 6231dd3, HEAD_FULL
  `6231dd3d31c28a9bc84118d822d6ab51a1738b3c`,
  parent `7239865004e928306c729bdf495ce47e1eb37e12` (token 72398650),
  grandparent `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (token 96d31c0a),
  subject `work: push200 record, status107, release101, health127, assets114, tmpimage102`.
  HEAD UNCHANGED between start and end snapshots (6231dd3d at both; PUSH201 may land):

- HEAD actual: 6231dd3d at start snapshot and 6231dd3d at end snapshot —
  start full 6231dd3d31c28a9bc84118d822d6ab51a1738b3c verified above;
  end full 6231dd3d31c28a9bc84118d822d6ab51a1738b3c verified above;
  briefed token 72398650 equals parent (PUSH200 bundle commit is HEAD 6231dd3d, PUSH201 bundle not yet HEAD);
  tokens 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e, f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66, 81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef, c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc carried;

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness
  (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes);
  if PUSH201 bundle lands after end snapshot it will show there.

- PUSH201 may land note: PUSH201 may land note carried for continuity (focus this lane);
  `PUSH201-AUDIT.md` PRESENT at start+end snapshots.
  PUSH201 record commit not yet HEAD at end snapshot (PUSH201 may land note, HEAD now 6231dd3d);
  PUSH201 audit PRESENT at snapshots and PUSH201 bundle commit not yet HEAD (HEAD 6231dd3d is PUSH200 record substrate), so a PUSH201 bundle may
  advance HEAD beyond 6231dd3d (PUSH201 may land; briefed 72398650 at lane start, equals parent).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (6231dd3d, 72398650, 96d31c0a and ancestor chain + full forms).

  PUSH200 may land note: PUSH200 may land note carried for continuity;
  `PUSH200-AUDIT.md` PRESENT at start+end snapshots (4605 B).
  PUSH200 bundle is HEAD this lane (HEAD 6231dd3d is PUSH200 record substrate).

PUSH207 may land note carried for continuity.
PUSH206 may land note carried for continuity.
PUSH205 may land note carried for continuity.
PUSH204 may land note carried for continuity.
PUSH203 may land note carried for continuity.
PUSH202 may land note carried for continuity.
PUSH201 may land note carried for continuity. (focus this lane)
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
  PUSH201 may land note carried for continuity (focus this lane).
  PUSH200 may land note carried for continuity (superseded by PUSH201 note; bundle is HEAD).

## Harness / seed / cleanup

`scripts/test-assets130.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8042201088`, ASSETS129 start
8047902720 delta -5701632 + arithmetic 8042201088-8047902720=-5701632,
ASSETS129 end 8046788608 delta -4587520 + arithmetic 8042201088-8046788608=-4587520,
TMPIMAGE132 probe 8042741760 delta -540672 + arithmetic 8042201088-8042741760=-540672,
ASSETS128 start 8054505472 delta -12304384 + arithmetic 8042201088-8054505472=-12304384,
gate 7441920000 + margin 600281088 + arithmetic
8042201088-7441920000=600281088 + PASS, end DF 8039444480 delta
-2756608 + arithmetic 8039444480-8042201088=-2756608 + end margin
597524480 + arithmetic 8039444480-7441920000=597524480,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c full
HEAD token + 6231dd3d token + 6231dd3 token + 72398650 token + 7239865 token +
7239865004e928306c729bdf495ce47e1eb37e12 full parent/72398650 token + 72398650 token + 7239865 token + 96d31c0a token + 96d31c0 token,
PUSH207 may land + PUSH206 may land + PUSH205 may land + PUSH204 may land + PUSH203 may land + PUSH202 may land + PUSH201 may land + PUSH200 may land + PUSH199 may land + PUSH198 may land + PUSH197 may land + PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land + PUSH187 may land + PUSH186 may land + PUSH185 may land + PUSH184 may land note,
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

- Normal: PASS rc0 (`logs/phase-assets130-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets130/seed-audit.md`, df
  token flipped `DF_FREE 8042201088`->`DF_FREE 8042201089`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets130-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets130-harness-postclean.log`), seed FAIL
  (`logs/phase-assets130-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets130-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets130.py`,
`logs/phase-assets130-*.log`.
