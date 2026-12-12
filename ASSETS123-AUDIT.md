# ASSETS123 audit — disk + out/ assets snapshot #123 (report only)

Lane ASSETS123. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets123/` (removed at end, verified absent).
Logs: `logs/phase-assets123-*.log`. Harness: `scripts/test-assets123.py`.

Sources read: `ASSETS122-AUDIT.md` (DF 8083636224->8082812928,
margin +641716224 start / +640892928 end,
HEAD 2833b38d at end, PUSH195 may land),
`TMPIMAGE126-AUDIT.md` sibling snapshot-or-absent (PRESENT 20616 B at
start+end snapshots this lane — appeared between brief and start snapshot; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS122),
`STATUS105-AUDIT.md` sibling snapshot-or-absent (PRESENT 49923 B at
start+end snapshots this lane; STATUS106 ABSENT).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets123-snapshot.log`, rc0, scratch
`tmp/phase-assets123/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets123-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets123-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:08:29.808653+02:00 start,
2026-12-12T06:08:42.766486+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS122; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets123-snapshot.log`):
DF_FREE 8081547264

Arithmetic: 8081547264-8083636224=-2088960
Arithmetic: 8081547264-8082812928=-1265664
Arithmetic: 8081547264-8082350080=-802816
Arithmetic: 8081547264-8081694720=-147456
Arithmetic: 8081547264-8090972160=-9424896
Arithmetic: 8081547264-8092643328=-11096064
Arithmetic: 8081547264-8099696640=-18149376
Arithmetic: 8081547264-8097738752=-16191488
Arithmetic: 8081547264-8096612352=-15065088
Arithmetic: 8081547264-8107913216=-26365952
Arithmetic: 8081547264-8107454464=-25907200
Arithmetic: 8081547264-8106909696=-25362432
Arithmetic: 8081547264-8110493696=-28946432
Arithmetic: 8081547264-8109654016=-28106752
Arithmetic: 8081547264-8114003968=-32456704
Arithmetic: 8081547264-8113778688=-32231424
Arithmetic: 8081547264-8120250368=-38703104
Arithmetic: 8081547264-8120197120=-38649856
Arithmetic: 8081547264-8129691648=-48144384
Arithmetic: 8081547264-8124850176=-43302912
Arithmetic: 8081547264-8134885376=-53338112
Arithmetic: 8081547264-8134713344=-53166080
Arithmetic: 8081547264-8144498688=-62951424
Arithmetic: 8081547264-8144228352=-62681088
Arithmetic: 8081547264-8146513920=-64966656
Arithmetic: 8081547264-8146345984=-64798720
Arithmetic: 8081547264-8157057024=-75509760
Arithmetic: 8081547264-8156082176=-74534912
Arithmetic: 8081547264-8159399936=-77852672
Arithmetic: 8081547264-8158867456=-77320192
Arithmetic: 8081547264-8168980480=-87433216
Arithmetic: 8081547264-8172650496=-91103232
Arithmetic: 8081547264-8174690304=-93143040
Arithmetic: 8081547264-8174174208=-92626944
Arithmetic: 8081547264-8180285440=-98738176
Arithmetic: 8081547264-8178036736=-96489472
Arithmetic: 8081547264-8189480960=-107933696
Arithmetic: 8081547264-8188452864=-106905600
Arithmetic: 8081547264-8192868352=-111321088
Arithmetic: 8081547264-8195878912=-114331648
Arithmetic: 8081547264-8200982528=-119435264
Arithmetic: 8081547264-8192176128=-110628864
Arithmetic: 8081547264-8207802368=-126255104
Arithmetic: 8081547264-8206319616=-124772352
Arithmetic: 8081547264-8214323200=-132775936
Arithmetic: 8081547264-8214110208=-132562944
Arithmetic: 8081547264-8226762752=-145215488
Arithmetic: 8081547264-8224411648=-142864384
Arithmetic: 8081547264-8238333952=-156786688
Arithmetic: 8081547264-8232910848=-151363584
Arithmetic: 8081547264-8245518336=-163971072
Arithmetic: 8081547264-8241876992=-160329728
Arithmetic: 8081547264-8247971840=-166424576
Arithmetic: 8081547264-8245596160=-164048896
Arithmetic: 8081547264-8225357824=-143810560
Arithmetic: 8081547264-8256729088=-175181824
Arithmetic: 8081547264-8269012992=-187465728
Arithmetic: 8081547264-8262897664=-181350400
Arithmetic: 8081547264-8267870208=-186322944
Arithmetic: 8081547264-8267149312=-185602048
Arithmetic: 8081547264-8272089088=-190541824
Arithmetic: 8081547264-8271847424=-190300160
Arithmetic: 8081547264-8273739776=-192192512
Arithmetic: 8081547264-8273690624=-192143360
Arithmetic: 8081547264-8288169984=-206622720
Arithmetic: 8081547264-8288092160=-206544896
Arithmetic: 8081547264-8293601280=-212054016
Arithmetic: 8081547264-8260710400=-179163136
Arithmetic: 8081547264-8227926016=-146378752
Arithmetic: 8081547264-8211337216=-129789952
Arithmetic: 8081547264-8185745408=-104198144
Arithmetic: 8081547264-7441920000=639627264
Arithmetic: 8080502784-8081547264=-1044480
Arithmetic: 8080502784-7441920000=638582784
Arithmetic: 8080502784-8083636224=-3133440
Arithmetic: 8080502784-8082812928=-2310144
Arithmetic: 8080502784-8082350080=-1847296
Arithmetic: 8080502784-8081694720=-1191936
Arithmetic: 8080502784-8090972160=-10469376
Arithmetic: 356787644-356787644=0

| ASSETS123 now (start snapshot) | 8081547264 | — |
| ASSETS123 end snapshot | 8080502784 | -1044480 |
| ASSETS123 vs 122 start baseline | 8083636224 | -2088960 |
| ASSETS123 vs 122 end baseline | 8082812928 | -1265664 |
| ASSETS123 vs TMPIMAGE126 probe baseline | 8082350080 | -802816 |
| ASSETS123 vs TMPIMAGE125 probe baseline | 8081694720 | -147456 |
| ASSETS123 vs 121 start baseline | 8090972160 | -9424896 |
| ASSETS123 vs 121 end baseline | 8092643328 | -11096064 |
| ASSETS123 vs 120 start baseline | 8099696640 | -18149376 |
| ASSETS123 vs 120 end baseline | 8097738752 | -16191488 |
| ASSETS123 vs TMPIMAGE123 probe baseline | 8096612352 | -15065088 |
| ASSETS123 vs 119 start baseline | 8107913216 | -26365952 |
| ASSETS123 vs 119 end baseline | 8107454464 | -25907200 |
| ASSETS123 vs TMPIMAGE122 probe baseline | 8106909696 | -25362432 |
| ASSETS123 vs 118 start baseline | 8110493696 | -28946432 |
| ASSETS123 vs 118 end baseline | 8109654016 | -28106752 |
| ASSETS123 vs 117 start baseline | 8114003968 | -32456704 |
| ASSETS123 vs 117 end baseline | 8113778688 | -32231424 |
| ASSETS123 vs 116 start baseline | 8120250368 | -38703104 |
| ASSETS123 vs 116 end baseline | 8120197120 | -38649856 |
| ASSETS123 vs 115 start baseline | 8129691648 | -48144384 |
| ASSETS123 vs 115 end baseline | 8124850176 | -43302912 |
| ASSETS123 vs 114 start baseline | 8134885376 | -53338112 |
| ASSETS123 vs 114 end baseline | 8134713344 | -53166080 |
| ASSETS123 vs 113 start baseline | 8144498688 | -62951424 |
| ASSETS123 vs 113 end baseline | 8144228352 | -62681088 |
| ASSETS123 vs 112 start baseline | 8146513920 | -64966656 |
| ASSETS123 vs 112 end baseline | 8146345984 | -64798720 |
| ASSETS123 vs 111 start baseline | 8157057024 | -75509760 |
| ASSETS123 vs 111 end baseline | 8156082176 | -74534912 |
| ASSETS123 vs 110 start baseline | 8159399936 | -77852672 |
| ASSETS123 vs 110 end baseline | 8158867456 | -77320192 |
| ASSETS123 vs 109 start baseline | 8168980480 | -87433216 |
| ASSETS123 vs 109 end baseline | 8172650496 | -91103232 |
| ASSETS123 vs 108 start baseline | 8174690304 | -93143040 |
| ASSETS123 vs 108 end baseline | 8174174208 | -92626944 |
| ASSETS123 vs 107 start baseline | 8180285440 | -98738176 |
| ASSETS123 vs 107 end baseline | 8178036736 | -96489472 |
| ASSETS123 vs 106 start baseline | 8189480960 | -107933696 |
| ASSETS123 vs 106 end baseline | 8188452864 | -106905600 |
| ASSETS123 vs 105 start baseline | 8192868352 | -111321088 |
| ASSETS123 vs 105 end baseline | 8195878912 | -114331648 |
| ASSETS123 vs 104 start baseline | 8200982528 | -119435264 |
| ASSETS123 vs 104 end baseline | 8192176128 | -110628864 |
| ASSETS123 vs 103 start baseline | 8207802368 | -126255104 |
| ASSETS123 vs 103 end baseline | 8206319616 | -124772352 |
| ASSETS123 vs 102 start baseline | 8214323200 | -132775936 |
| ASSETS123 vs 102 end baseline | 8214110208 | -132562944 |
| ASSETS123 vs 101 start baseline | 8226762752 | -145215488 |
| ASSETS123 vs 101 end baseline | 8224411648 | -142864384 |
| ASSETS123 vs 100 start baseline | 8238333952 | -156786688 |
| ASSETS123 vs 100 end baseline | 8232910848 | -151363584 |
| ASSETS123 vs 99 start baseline | 8245518336 | -163971072 |
| ASSETS123 vs 99 end baseline | 8241876992 | -160329728 |
| ASSETS123 vs 98 start baseline | 8247971840 | -166424576 |
| ASSETS123 vs 98 end baseline | 8245596160 | -164048896 |
| ASSETS123 vs 97 start baseline | 8225357824 | -143810560 |
| ASSETS123 vs 97 end baseline | 8256729088 | -175181824 |
| ASSETS123 vs 96 start baseline | 8269012992 | -187465728 |
| ASSETS123 vs 96 end baseline | 8262897664 | -181350400 |
| ASSETS123 vs 95 start baseline | 8267870208 | -186322944 |
| ASSETS123 vs 95 end baseline | 8267149312 | -185602048 |
| ASSETS123 vs 94 start baseline | 8272089088 | -190541824 |
| ASSETS123 vs 94 end baseline | 8271847424 | -190300160 |
| ASSETS123 vs 93 start baseline | 8273739776 | -192192512 |
| ASSETS123 vs 93 end baseline | 8273690624 | -192143360 |
| ASSETS123 vs 92 start baseline | 8288169984 | -206622720 |
| ASSETS123 vs 92 end baseline | 8288092160 | -206544896 |
| ASSETS123 vs 91 start baseline | 8293601280 | -212054016 |
| ASSETS123 vs 91 end baseline | 8260710400 | -179163136 |
| ASSETS123 vs TMPIMAGE100 probe baseline | 8227926016 | -146378752 |
| ASSETS123 vs TMPIMAGE102 probe baseline | 8211337216 | -129789952 |
| ASSETS123 vs TMPIMAGE107 probe baseline | 8185745408 | -104198144 |
| Build gate | 7441920000 | +639627264 margin now |

Gate verdict: live free 8081547264 B ≥ 7441920000 B build gate — PASS,
margin +639627264 B. Vs ASSETS122 start 8083636224: -2088960 B
(margin +641716224 at its start); vs ASSETS122 end
8082812928: -1265664 B (margin +640892928 at its end).

All baselines: 122 start margin +641716224; 122 end margin +640892928; TMPIMAGE126 probe margin +640430080; TMPIMAGE125 probe margin +639774720; 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; TMPIMAGE123 probe margin +654692352; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8081547264 -> 8080502784 -1044480 B, still PASS
margin +638582784 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~640MB declining series carried (ASSETS122 end +640892928);
this lane ~639627264 B ~639MB start / ~638582784 B ~638MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets123-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS122 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS122 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS122 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE126/STATUS105 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS122).

Live names at start snapshot (exact, `logs/phase-assets123-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS122/TMPIMAGE126. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets123-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS122 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE126,
now still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS122, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries='DSDT.aml', 'uefi', 'work' | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries='moorea-pristine' | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries='work' | depth1_file_sum=0 |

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
at this lane start 14.302/15.806/14.306h remaining;
at this lane end 14.298/15.803/14.302h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE126 sibling (this lane — present start+end):
TMPIMAGE126/STATUS105/ASSETS122 sibling lines follow in section 3 lists below.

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
`STATUS106-AUDIT.md` ABSENT at start+end snapshots.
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
`PUSH202-AUDIT.md` ABSENT at start+end snapshots.
`PUSH201-AUDIT.md` ABSENT at start+end snapshots.
`PUSH200-AUDIT.md` ABSENT at start+end snapshots.
`PUSH199-AUDIT.md` ABSENT at start+end snapshots.
`PUSH198-AUDIT.md` ABSENT at start+end snapshots.
`PUSH197-AUDIT.md` ABSENT at start+end snapshots.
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
`HEALTH135-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH134-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH133-AUDIT.md` ABSENT at start+end snapshots.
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

- Lane-start briefed token: HEAD 329b31ec per STOCKSESS20 (PUSH197 may land) — live HEAD at start snapshot 329b31ec, unchanged at end snapshot 329b31ec857478b29510eb0e336f76d547dc5f0b:
  parent 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 token 2833b38d, grandparent
  afac6fd4f94dd2ead073879c58c213d6e3fff67b token afac6fd4.
  Briefed token 329b31ec still HEAD at start+end (PUSH196 audit file PRESENT but bundle commit not yet HEAD);
  `PUSH196-AUDIT.md` PRESENT 4224 B at start+end snapshots and HEAD 329b31ec subject
  `work: push195 record, status102, release96, health122, assets109, tmpimage97`;
  parent 2833b38d subject is
  `work: push194 record, status101, release95, health121, assets108, tmpimage96`.

- Recorded start snapshot (`logs/phase-assets123-snapshot.log`):
  HEAD_SHORT 329b31e, token 329b31ec, token 329b31e, HEAD_FULL
  `329b31ec857478b29510eb0e336f76d547dc5f0b`,
  parent
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` (token 2833b38d, short 2833b38),
  grandparent
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b` (token afac6fd4, short afac6fd),
  subject
  `work: push195 record, status102, release96, health122, assets109, tmpimage97`.
  Parent subject
  `work: push194 record, status101, release95, health121, assets108, tmpimage96`.

- Recorded end snapshot (`logs/phase-assets123-snapshot-end.log`):
  HEAD_SHORT 329b31e, token 329b31ec, token 329b31e, HEAD_FULL
  `329b31ec857478b29510eb0e336f76d547dc5f0b`,
  parent
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` (token 2833b38d),
  grandparent
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b` (token afac6fd4),
  subject
  `work: push195 record, status102, release96, health122, assets109, tmpimage97`.
  HEAD UNCHANGED between start and end snapshots (329b31ec at both; PUSH197 may land):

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
`STATUS106-AUDIT.md` ABSENT at start+end snapshots.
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
`PUSH202-AUDIT.md` ABSENT at start+end snapshots.
`PUSH201-AUDIT.md` ABSENT at start+end snapshots.
`PUSH200-AUDIT.md` ABSENT at start+end snapshots.
`PUSH199-AUDIT.md` ABSENT at start+end snapshots.
`PUSH198-AUDIT.md` ABSENT at start+end snapshots.
`PUSH197-AUDIT.md` ABSENT at start+end snapshots.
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
`HEALTH135-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH134-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH133-AUDIT.md` ABSENT at start+end snapshots.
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
- HEAD actual: 329b31ec at start snapshot and 329b31ec at end snapshot —
  start full 329b31ec857478b29510eb0e336f76d547dc5f0b verified above;
  end full 329b31ec857478b29510eb0e336f76d547dc5f0b verified above;
  briefed token 329b31ec still HEAD (PUSH195 bundle commit is HEAD 329b31ec, PUSH196/PUSH197 bundle not yet HEAD);
  tokens 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e, f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66, 81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef, c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc, de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;

- PUSH197 may land note: `PUSH197-AUDIT.md` ABSENT at start+end snapshots;
  PUSH197 record commit not yet HEAD at end snapshot (PUSH197 may land note, HEAD now 329b31ec);
  PUSH196 audit PRESENT (4224 B) but PUSH196 bundle commit not yet HEAD (HEAD 329b31ec is PUSH195 record substrate), so a PUSH196/PUSH197 bundle may
  advance HEAD beyond 329b31ec (PUSH197 may land; briefed 329b31ec at lane start, still HEAD).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (329b31ec, 2833b38d, afac6fd4, 67566c6d, 4eb0bd03, 97793941, 010b8177, 734e6ab1, bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).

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
  PUSH195 may land note carried for continuity (superseded, landed as HEAD 329b31ec).
  PUSH196 may land note carried for continuity (audit PRESENT 4224 B, bundle not yet HEAD).

## Harness / seed / cleanup

`scripts/test-assets123.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8081547264`, ASSETS122 start
8083636224 delta -2088960 + arithmetic 8081547264-8083636224=-2088960,
ASSETS122 end 8082812928 delta -1265664 + arithmetic 8081547264-8082812928=-1265664,
gate 7441920000 + margin 639627264 + arithmetic
8081547264-7441920000=639627264 + PASS, end DF 8080502784 delta
-1044480 + arithmetic 8080502784-8081547264=-1044480 + end margin
638582784 + arithmetic 8080502784-7441920000=638582784,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 329b31ec857478b29510eb0e336f76d547dc5f0b full
HEAD token + 329b31ec token + 329b31e token +
2833b38d51106d1894d5cb548f5fa50b9e0f9c24 full parent/2833b38d token + 2833b38d token + 2833b38 token,
PUSH202 may land + PUSH201 may land + PUSH200 may land + PUSH199 may land + PUSH198 may land + PUSH197 may land + PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land note + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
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

- Normal: PASS rc0 (`logs/phase-assets123-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets123/seed-audit.md`, df
  token flipped `DF_FREE 8081547264`->`DF_FREE 8081547265`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets123-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets123-harness-postclean.log`), seed FAIL
  (`logs/phase-assets123-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets123-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets123.py`,
`logs/phase-assets123-*.log`.
