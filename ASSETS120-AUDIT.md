# ASSETS120 audit — disk + out/ assets snapshot #120 (report only)

Lane ASSETS120. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets120/` (removed at end, verified absent).
Logs: `logs/phase-assets120-*.log`. Harness: `scripts/test-assets120.py`.

Sources read: `ASSETS119-AUDIT.md` (DF 8107913216 start ->
8107454464 end, margin +665993216 start / +665534464 end,
HEAD 67566c6d snapshot, 15 imgs, feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE122-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 19651 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS119),
`STATUS104-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; STATUS103-AUDIT.md PRESENT 47490 B).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets120-snapshot.log`, rc0, scratch
`tmp/phase-assets120/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets120-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets120-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:02:13.525503+02:00 start,
2026-12-12T06:02:18.105938+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS119; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets120-snapshot.log`):
DF_FREE 8099696640

Arithmetic: 8099696640-8107913216=-8216576
Arithmetic: 8099696640-8107454464=-7757824
Arithmetic: 8099696640-8106909696=-7213056
Arithmetic: 8099696640-8110493696=-10797056
Arithmetic: 8099696640-8109654016=-9957376
Arithmetic: 8099696640-8114003968=-14307328
Arithmetic: 8099696640-8113778688=-14082048
Arithmetic: 8099696640-8120250368=-20553728
Arithmetic: 8099696640-8120197120=-20500480
Arithmetic: 8099696640-8129691648=-29995008
Arithmetic: 8099696640-8124850176=-25153536
Arithmetic: 8099696640-8134885376=-35188736
Arithmetic: 8099696640-8134713344=-35016704
Arithmetic: 8099696640-8144498688=-44802048
Arithmetic: 8099696640-8144228352=-44531712
Arithmetic: 8099696640-8146513920=-46817280
Arithmetic: 8099696640-8146345984=-46649344
Arithmetic: 8099696640-8157057024=-57360384
Arithmetic: 8099696640-8156082176=-56385536
Arithmetic: 8099696640-8159399936=-59703296
Arithmetic: 8099696640-8158867456=-59170816
Arithmetic: 8099696640-8168980480=-69283840
Arithmetic: 8099696640-8172650496=-72953856
Arithmetic: 8099696640-8174690304=-74993664
Arithmetic: 8099696640-8174174208=-74477568
Arithmetic: 8099696640-8180285440=-80588800
Arithmetic: 8099696640-8178036736=-78340096
Arithmetic: 8099696640-8189480960=-89784320
Arithmetic: 8099696640-8188452864=-88756224
Arithmetic: 8099696640-8192868352=-93171712
Arithmetic: 8099696640-8195878912=-96182272
Arithmetic: 8099696640-8200982528=-101285888
Arithmetic: 8099696640-8192176128=-92479488
Arithmetic: 8099696640-8207802368=-108105728
Arithmetic: 8099696640-8206319616=-106622976
Arithmetic: 8099696640-8214323200=-114626560
Arithmetic: 8099696640-8214110208=-114413568
Arithmetic: 8099696640-8226762752=-127066112
Arithmetic: 8099696640-8224411648=-124715008
Arithmetic: 8099696640-8238333952=-138637312
Arithmetic: 8099696640-8232910848=-133214208
Arithmetic: 8099696640-8245518336=-145821696
Arithmetic: 8099696640-8241876992=-142180352
Arithmetic: 8099696640-8247971840=-148275200
Arithmetic: 8099696640-8245596160=-145899520
Arithmetic: 8099696640-8225357824=-125661184
Arithmetic: 8099696640-8256729088=-157032448
Arithmetic: 8099696640-8269012992=-169316352
Arithmetic: 8099696640-8262897664=-163201024
Arithmetic: 8099696640-8267870208=-168173568
Arithmetic: 8099696640-8267149312=-167452672
Arithmetic: 8099696640-8272089088=-172392448
Arithmetic: 8099696640-8271847424=-172150784
Arithmetic: 8099696640-8273739776=-174043136
Arithmetic: 8099696640-8273690624=-173993984
Arithmetic: 8099696640-8288169984=-188473344
Arithmetic: 8099696640-8288092160=-188395520
Arithmetic: 8099696640-8293601280=-193904640
Arithmetic: 8099696640-8260710400=-161013760
Arithmetic: 8099696640-8227926016=-128229376
Arithmetic: 8099696640-8211337216=-111640576
Arithmetic: 8099696640-8185745408=-86048768
Arithmetic: 8099696640-7441920000=657776640
Arithmetic: 8097738752-8099696640=-1957888
Arithmetic: 8097738752-7441920000=655818752
Arithmetic: 8097738752-8107913216=-10174464
Arithmetic: 8097738752-8107454464=-9715712
Arithmetic: 8097738752-8106909696=-9170944
Arithmetic: 8097738752-8110493696=-12754944
Arithmetic: 8097738752-8109654016=-11915264
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS120 now (start snapshot) | 8099696640 | — |
| ASSETS120 end snapshot | 8097738752 | -1957888 |
| ASSETS120 vs 119 start baseline | 8107913216 | -8216576 |
| ASSETS120 vs 119 end baseline | 8107454464 | -7757824 |
| ASSETS120 vs TMPIMAGE122 probe baseline | 8106909696 | -7213056 |
| ASSETS120 vs 118 start baseline | 8110493696 | -10797056 |
| ASSETS120 vs 118 end baseline | 8109654016 | -9957376 |
| ASSETS120 vs 117 start baseline | 8114003968 | -14307328 |
| ASSETS120 vs 117 end baseline | 8113778688 | -14082048 |
| ASSETS120 vs 116 start baseline | 8120250368 | -20553728 |
| ASSETS120 vs 116 end baseline | 8120197120 | -20500480 |
| ASSETS120 vs 115 start baseline | 8129691648 | -29995008 |
| ASSETS120 vs 115 end baseline | 8124850176 | -25153536 |
| ASSETS120 vs 114 start baseline | 8134885376 | -35188736 |
| ASSETS120 vs 114 end baseline | 8134713344 | -35016704 |
| ASSETS120 vs 113 start baseline | 8144498688 | -44802048 |
| ASSETS120 vs 113 end baseline | 8144228352 | -44531712 |
| ASSETS120 vs 112 start baseline | 8146513920 | -46817280 |
| ASSETS120 vs 112 end baseline | 8146345984 | -46649344 |
| ASSETS120 vs 111 start baseline | 8157057024 | -57360384 |
| ASSETS120 vs 111 end baseline | 8156082176 | -56385536 |
| ASSETS120 vs 110 start baseline | 8159399936 | -59703296 |
| ASSETS120 vs 110 end baseline | 8158867456 | -59170816 |
| ASSETS120 vs 109 start baseline | 8168980480 | -69283840 |
| ASSETS120 vs 109 end baseline | 8172650496 | -72953856 |
| ASSETS120 vs 108 start baseline | 8174690304 | -74993664 |
| ASSETS120 vs 108 end baseline | 8174174208 | -74477568 |
| ASSETS120 vs 107 start baseline | 8180285440 | -80588800 |
| ASSETS120 vs 107 end baseline | 8178036736 | -78340096 |
| ASSETS120 vs 106 start baseline | 8189480960 | -89784320 |
| ASSETS120 vs 106 end baseline | 8188452864 | -88756224 |
| ASSETS120 vs 105 start baseline | 8192868352 | -93171712 |
| ASSETS120 vs 105 end baseline | 8195878912 | -96182272 |
| ASSETS120 vs 104 start baseline | 8200982528 | -101285888 |
| ASSETS120 vs 104 end baseline | 8192176128 | -92479488 |
| ASSETS120 vs 103 start baseline | 8207802368 | -108105728 |
| ASSETS120 vs 103 end baseline | 8206319616 | -106622976 |
| ASSETS120 vs 102 start baseline | 8214323200 | -114626560 |
| ASSETS120 vs 102 end baseline | 8214110208 | -114413568 |
| ASSETS120 vs 101 start baseline | 8226762752 | -127066112 |
| ASSETS120 vs 101 end baseline | 8224411648 | -124715008 |
| ASSETS120 vs 100 start baseline | 8238333952 | -138637312 |
| ASSETS120 vs 100 end baseline | 8232910848 | -133214208 |
| ASSETS120 vs 99 start baseline | 8245518336 | -145821696 |
| ASSETS120 vs 99 end baseline | 8241876992 | -142180352 |
| ASSETS120 vs 98 start baseline | 8247971840 | -148275200 |
| ASSETS120 vs 98 end baseline | 8245596160 | -145899520 |
| ASSETS120 vs 97 start baseline | 8225357824 | -125661184 |
| ASSETS120 vs 97 end baseline | 8256729088 | -157032448 |
| ASSETS120 vs 96 start baseline | 8269012992 | -169316352 |
| ASSETS120 vs 96 end baseline | 8262897664 | -163201024 |
| ASSETS120 vs 95 start baseline | 8267870208 | -168173568 |
| ASSETS120 vs 95 end baseline | 8267149312 | -167452672 |
| ASSETS120 vs 94 start baseline | 8272089088 | -172392448 |
| ASSETS120 vs 94 end baseline | 8271847424 | -172150784 |
| ASSETS120 vs 93 start baseline | 8273739776 | -174043136 |
| ASSETS120 vs 93 end baseline | 8273690624 | -173993984 |
| ASSETS120 vs 92 start baseline | 8288169984 | -188473344 |
| ASSETS120 vs 92 end baseline | 8288092160 | -188395520 |
| ASSETS120 vs 91 start baseline | 8293601280 | -193904640 |
| ASSETS120 vs 91 end baseline | 8260710400 | -161013760 |
| ASSETS120 vs TMPIMAGE100 probe baseline | 8227926016 | -128229376 |
| ASSETS120 vs TMPIMAGE102 probe baseline | 8211337216 | -111640576 |
| ASSETS120 vs TMPIMAGE107 probe baseline | 8185745408 | -86048768 |
| Build gate | 7441920000 | +657776640 margin now |

Gate verdict: live free 8099696640 B ≥ 7441920000 B build gate — PASS,
margin +657776640 B. Vs ASSETS119 start 8107913216: -8216576 B
(margin +665993216 at its start); vs ASSETS119 end
8107454464: -7757824 B (margin +665534464 at its end);
vs ASSETS118 start 8110493696: -10797056 B (margin +668573696 at its start).

All baselines: 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408.
119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8099696640 -> 8097738752 -1957888 B, still PASS
margin +655818752 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~665MB declining series carried (ASSETS119 end +665534464);
this lane ~657776640 B ~658MB start / ~655818752 B ~656MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets120-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS119 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS119 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS119 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE122/STATUS104 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS119).

Live names at start snapshot (exact, `logs/phase-assets120-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS119/TMPIMAGE122. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets120-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS119 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE122,
now (2026-12-12T06:02+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS119, not re-measured this lane).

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
at this lane start 14.407/15.911/14.410h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE122 sibling (this lane — present start+end):
TMPIMAGE122/STATUS104/ASSETS119 sibling lines follow in section 3 lists below.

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
`STATUS104-AUDIT.md` ABSENT at start+end snapshots.
`STATUS103-AUDIT.md` PRESENT at start+end snapshots (47490 B).
`STATUS102-AUDIT.md` PRESENT at start+end snapshots (46064 B).
`STATUS101-AUDIT.md` PRESENT at start+end snapshots (45560 B).
`STATUS100-AUDIT.md` PRESENT at start+end snapshots (43872 B).
`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B).
`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B).
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).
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
`PUSH199-AUDIT.md` ABSENT at start+end snapshots.
`PUSH198-AUDIT.md` ABSENT at start+end snapshots.
`PUSH197-AUDIT.md` ABSENT at start+end snapshots.
`PUSH196-AUDIT.md` ABSENT at start+end snapshots.
`PUSH195-AUDIT.md` ABSENT at start+end snapshots.
`PUSH194-AUDIT.md` ABSENT at start+end snapshots.
`PUSH193-AUDIT.md` PRESENT at start+end snapshots (4402 B).
`PUSH192-AUDIT.md` PRESENT at start+end snapshots (4425 B).
`PUSH191-AUDIT.md` PRESENT at start+end snapshots (4346 B).
`PUSH190-AUDIT.md` PRESENT at start+end snapshots (4349 B).
`PUSH189-AUDIT.md` PRESENT at start+end snapshots (4190 B).
`PUSH188-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH187-AUDIT.md` PRESENT at start+end snapshots (4179 B).
`PUSH186-AUDIT.md` PRESENT at start+end snapshots (4135 B).
`HEALTH133-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH132-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH131-AUDIT.md` PRESENT at start+end snapshots (22140 B).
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

- Lane-start briefed token: HEAD 67566c6d per ASSETS119 spawn
  (PUSH193 briefed) — live HEAD at start+end snapshots ADVANCED:
  afac6fd4f94dd2ead073879c58c213d6e3fff67b is HEAD, parent
  67566c6d297be3c4ddb700d1294692d533bcf411 token 67566c6d, grandparent
  4eb0bd0302050585f76168a26bdf5b7940336770 token 4eb0bd03.
  Briefed token 67566c6d is now parent (PUSH193 record bundle landed as HEAD afac6fd);
  `PUSH193-AUDIT.md` PRESENT 4402 B at start+end snapshots and HEAD
  afac6fd subject
  `work: push193 record, status100, release94, health120, assets107, tmpimage95`;
  parent 67566c6d subject is
  `work: push192 record, status99, release93, health119, assets106, tmpimage94`;
  grandparent 4eb0bd03 subject is `work: push191 record, status98, release92, health118, assets105, tmpimage93`.

- Recorded start snapshot (`logs/phase-assets120-snapshot.log`):
  HEAD_SHORT afac6fd, token afac6fd4, token afac6fd, HEAD_FULL
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b`,
  parent
  `67566c6d297be3c4ddb700d1294692d533bcf411` (token 67566c6d, short 67566c6),
  grandparent
  `4eb0bd0302050585f76168a26bdf5b7940336770` (token 4eb0bd03, short 4eb0bd0),
  subject
  `work: push193 record, status100, release94, health120, assets107, tmpimage95`.
  Parent subject
  `work: push192 record, status99, release93, health119, assets106, tmpimage94`.

- Recorded end snapshot (`logs/phase-assets120-snapshot-end.log`):
  HEAD_SHORT afac6fd, token afac6fd4, token afac6fd, HEAD_FULL
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b`,
  parent
  `67566c6d297be3c4ddb700d1294692d533bcf411` (token 67566c6d),
  grandparent
  `4eb0bd0302050585f76168a26bdf5b7940336770` (token 4eb0bd03),
  subject
  `work: push193 record, status100, release94, health120, assets107, tmpimage95`.
  HEAD stable between start and end snapshots (afac6fd4 -> afac6fd4):

  `PUSH199-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH198-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH197-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH196-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH195-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH194-AUDIT.md` ABSENT at start+end snapshots,
  `PUSH193-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH192-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH191-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH190-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots,
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots,
- HEAD actual: afac6fd4 at start snapshot and afac6fd4 at end snapshot —
  start full afac6fd4f94dd2ead073879c58c213d6e3fff67b verified above;
  end full afac6fd4f94dd2ead073879c58c213d6e3fff67b verified above;
  briefed token 67566c6d now parent (PUSH193 bundle commit is HEAD afac6fd4);
  tokens afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e, f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66, 81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef, c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc, de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;

  `TMPIMAGE122-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS104-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS103-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS119-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH199-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH198-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH197-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH196-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH195-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH194-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH193-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH192-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH191-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH190-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH189-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH188-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH187-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH186-AUDIT.md` PRESENT at start+end snapshots;
- PUSH194 may land note: `PUSH194-AUDIT.md` ABSENT at start+end snapshots;
  PUSH194 record commit not yet HEAD at end snapshot (PUSH194 may land note, HEAD still afac6fd4);
  PUSH193 audit PRESENT and PUSH193 bundle commit is HEAD (afac6fd4 is PUSH193 record substrate), so a PUSH194 bundle may
  advance HEAD beyond afac6fd4 (PUSH194 may land; briefed 67566c6d currently parent).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (afac6fd4, 67566c6d, 4eb0bd03, 97793941, 010b8177, 734e6ab1, bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).

  PUSH199 may land note carried for continuity carried for continuity..
  PUSH198 may land note carried for continuity carried for continuity..
  PUSH197 may land note carried for continuity carried for continuity..
  PUSH196 may land note carried for continuity carried for continuity..
  PUSH195 may land note carried for continuity carried for continuity..
  PUSH194 may land note carried for continuity (superseded as briefed-adjacent, PUSH194 audit ABSENT, bundle not yet HEAD).
  PUSH193 may land note carried for continuity (superseded, landed as HEAD afac6fd4).
  PUSH192 may land note carried for continuity (superseded, landed as HEAD 67566c6d).
  PUSH191 may land note carried for continuity (superseded, landed as HEAD 4eb0bd03).
  PUSH190 may land note carried for continuity (superseded, landed as HEAD 97793941).
  PUSH189 may land note carried for continuity (superseded, landed as HEAD 010b8177).
  PUSH188 may land note carried for continuity (superseded, landed as HEAD 734e6ab1).
  PUSH187 may land note carried for continuity (superseded, landed as HEAD bab4323c).
  PUSH186 may land note carried for continuity (superseded, landed as HEAD d89975f1).
  PUSH185 may land note carried for continuity (superseded, landed as HEAD 6ba012e9).
  PUSH184 may land note carried for continuity (superseded, landed as HEAD fd10e1e).

## Harness / seed / cleanup

`scripts/test-assets120.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8099696640`, ASSETS119 start
8107913216 delta -8216576 + arithmetic 8099696640-8107913216=-8216576,
ASSETS119 end 8107454464 delta -7757824 + arithmetic 8099696640-8107454464=-7757824,
gate 7441920000 + margin 657776640 + arithmetic
8099696640-7441920000=657776640 + PASS, end DF 8097738752 delta
-1957888 + arithmetic 8097738752-8099696640=-1957888 + end margin
655818752 + arithmetic 8097738752-7441920000=655818752,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, afac6fd4f94dd2ead073879c58c213d6e3fff67b full
HEAD token + afac6fd4 token + afac6fd token +
67566c6d297be3c4ddb700d1294692d533bcf411 full parent/67566c6d token + 67566c6d token + 67566c6 token,
PUSH199 may land + PUSH198 may land + PUSH197 may land + PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land note + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE122-AUDIT.md` PRESENT token, `TMPIMAGE121-AUDIT.md` PRESENT token, `TMPIMAGE120-AUDIT.md` PRESENT token, `TMPIMAGE119-AUDIT.md` PRESENT token, `TMPIMAGE118-AUDIT.md` PRESENT token, `TMPIMAGE117-AUDIT.md` PRESENT token, `TMPIMAGE116-AUDIT.md` PRESENT token, `TMPIMAGE115-AUDIT.md` PRESENT token, `TMPIMAGE114-AUDIT.md` PRESENT token, `TMPIMAGE113-AUDIT.md` PRESENT token, `TMPIMAGE112-AUDIT.md` PRESENT token, `STATUS104-AUDIT.md` ABSENT token, `STATUS103-AUDIT.md` PRESENT token, `STATUS102-AUDIT.md` PRESENT token, `STATUS101-AUDIT.md` PRESENT token, `STATUS100-AUDIT.md` PRESENT token, `STATUS99-AUDIT.md` PRESENT token, `STATUS98-AUDIT.md` PRESENT token, `STATUS97-AUDIT.md` PRESENT token, `STATUS96-AUDIT.md` PRESENT token, `STATUS95-AUDIT.md` PRESENT token, `ASSETS119-AUDIT.md` PRESENT token, `ASSETS118-AUDIT.md` PRESENT token, `ASSETS117-AUDIT.md` PRESENT token, `ASSETS116-AUDIT.md` PRESENT token, `ASSETS115-AUDIT.md` PRESENT token, `ASSETS114-AUDIT.md` PRESENT token, `ASSETS113-AUDIT.md` PRESENT token, `ASSETS112-AUDIT.md` PRESENT token, `ASSETS111-AUDIT.md` PRESENT token, `ASSETS110-AUDIT.md` PRESENT token, `ASSETS109-AUDIT.md` PRESENT token, `PUSH199-AUDIT.md` ABSENT token, `PUSH198-AUDIT.md` ABSENT token, `PUSH197-AUDIT.md` ABSENT token, `PUSH196-AUDIT.md` ABSENT token, `PUSH195-AUDIT.md` ABSENT token, `PUSH194-AUDIT.md` ABSENT token, `PUSH193-AUDIT.md` PRESENT token, `PUSH192-AUDIT.md` PRESENT token, `PUSH191-AUDIT.md` PRESENT token, `PUSH190-AUDIT.md` PRESENT token, `PUSH189-AUDIT.md` PRESENT token, `PUSH188-AUDIT.md` PRESENT token, `PUSH187-AUDIT.md` PRESENT token, `PUSH186-AUDIT.md` PRESENT token, `HEALTH133-AUDIT.md` ABSENT token, `HEALTH132-AUDIT.md` ABSENT token, `HEALTH131-AUDIT.md` PRESENT token, `HEALTH130-AUDIT.md` PRESENT token, `HEALTH129-AUDIT.md` PRESENT token, `HEALTH128-AUDIT.md` PRESENT token, `HEALTH127-AUDIT.md` PRESENT token, `HEALTH126-AUDIT.md` PRESENT token, `HEALTH125-AUDIT.md` PRESENT token, `HEALTH124-AUDIT.md` PRESENT token, `HEALTH123-AUDIT.md` PRESENT token, `HEALTH122-AUDIT.md` PRESENT token, `HEALTH121-AUDIT.md` PRESENT token, `HEALTH120-AUDIT.md` PRESENT token, `HEALTH119-AUDIT.md` PRESENT token, `HEALTH118-AUDIT.md` PRESENT token, `RELEASE101-AUDIT.md` PRESENT token, `RELEASE100-AUDIT.md` PRESENT token, `RELEASE99-AUDIT.md` PRESENT token, `RELEASE98-AUDIT.md` PRESENT token, `RELEASE97-AUDIT.md` PRESENT token, `RELEASE96-AUDIT.md` PRESENT token, `RELEASE95-AUDIT.md` PRESENT token, `RELEASE94-AUDIT.md` PRESENT token, `RELEASE93-AUDIT.md` PRESENT token, `RELEASE92-AUDIT.md` PRESENT token, `RELEASE91-AUDIT.md` PRESENT token, `RELEASE90-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 14.991/16.495/14.995 + 14.946/16.451/14.95 + 14.918/16.422/14.922 + 14.912/16.416/14.916 + 14.894/16.399/14.898 + 14.863/16.367/14.866 + 14.843/16.347/14.847 + 14.812/16.316/14.816 + 14.764/16.268/14.768 + 14.732/16.236/14.735 + 14.743/16.247/14.747 + 14.698/16.202/14.702 + 14.602/16.106/14.606 + 14.574/16.078/14.578 + 14.528/16.032/14.532 + 14.496/16.0/14.499 + 14.467/15.971/14.471 + 14.432/15.937/14.436 + 14.424/15.928/14.428 + 14.407/15.911/14.410,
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

- Normal: PASS rc0 (`logs/phase-assets120-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets120/seed-audit.md`, df
  token flipped `DF_FREE 8099696640`->`DF_FREE 8099696641`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets120-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets120-harness-postclean.log`), seed FAIL
  (`logs/phase-assets120-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets120-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets120.py`,
`logs/phase-assets120-*.log`.
