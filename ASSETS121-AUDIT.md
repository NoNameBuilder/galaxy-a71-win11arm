# ASSETS121 audit — disk + out/ assets snapshot #121 (report only)

Lane ASSETS121. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets121/` (removed at end, verified absent).
Logs: `logs/phase-assets121-*.log`. Harness: `scripts/test-assets121.py`.

Sources read: `ASSETS120-AUDIT.md` (DF 8099696640 start ->
8097738752 end, margin +655818752 end,
HEAD afac6fd4 snapshot, PUSH194 may land),
`TMPIMAGE124-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B carried
unchanged via TMPIMAGE102/ASSETS120),
`STATUS104-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane; STATUS105 ABSENT).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets121-snapshot.log`, rc0, scratch
`tmp/phase-assets121/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets121-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets121-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T06:04:14.404504+02:00 start,
2026-12-12T06:04:55.724513+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS120; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets121-snapshot.log`):
DF_FREE 8090972160

Arithmetic: 8090972160-8099696640=-8724480
Arithmetic: 8090972160-8097738752=-6766592
Arithmetic: 8090972160-8096612352=-5640192
Arithmetic: 8090972160-8107913216=-16941056
Arithmetic: 8090972160-8107454464=-16482304
Arithmetic: 8090972160-8106909696=-15937536
Arithmetic: 8090972160-8110493696=-19521536
Arithmetic: 8090972160-8109654016=-18681856
Arithmetic: 8090972160-8114003968=-23031808
Arithmetic: 8090972160-8113778688=-22806528
Arithmetic: 8090972160-8120250368=-29278208
Arithmetic: 8090972160-8120197120=-29224960
Arithmetic: 8090972160-8129691648=-38719488
Arithmetic: 8090972160-8124850176=-33878016
Arithmetic: 8090972160-8134885376=-43913216
Arithmetic: 8090972160-8134713344=-43741184
Arithmetic: 8090972160-8144498688=-53526528
Arithmetic: 8090972160-8144228352=-53256192
Arithmetic: 8090972160-8146513920=-55541760
Arithmetic: 8090972160-8146345984=-55373824
Arithmetic: 8090972160-8157057024=-66084864
Arithmetic: 8090972160-8156082176=-65110016
Arithmetic: 8090972160-8159399936=-68427776
Arithmetic: 8090972160-8158867456=-67895296
Arithmetic: 8090972160-8168980480=-78008320
Arithmetic: 8090972160-8172650496=-81678336
Arithmetic: 8090972160-8174690304=-83718144
Arithmetic: 8090972160-8174174208=-83202048
Arithmetic: 8090972160-8180285440=-89313280
Arithmetic: 8090972160-8178036736=-87064576
Arithmetic: 8090972160-8189480960=-98508800
Arithmetic: 8090972160-8188452864=-97480704
Arithmetic: 8090972160-8192868352=-101896192
Arithmetic: 8090972160-8195878912=-104906752
Arithmetic: 8090972160-8200982528=-110010368
Arithmetic: 8090972160-8192176128=-101203968
Arithmetic: 8090972160-8207802368=-116830208
Arithmetic: 8090972160-8206319616=-115347456
Arithmetic: 8090972160-8214323200=-123351040
Arithmetic: 8090972160-8214110208=-123138048
Arithmetic: 8090972160-8226762752=-135790592
Arithmetic: 8090972160-8224411648=-133439488
Arithmetic: 8090972160-8238333952=-147361792
Arithmetic: 8090972160-8232910848=-141938688
Arithmetic: 8090972160-8245518336=-154546176
Arithmetic: 8090972160-8241876992=-150904832
Arithmetic: 8090972160-8247971840=-156999680
Arithmetic: 8090972160-8245596160=-154624000
Arithmetic: 8090972160-8225357824=-134385664
Arithmetic: 8090972160-8256729088=-165756928
Arithmetic: 8090972160-8269012992=-178040832
Arithmetic: 8090972160-8262897664=-171925504
Arithmetic: 8090972160-8267870208=-176898048
Arithmetic: 8090972160-8267149312=-176177152
Arithmetic: 8090972160-8272089088=-181116928
Arithmetic: 8090972160-8271847424=-180875264
Arithmetic: 8090972160-8273739776=-182767616
Arithmetic: 8090972160-8273690624=-182718464
Arithmetic: 8090972160-8288169984=-197197824
Arithmetic: 8090972160-8288092160=-197120000
Arithmetic: 8090972160-8293601280=-202629120
Arithmetic: 8090972160-8260710400=-169738240
Arithmetic: 8090972160-8227926016=-136953856
Arithmetic: 8090972160-8211337216=-120365056
Arithmetic: 8090972160-8185745408=-94773248
Arithmetic: 8090972160-7441920000=649052160
Arithmetic: 8092643328-8090972160=1671168
Arithmetic: 8092643328-7441920000=650723328
Arithmetic: 8092643328-8099696640=-7053312
Arithmetic: 8092643328-8097738752=-5095424
Arithmetic: 8092643328-8096612352=-3969024
Arithmetic: 8092643328-8107913216=-15269888
Arithmetic: 8092643328-8107454464=-14811136
Arithmetic: 8092643328-8106909696=-14266368
Arithmetic: 8092643328-8110493696=-17850368
Arithmetic: 8092643328-8109654016=-17010688
Arithmetic: 356787644-356787644=0

| ASSETS121 now (start snapshot) | 8090972160 | — |
| ASSETS121 end snapshot | 8092643328 | 1671168 |
| ASSETS121 vs 120 start baseline | 8099696640 | -8724480 |
| ASSETS121 vs 120 end baseline | 8097738752 | -6766592 |
| ASSETS121 vs TMPIMAGE123 probe baseline | 8096612352 | -5640192 |
| ASSETS121 vs 119 start baseline | 8107913216 | -16941056 |
| ASSETS121 vs 119 end baseline | 8107454464 | -16482304 |
| ASSETS121 vs TMPIMAGE122 probe baseline | 8106909696 | -15937536 |
| ASSETS121 vs 118 start baseline | 8110493696 | -19521536 |
| ASSETS121 vs 118 end baseline | 8109654016 | -18681856 |
| ASSETS121 vs 117 start baseline | 8114003968 | -23031808 |
| ASSETS121 vs 117 end baseline | 8113778688 | -22806528 |
| ASSETS121 vs 116 start baseline | 8120250368 | -29278208 |
| ASSETS121 vs 116 end baseline | 8120197120 | -29224960 |
| ASSETS121 vs 115 start baseline | 8129691648 | -38719488 |
| ASSETS121 vs 115 end baseline | 8124850176 | -33878016 |
| ASSETS121 vs 114 start baseline | 8134885376 | -43913216 |
| ASSETS121 vs 114 end baseline | 8134713344 | -43741184 |
| ASSETS121 vs 113 start baseline | 8144498688 | -53526528 |
| ASSETS121 vs 113 end baseline | 8144228352 | -53256192 |
| ASSETS121 vs 112 start baseline | 8146513920 | -55541760 |
| ASSETS121 vs 112 end baseline | 8146345984 | -55373824 |
| ASSETS121 vs 111 start baseline | 8157057024 | -66084864 |
| ASSETS121 vs 111 end baseline | 8156082176 | -65110016 |
| ASSETS121 vs 110 start baseline | 8159399936 | -68427776 |
| ASSETS121 vs 110 end baseline | 8158867456 | -67895296 |
| ASSETS121 vs 109 start baseline | 8168980480 | -78008320 |
| ASSETS121 vs 109 end baseline | 8172650496 | -81678336 |
| ASSETS121 vs 108 start baseline | 8174690304 | -83718144 |
| ASSETS121 vs 108 end baseline | 8174174208 | -83202048 |
| ASSETS121 vs 107 start baseline | 8180285440 | -89313280 |
| ASSETS121 vs 107 end baseline | 8178036736 | -87064576 |
| ASSETS121 vs 106 start baseline | 8189480960 | -98508800 |
| ASSETS121 vs 106 end baseline | 8188452864 | -97480704 |
| ASSETS121 vs 105 start baseline | 8192868352 | -101896192 |
| ASSETS121 vs 105 end baseline | 8195878912 | -104906752 |
| ASSETS121 vs 104 start baseline | 8200982528 | -110010368 |
| ASSETS121 vs 104 end baseline | 8192176128 | -101203968 |
| ASSETS121 vs 103 start baseline | 8207802368 | -116830208 |
| ASSETS121 vs 103 end baseline | 8206319616 | -115347456 |
| ASSETS121 vs 102 start baseline | 8214323200 | -123351040 |
| ASSETS121 vs 102 end baseline | 8214110208 | -123138048 |
| ASSETS121 vs 101 start baseline | 8226762752 | -135790592 |
| ASSETS121 vs 101 end baseline | 8224411648 | -133439488 |
| ASSETS121 vs 100 start baseline | 8238333952 | -147361792 |
| ASSETS121 vs 100 end baseline | 8232910848 | -141938688 |
| ASSETS121 vs 99 start baseline | 8245518336 | -154546176 |
| ASSETS121 vs 99 end baseline | 8241876992 | -150904832 |
| ASSETS121 vs 98 start baseline | 8247971840 | -156999680 |
| ASSETS121 vs 98 end baseline | 8245596160 | -154624000 |
| ASSETS121 vs 97 start baseline | 8225357824 | -134385664 |
| ASSETS121 vs 97 end baseline | 8256729088 | -165756928 |
| ASSETS121 vs 96 start baseline | 8269012992 | -178040832 |
| ASSETS121 vs 96 end baseline | 8262897664 | -171925504 |
| ASSETS121 vs 95 start baseline | 8267870208 | -176898048 |
| ASSETS121 vs 95 end baseline | 8267149312 | -176177152 |
| ASSETS121 vs 94 start baseline | 8272089088 | -181116928 |
| ASSETS121 vs 94 end baseline | 8271847424 | -180875264 |
| ASSETS121 vs 93 start baseline | 8273739776 | -182767616 |
| ASSETS121 vs 93 end baseline | 8273690624 | -182718464 |
| ASSETS121 vs 92 start baseline | 8288169984 | -197197824 |
| ASSETS121 vs 92 end baseline | 8288092160 | -197120000 |
| ASSETS121 vs 91 start baseline | 8293601280 | -202629120 |
| ASSETS121 vs 91 end baseline | 8260710400 | -169738240 |
| ASSETS121 vs TMPIMAGE100 probe baseline | 8227926016 | -136953856 |
| ASSETS121 vs TMPIMAGE102 probe baseline | 8211337216 | -120365056 |
| ASSETS121 vs TMPIMAGE107 probe baseline | 8185745408 | -94773248 |
| Build gate | 7441920000 | +649052160 margin now |

Gate verdict: live free 8090972160 B ≥ 7441920000 B build gate — PASS,
margin +649052160 B. Vs ASSETS120 start 8099696640: -8724480 B
(margin +657776640 at its start); vs ASSETS120 end
8097738752: -6766592 B (margin +655818752 at its end).

All baselines: 120 start margin +657776640; 120 end margin +655818752; TMPIMAGE123 probe margin +654692352; 119 start margin +665993216; 119 end margin +665534464; TMPIMAGE122 probe margin +664989696; 118 start margin +668573696; 118 end margin +667734016; 117 start margin +672083968; 117 end margin +671858688; 116 start margin +678330368; 116 end margin +678277120; 115 start margin +687771648; 115 end margin +682930176; 114 start margin +692965376; 114 end margin +692793344; 113 start margin +702578688; 113 end margin +702308352; 112 start margin +704593920; 112 end margin +704425984; 111 start margin +715137024; 111 end margin +714162176; 110 start margin +717479936; 110 end margin +716947456; 109 start margin +727060480; 109 end margin +730730496; 108 start margin +732770304; 108 end margin +732254208; 107 start margin +738365440; 107 end margin +736116736; 106 start margin +747560960; 106 end margin +746532864; 105 start margin +750948352; 105 end margin +753958912; 104 start margin +759062528; 104 end margin +750256128; 103 start margin +765882368; 103 end margin +764399616; 102 start margin +772403200; 102 end margin +772190208; 101 start margin +784842752; 101 end margin +782491648; 100 start margin +796413952; 100 end margin +790990848; 99 start margin +803598336; 99 end margin +799956992; 98 start margin +806051840; 98 end margin +803676160; 97 start margin +783437824; 97 end margin +814809088; 96 start margin +827092992; 96 end margin +820977664; 95 start margin +825950208; 95 end margin +825229312; 94 start margin +830169088; 94 end margin +829927424; 93 start margin +831819776; 93 end margin +831770624; 92 start margin +846249984; 92 end margin +846172160; 91 start margin +851681280; 91 end margin +818790400; TMPIMAGE100 probe margin +786006016; TMPIMAGE102 probe margin +769417216; TMPIMAGE107 probe margin +743825408.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8090972160 -> 8092643328 1671168 B, still PASS
margin +650723328 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS97 showed 8225357824->8256729088 rebound observed;
ASSETS105 showed 8192868352->8195878912 rebound —
single snapshots not growth evidence, use series.
Margin ~655MB declining series carried (ASSETS120 end +655818752);
this lane ~649052160 B ~649MB start / ~650723328 B ~651MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets121-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS120 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS120 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS120 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE124/STATUS104 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS120).

Live names at start snapshot (exact, `logs/phase-assets121-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS120/TMPIMAGE123. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets121-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS120 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE123,
now (2026-12-12T06:04+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE102/ASSETS120, not re-measured this lane).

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
at this lane start 14.373/15.877/14.377h remaining;
at this lane end 14.361/15.866/14.365h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE124 sibling (this lane — absent start+end):
TMPIMAGE124/STATUS104/ASSETS120 sibling lines follow in section 3 lists below.

`TMPIMAGE124-AUDIT.md` ABSENT at start+end snapshots.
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
`STATUS104-AUDIT.md` PRESENT at start+end snapshots (50187 B).
`STATUS103-AUDIT.md` PRESENT at start+end snapshots (47490 B).
`STATUS102-AUDIT.md` PRESENT at start+end snapshots (46064 B).
`STATUS101-AUDIT.md` PRESENT at start+end snapshots (45560 B).
`STATUS100-AUDIT.md` PRESENT at start+end snapshots (43872 B).
`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B).
`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B).
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).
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
`PUSH195-AUDIT.md` ABSENT at start+end snapshots.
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
`HEALTH132-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH131-AUDIT.md` PRESENT at start+end snapshots (22511 B).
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

- Lane-start briefed token: HEAD afac6fd4 per ASSETS120 (PUSH194 may land) — live HEAD at start snapshot afac6fd4, ADVANCED before end snapshot to 2833b38d51106d1894d5cb548f5fa50b9e0f9c24:
  parent afac6fd4f94dd2ead073879c58c213d6e3fff67b token afac6fd4, grandparent
  67566c6d297be3c4ddb700d1294692d533bcf411 token 67566c6d.
  Briefed token afac6fd4 is now parent (PUSH194 record bundle landed as HEAD 2833b38d);
  `PUSH194-AUDIT.md` PRESENT 4331 B at start+end snapshots and HEAD 2833b38d subject
  `work: push194 record, status101, release95, health121, assets108, tmpimage96`;
  parent afac6fd4 subject is
  `work: push193 record, status100, release94, health120, assets107, tmpimage95`;
  grandparent 67566c6d subject is `work: push192 record, status99, release93, health119, assets106, tmpimage94`.

- Recorded start snapshot (`logs/phase-assets121-snapshot.log`):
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

- Recorded end snapshot (`logs/phase-assets121-snapshot-end.log`):
  HEAD_SHORT 2833b38, token 2833b38d, token 2833b38, HEAD_FULL
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`,
  parent
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b` (token afac6fd4),
  grandparent
  `67566c6d297be3c4ddb700d1294692d533bcf411` (token 67566c6d),
  subject
  `work: push194 record, status101, release95, health121, assets108, tmpimage96`.
  HEAD ADVANCED between start and end snapshots (afac6fd4 -> 2833b38d, PUSH194 landed mid-lane):

`TMPIMAGE124-AUDIT.md` ABSENT at start+end snapshots.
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
`STATUS104-AUDIT.md` PRESENT at start+end snapshots (50187 B).
`STATUS103-AUDIT.md` PRESENT at start+end snapshots (47490 B).
`STATUS102-AUDIT.md` PRESENT at start+end snapshots (46064 B).
`STATUS101-AUDIT.md` PRESENT at start+end snapshots (45560 B).
`STATUS100-AUDIT.md` PRESENT at start+end snapshots (43872 B).
`STATUS99-AUDIT.md` PRESENT at start+end snapshots (42598 B).
`STATUS98-AUDIT.md` PRESENT at start+end snapshots (44303 B).
`STATUS97-AUDIT.md` PRESENT at start+end snapshots (47435 B).
`STATUS96-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS95-AUDIT.md` PRESENT at start+end snapshots (44567 B).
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
`PUSH195-AUDIT.md` ABSENT at start+end snapshots.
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
`HEALTH132-AUDIT.md` ABSENT at start+end snapshots.
`HEALTH131-AUDIT.md` PRESENT at start+end snapshots (22511 B).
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
- HEAD actual: afac6fd4 at start snapshot and 2833b38d at end snapshot —
  start full afac6fd4f94dd2ead073879c58c213d6e3fff67b verified above;
  end full 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 verified above;
  briefed token afac6fd4 now parent (PUSH194 bundle commit is HEAD 2833b38d);
  tokens 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e, f126b665e9719c4106ae0d35727b0cf772b92724, f126b665, f126b66, 81a61ef697866bde912abf4cabe3df993bfe2d26, 81a61ef6, 81a61ef, c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, c10d4bc4, c10d4bc, de3948362bd730439c2c831342b6714c22606d04, de394836, de39483 carried;

- PUSH195 may land note: `PUSH195-AUDIT.md` ABSENT at start+end snapshots;
  PUSH195 record commit not yet HEAD at end snapshot (PUSH195 may land note, HEAD now 2833b38d);
  PUSH194 audit PRESENT and PUSH194 bundle commit is HEAD (2833b38d is PUSH194 record substrate), so a PUSH195 bundle may
  advance HEAD beyond 2833b38d (PUSH195 may land; briefed afac6fd4 at lane start, now parent).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (2833b38d, afac6fd4, 67566c6d, 4eb0bd03, 97793941, 010b8177, 734e6ab1, bab4323c, d89975f1, 6ba012e9, fd10e1ea, f126b665, 81a61ef6, c10d4bc4, de394836 + full forms).

  PUSH200 may land note carried for continuity.
  PUSH199 may land note carried for continuity.
  PUSH198 may land note carried for continuity.
  PUSH197 may land note carried for continuity.
  PUSH196 may land note carried for continuity.
  PUSH195 may land note carried for continuity (briefed-adjacent, PUSH195 audit ABSENT, bundle not yet HEAD).
  PUSH194 may land note carried for continuity (superseded, landed as HEAD 2833b38d).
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

`scripts/test-assets121.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8090972160`, ASSETS120 start
8099696640 delta -8724480 + arithmetic 8090972160-8099696640=-8724480,
ASSETS120 end 8097738752 delta -6766592 + arithmetic 8090972160-8097738752=-6766592,
gate 7441920000 + margin 649052160 + arithmetic
8090972160-7441920000=649052160 + PASS, end DF 8092643328 delta
1671168 + arithmetic 8092643328-8090972160=1671168 + end margin
650723328 + arithmetic 8092643328-7441920000=650723328,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 full
HEAD token + 2833b38d token + 2833b38 token +
afac6fd4f94dd2ead073879c58c213d6e3fff67b full parent/afac6fd4 token + afac6fd4 token + afac6fd token,
PUSH200 may land + PUSH199 may land + PUSH198 may land + PUSH197 may land + PUSH196 may land + PUSH195 may land + PUSH194 may land + PUSH193 may land + PUSH192 may land + PUSH191 may land + PUSH190 may land + PUSH189 may land + PUSH188 may land note + PUSH187 may land note + PUSH186 may land note + PUSH185 may land note + PUSH184 may land note,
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

- Normal: PASS rc0 (`logs/phase-assets121-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets121/seed-audit.md`, df
  token flipped `DF_FREE 8090972160`->`DF_FREE 8090972161`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets121-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets121-harness-postclean.log`), seed FAIL
  (`logs/phase-assets121-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets121-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets121.py`,
`logs/phase-assets121-*.log`.
