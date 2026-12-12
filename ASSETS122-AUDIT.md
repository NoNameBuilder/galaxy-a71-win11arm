# ASSETS122 audit — disk + out/ assets snapshot #122 (report only)

Lane ASSETS122. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets122/` (removed at end, verified absent).
Logs: `logs/phase-assets122-*.log`. Harness: `scripts/test-assets122.py`.

Sources read: `ASSETS121-AUDIT.md` (DF 8090972160->8092643328 rebound,
margin +649052160 start / +650723328 end,
HEAD 2833b38d at end, PUSH195 may land),
`TMPIMAGE125-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS121),
`STATUS105-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; STATUS104 PRESENT).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets122-snapshot.log`, rc0, scratch
`tmp/phase-assets122/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets122-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets122-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:06:25.286405+02:00 start,
2026-12-12T06:06:31.118124+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS121; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets122-snapshot.log`):
DF_FREE 8083636224

Arithmetic: 8083636224-8090972160=-7335936
Arithmetic: 8083636224-8092643328=-9007104
Arithmetic: 8083636224-8099696640=-16060416
Arithmetic: 8083636224-8097738752=-14102528
Arithmetic: 8083636224-8096612352=-12976128
Arithmetic: 8083636224-8107913216=-24276992
Arithmetic: 8083636224-8107454464=-23818240
Arithmetic: 8083636224-8106909696=-23273472
Arithmetic: 8083636224-8110493696=-26857472
Arithmetic: 8083636224-8109654016=-26017792
Arithmetic: 8083636224-8114003968=-30367744
Arithmetic: 8083636224-8113778688=-30142464
Arithmetic: 8083636224-8120250368=-36614144
Arithmetic: 8083636224-8120197120=-36560896
Arithmetic: 8083636224-8129691648=-46055424
Arithmetic: 8083636224-8124850176=-41213952
Arithmetic: 8083636224-8134885376=-51249152
Arithmetic: 8083636224-8134713344=-51077120
Arithmetic: 8083636224-8144498688=-60862464
Arithmetic: 8083636224-8144228352=-60592128
Arithmetic: 8083636224-8146513920=-62877696
Arithmetic: 8083636224-8146345984=-62709760
Arithmetic: 8083636224-8157057024=-73420800
Arithmetic: 8083636224-8156082176=-72445952
Arithmetic: 8083636224-8159399936=-75763712
Arithmetic: 8083636224-8158867456=-75231232
Arithmetic: 8083636224-8168980480=-85344256
Arithmetic: 8083636224-8172650496=-89014272
Arithmetic: 8083636224-8174690304=-91054080
Arithmetic: 8083636224-8174174208=-90537984
Arithmetic: 8083636224-8180285440=-96649216
Arithmetic: 8083636224-8178036736=-94400512
Arithmetic: 8083636224-8189480960=-105844736
Arithmetic: 8083636224-8188452864=-104816640
Arithmetic: 8083636224-8192868352=-109232128
Arithmetic: 8083636224-8195878912=-112242688
Arithmetic: 8083636224-8200982528=-117346304
Arithmetic: 8083636224-8192176128=-108539904
Arithmetic: 8083636224-8207802368=-124166144
Arithmetic: 8083636224-8206319616=-122683392
Arithmetic: 8083636224-8214323200=-130686976
Arithmetic: 8083636224-8214110208=-130473984
Arithmetic: 8083636224-8226762752=-143126528
Arithmetic: 8083636224-8224411648=-140775424
Arithmetic: 8083636224-8238333952=-154697728
Arithmetic: 8083636224-8232910848=-149274624
Arithmetic: 8083636224-8245518336=-161882112
Arithmetic: 8083636224-8241876992=-158240768
Arithmetic: 8083636224-8247971840=-164335616
Arithmetic: 8083636224-8245596160=-161959936
Arithmetic: 8083636224-8225357824=-141721600
Arithmetic: 8083636224-8256729088=-173092864
Arithmetic: 8083636224-8269012992=-185376768
Arithmetic: 8083636224-8262897664=-179261440
Arithmetic: 8083636224-8267870208=-184233984
Arithmetic: 8083636224-8267149312=-183513088
Arithmetic: 8083636224-8272089088=-188452864
Arithmetic: 8083636224-8271847424=-188211200
Arithmetic: 8083636224-8273739776=-190103552
Arithmetic: 8083636224-8273690624=-190054400
Arithmetic: 8083636224-8288169984=-204533760
Arithmetic: 8083636224-8288092160=-204455936
Arithmetic: 8083636224-8293601280=-209965056
Arithmetic: 8083636224-8260710400=-177074176
Arithmetic: 8083636224-8227926016=-144289792
Arithmetic: 8083636224-8211337216=-127700992
Arithmetic: 8083636224-8185745408=-102109184
Arithmetic: 8083636224-7441920000=641716224
Arithmetic: 8082812928-8083636224=-823296
Arithmetic: 8082812928-7441920000=640892928
Arithmetic: 8082812928-8090972160=-8159232
Arithmetic: 8082812928-8092643328=-9830400
Arithmetic: 8082812928-8099696640=-16883712
Arithmetic: 8082812928-8097738752=-14925824
Arithmetic: 8082812928-8096612352=-13799424
Arithmetic: 8082812928-8107913216=-25100288
Arithmetic: 8082812928-8107454464=-24641536
Arithmetic: 8082812928-8106909696=-24096768
Arithmetic: 8082812928-8110493696=-27680768
Arithmetic: 8082812928-8109654016=-26841088
Arithmetic: 8082812928-8114003968=-31191040
Arithmetic: 8082812928-8113778688=-30965760
Arithmetic: 356787644-356787644=0

| ASSETS122 now (start snapshot) | 8083636224 | — |
| ASSETS122 end snapshot | 8082812928 | -823296 |
| ASSETS122 vs 121 start baseline | 8090972160 | -7335936 |
| ASSETS122 vs 121 end baseline | 8092643328 | -9007104 |
| ASSETS122 vs 120 start baseline | 8099696640 | -16060416 |
| ASSETS122 vs 120 end baseline | 8097738752 | -14102528 |
| ASSETS122 vs TMPIMAGE123 probe baseline | 8096612352 | -12976128 |
| ASSETS122 vs 119 start baseline | 8107913216 | -24276992 |
| ASSETS122 vs 119 end baseline | 8107454464 | -23818240 |
| ASSETS122 vs TMPIMAGE122 probe baseline | 8106909696 | -23273472 |
| ASSETS122 vs 118 start baseline | 8110493696 | -26857472 |
| ASSETS122 vs 118 end baseline | 8109654016 | -26017792 |
| ASSETS122 vs 117 start baseline | 8114003968 | -30367744 |
| ASSETS122 vs 117 end baseline | 8113778688 | -30142464 |
| ASSETS122 vs 116 start baseline | 8120250368 | -36614144 |
| ASSETS122 vs 116 end baseline | 8120197120 | -36560896 |
| ASSETS122 vs 115 start baseline | 8129691648 | -46055424 |
| ASSETS122 vs 115 end baseline | 8124850176 | -41213952 |
| ASSETS122 vs 114 start baseline | 8134885376 | -51249152 |
| ASSETS122 vs 114 end baseline | 8134713344 | -51077120 |
| ASSETS122 vs 113 start baseline | 8144498688 | -60862464 |
| ASSETS122 vs 113 end baseline | 8144228352 | -60592128 |
| ASSETS122 vs 112 start baseline | 8146513920 | -62877696 |
| ASSETS122 vs 112 end baseline | 8146345984 | -62709760 |
| ASSETS122 vs 111 start baseline | 8157057024 | -73420800 |
| ASSETS122 vs 111 end baseline | 8156082176 | -72445952 |
| ASSETS122 vs 110 start baseline | 8159399936 | -75763712 |
| ASSETS122 vs 110 end baseline | 8158867456 | -75231232 |
| ASSETS122 vs 109 start baseline | 8168980480 | -85344256 |
| ASSETS122 vs 109 end baseline | 8172650496 | -89014272 |
| ASSETS122 vs 108 start baseline | 8174690304 | -91054080 |
| ASSETS122 vs 108 end baseline | 8174174208 | -90537984 |
| ASSETS122 vs 107 start baseline | 8180285440 | -96649216 |
| ASSETS122 vs 107 end baseline | 8178036736 | -94400512 |
| ASSETS122 vs 106 start baseline | 8189480960 | -105844736 |
| ASSETS122 vs 106 end baseline | 8188452864 | -104816640 |
| ASSETS122 vs 105 start baseline | 8192868352 | -109232128 |
| ASSETS122 vs 105 end baseline | 8195878912 | -112242688 |
| ASSETS122 vs 104 start baseline | 8200982528 | -117346304 |
| ASSETS122 vs 104 end baseline | 8192176128 | -108539904 |
| ASSETS122 vs 103 start baseline | 8207802368 | -124166144 |
| ASSETS122 vs 103 end baseline | 8206319616 | -122683392 |
| ASSETS122 vs 102 start baseline | 8214323200 | -130686976 |
| ASSETS122 vs 102 end baseline | 8214110208 | -130473984 |
| ASSETS122 vs 101 start baseline | 8226762752 | -143126528 |
| ASSETS122 vs 101 end baseline | 8224411648 | -140775424 |
| ASSETS122 vs 100 start baseline | 8238333952 | -154697728 |
| ASSETS122 vs 100 end baseline | 8232910848 | -149274624 |
| ASSETS122 vs 99 start baseline | 8245518336 | -161882112 |
| ASSETS122 vs 99 end baseline | 8241876992 | -158240768 |
| ASSETS122 vs 98 start baseline | 8247971840 | -164335616 |
| ASSETS122 vs 98 end baseline | 8245596160 | -161959936 |
| ASSETS122 vs 97 start baseline | 8225357824 | -141721600 |
| ASSETS122 vs 97 end baseline | 8256729088 | -173092864 |
| ASSETS122 vs 96 start baseline | 8269012992 | -185376768 |
| ASSETS122 vs 96 end baseline | 8262897664 | -179261440 |
| ASSETS122 vs 95 start baseline | 8267870208 | -184233984 |
| ASSETS122 vs 95 end baseline | 8267149312 | -183513088 |
| ASSETS122 vs 94 start baseline | 8272089088 | -188452864 |
| ASSETS122 vs 94 end baseline | 8271847424 | -188211200 |
| ASSETS122 vs 93 start baseline | 8273739776 | -190103552 |
| ASSETS122 vs 93 end baseline | 8273690624 | -190054400 |
| ASSETS122 vs 92 start baseline | 8288169984 | -204533760 |
| ASSETS122 vs 92 end baseline | 8288092160 | -204455936 |
| ASSETS122 vs 91 start baseline | 8293601280 | -209965056 |
| ASSETS122 vs 91 end baseline | 8260710400 | -177074176 |
| ASSETS122 vs TMPIMAGE100 probe baseline | 8227926016 | -144289792 |
| ASSETS122 vs TMPIMAGE102 probe baseline | 8211337216 | -127700992 |
| ASSETS122 vs TMPIMAGE107 probe baseline | 8185745408 | -102109184 |
| Build gate | 7441920000 | +641716224 margin now |

Gate verdict: live free 8083636224 B ≥ 7441920000 B build gate — PASS,
margin +641716224 B. Vs ASSETS121 start 8090972160: -7335936 B
(margin +649052160 at its start); vs ASSETS121 end
8092643328: -9007104 B (margin +650723328 at its end).

All baselines: 121 start margin +649052160; 121 end margin +650723328; 120 start margin +657776640; 120 end margin +655818752; TMPIMAGE123 probe margin +654692352; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8083636224 -> 8082812928 -823296 B, still PASS
margin +640892928 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~650MB declining series carried (ASSETS121 end +650723328);
this lane ~641716224 B ~642MB start / ~640892928 B ~641MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets122-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS121 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS121 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS121 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE125/STATUS105 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS121).

Live names at start snapshot (exact, `logs/phase-assets122-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS121/TMPIMAGE124. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets122-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS121 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE124,
now (2026-12-12T06:06+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS121, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 ('DSDT.aml', 'uefi', 'work') | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 ('moorea-pristine') | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 ('work') | depth1_file_sum=0 |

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
at this lane start 14.337/15.841/14.34h remaining;
at this lane end 14.335/15.839/14.339h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE125 sibling (this lane — absent start+end):
TMPIMAGE125/STATUS105/ASSETS121 sibling lines follow in section 3 lists below.

`TMPIMAGE125-AUDIT.md` ABSENT at start+end snapshots.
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
`STATUS105-AUDIT.md` ABSENT at start+end snapshots.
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
`PUSH200-AUDIT.md` ABSENT at start+end snapshots.
`PUSH199-AUDIT.md` ABSENT at start+end snapshots.
`PUSH198-AUDIT.md` ABSENT at start+end snapshots.
`PUSH197-AUDIT.md` ABSENT at start+end snapshots.
`PUSH196-AUDIT.md` ABSENT at start+end snapshots.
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
`HEALTH134-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH133-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH132-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (23841 B at end) — appeared between snapshots this lane.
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

- Lane-start briefed token: HEAD 2833b38d per ASSETS121 (PUSH195 may land) — live HEAD at start snapshot 2833b38d, unchanged at end snapshot 2833b38d51106d1894d5cb548f5fa50b9e0f9c24:
  parent afac6fd4f94dd2ead073879c58c213d6e3fff67b token afac6fd4, grandparent
  67566c6d297be3c4ddb700d1294692d533bcf411 token 67566c6d.
  Briefed token 2833b38d still HEAD at start+end (PUSH195 audit file PRESENT but bundle commit not yet HEAD);
  `PUSH195-AUDIT.md` PRESENT 4271 B at start+end snapshots and HEAD 2833b38d subject
  `work: push194 record, status101, release95, health121, assets108, tmpimage96`;
  parent afac6fd4 subject is
  `work: push193 record, status100, release94, health120, assets107, tmpimage95`.

- Recorded start snapshot (`logs/phase-assets122-snapshot.log`):
  HEAD_SHORT 2833b38, token 2833b38d, token 2833b38, HEAD_FULL
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`,
  parent
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b` (token afac6fd4, short afac6fd),
  grandparent
  `67566c6d297be3c4ddb700d1294692d533bcf411` (token 67566c6d, short 67566c6),
  subject
  `work: push194 record, status101, release95, health121, assets108, tmpimage96`.
  Parent subject
  `work: push193 record, status100, release94, health120, assets107, tmpimage95`.

- Recorded end snapshot (`logs/phase-assets122-snapshot-end.log`):
  HEAD_SHORT 2833b38, token 2833b38d, token 2833b38, HEAD_FULL
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`,
  parent
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b` (token afac6fd4),
  grandparent
  `67566c6d297be3c4ddb700d1294692d533bcf411` (token 67566c6d),
  subject
  `work: push194 record, status101, release95, health121, assets108, tmpimage96`.
  HEAD UNCHANGED between start and end snapshots (2833b38d at both; PUSH196 may land):

`TMPIMAGE125-AUDIT.md` ABSENT at start+end snapshots.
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
`STATUS105-AUDIT.md` ABSENT at start+end snapshots.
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
`PUSH200-AUDIT.md` ABSENT at start+end snapshots.
`PUSH199-AUDIT.md` ABSENT at start+end snapshots.
`PUSH198-AUDIT.md` ABSENT at start+end snapshots.
`PUSH197-AUDIT.md` ABSENT at start+end snapshots.
`PUSH196-AUDIT.md` ABSENT at start+end snapshots.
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
`HEALTH134-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH133-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH132-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (23841 B at end) — appeared between snapshots this lane.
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
- HEAD actual: 2833b38d at start snapshot and 2833b38d at end snapshot —
  start full 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 verified above;
  end full 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 verified above;
  briefed token 2833b38d still HEAD (PUSH194 bundle commit is HEAD 2833b38d, PUSH195 bundle not yet HEAD);
  tokens 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e, f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66, 81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef, c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc, de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;

- PUSH196 may land note: `PUSH196-AUDIT.md` ABSENT at start+end snapshots;
  PUSH196 record commit not yet HEAD at end snapshot (PUSH196 may land note, HEAD now 2833b38d);
  PUSH195 audit PRESENT (4271 B) but PUSH195 bundle commit not yet HEAD (HEAD 2833b38d is PUSH194 record substrate), so a PUSH195/PUSH196 bundle may
  advance HEAD beyond 2833b38d (PUSH196 may land; briefed 2833b38d at lane start, still HEAD).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (2833b38d, afac6fd4, 67566c6d, 4eb0bd03, 97793941, 010b8177, 734e6ab1, bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).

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
  PUSH195 may land note carried for continuity (audit PRESENT 4271 B, bundle not yet HEAD).
  PUSH194 may land note carried for continuity (superseded, landed as HEAD 2833b38d).

## Harness / seed / cleanup

`scripts/test-assets122.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8083636224`, ASSETS121 start
8090972160 delta -7335936 + arithmetic 8083636224-8090972160=-7335936,
ASSETS121 end 8092643328 delta -9007104 + arithmetic 8083636224-8092643328=-9007104,
gate 7441920000 + margin 641716224 + arithmetic
8083636224-7441920000=641716224 + PASS, end DF 8082812928 delta
-823296 + arithmetic 8082812928-8083636224=-823296 + end margin
640892928 + arithmetic 8082812928-7441920000=640892928,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 full
HEAD token + 2833b38d token + 2833b38 token +
afac6fd4f94dd2ead073879c58c213d6e3fff67b full parent/afac6fd4 token + afac6fd4 token + afac6fd token,
PUSH201 may land + PUSH200 may land + PUSH199 may land + PUSH198 may land + PUSH197 may land + PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land note + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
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

- Normal: PASS rc0 (`logs/phase-assets122-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets122/seed-audit.md`, df
  token flipped `DF_FREE 8083636224`->`DF_FREE 8083636225`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets122-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets122-harness-postclean.log`), seed FAIL
  (`logs/phase-assets122-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets122-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets122.py`,
`logs/phase-assets122-*.log`.
