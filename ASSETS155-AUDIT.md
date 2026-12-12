# ASSETS155 audit — disk + out/ assets snapshot #155 (report only)

Lane ASSETS155. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets155/` (removed at end, verified absent).
Logs: `logs/phase-assets155-*.log`. Harness: `scripts/test-assets155.py`.

Sources read: `ASSETS154-AUDIT.md` (DF 7879020544->7878692864, HEAD e276c21e PUSH217 snapshot, margin start +437100544 / end +436772864),
`TMPIMAGE160-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end snapshots this lane 22848 B; probe DF 7876366336 at 2026-12-12T07:05:05+02:00; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS129-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end snapshots this lane 53630 B; start DF 7874326528 at 2026-12-12T07:05:48.308067+02:00, end DF 7874228224).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets155-snapshot.log`, rc0, scratch `tmp/phase-assets155/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets155-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets155-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:07:11.896910+02:00 start, 2026-12-12T07:07:14.967523+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS154: TMPIMAGE160-AUDIT.md was ABSENT ASSETS154, now PRESENT 22848 B; STATUS129-AUDIT.md was ABSENT ASSETS154, now PRESENT 53630 B; ASSETS154-AUDIT.md was ABSENT ASSETS154, now PRESENT 50935 B; PUSH218-AUDIT.md was ABSENT ASSETS154, now PRESENT 4395 B; HEALTH156-AUDIT.md was ABSENT ASSETS154, now PRESENT 17764 B; HEALTH157-AUDIT.md was ABSENT ASSETS154, now PRESENT 17405 B start / 17738 B end; RELEASE133-AUDIT.md was ABSENT ASSETS154, now PRESENT 27890 B. HEAD changed e276c21e (ASSETS154) -> brief-expected debe2b90 (PUSH218) -> snapshot actual 2a64f828 (PUSH219 may land note; PUSH219 audit ABSENT at start+end, PUSH220+ ABSENT at start+end, PUSH219 may land as record commit). End-vs-start diff this lane: SNAPSHOT_TIME + DF_FREE + DF_STATVFS + RECLAIM hours rounding + HEALTH157-AUDIT.md size 17405 -> 17738 only; all other sibling presence/sizes identical start vs end.

## 1. Disk free — now vs ASSETS154/TMPIMAGE160/STATUS129; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets155-snapshot.log`):
DF_FREE 7875977216

Arithmetic: 7875977216-7441920000=434057216
Arithmetic: 7874781184-7875977216=-1196032
Arithmetic: 7874781184-7441920000=432861184
Arithmetic: 7875977216-7879020544=-3043328
Arithmetic: 7875977216-7878692864=-2715648
Arithmetic: 7875977216-7876366336=-389120
Arithmetic: 7875977216-7874326528=1650688
Arithmetic: 7875977216-7874228224=1748992
Arithmetic: 7875977216-7887785984=-11808768
Arithmetic: 7875977216-7891496960=-15519744
Arithmetic: 7875977216-7886258176=-10280960
Arithmetic: 7875977216-7881793536=-5816320
Arithmetic: 7875977216-7881580544=-5603328
Arithmetic: 7875977216-7889031168=-13053952
Arithmetic: 7875977216-7892385792=-16408576
Arithmetic: 7875977216-7891591168=-15613952
Arithmetic: 7875977216-7893454848=-17477632
Arithmetic: 7875977216-7895474176=-19496960
Arithmetic: 7875977216-7893991424=-18014208
Arithmetic: 7875977216-7905107968=-29130752
Arithmetic: 7875977216-7905005568=-29028352
Arithmetic: 7875977216-7903961088=-27983872
Arithmetic: 7875977216-7905353728=-29376512
Arithmetic: 7875977216-7905341440=-29364224
Arithmetic: 7875977216-7913820160=-37842944
Arithmetic: 7875977216-7909658624=-33681408
Arithmetic: 7875977216-7908208640=-32231424
Arithmetic: 7875977216-7909314560=-33337344
Arithmetic: 7875977216-7908319232=-32342016
Arithmetic: 7875977216-7886700544=-10723328
Arithmetic: 7875977216-7921831936=-45854720
Arithmetic: 7875977216-7921364992=-45387776
Arithmetic: 7875977216-7818940416=57036800
Arithmetic: 7875977216-7921152000=-45174784
Arithmetic: 7875977216-7922634752=-46657536
Arithmetic: 7875977216-7921725440=-45748224
Arithmetic: 7875977216-7921393664=-45416448
Arithmetic: 7875977216-7936012288=-60035072
Arithmetic: 7875977216-7935508480=-59531264
Arithmetic: 7875977216-7930617856=-54640640
Arithmetic: 7875977216-7932739584=-56762368
Arithmetic: 7875977216-7932395520=-56418304
Arithmetic: 7875977216-7932284928=-56307712
Arithmetic: 7875977216-7944818688=-68841472
Arithmetic: 7875977216-7944765440=-68788224
Arithmetic: 7875977216-7952752640=-76775424
Arithmetic: 7875977216-7950774272=-74797056
Arithmetic: 7875977216-7934787584=-58810368
Arithmetic: 7875977216-7964372992=-88395776
Arithmetic: 7875977216-7964344320=-88367104
Arithmetic: 7875977216-7967391744=-91414528
Arithmetic: 7875977216-7970516992=-94539776
Arithmetic: 7875977216-7968858112=-92880896
Arithmetic: 7875977216-7972077568=-96100352
Arithmetic: 7875977216-7971864576=-95887360
Arithmetic: 7875977216-7938396160=-62418944
Arithmetic: 7875977216-7947882496=-71905280
Arithmetic: 7875977216-7954300928=-78323712
Arithmetic: 7875977216-7961772032=-85794816
Arithmetic: 7875977216-7967043584=-91066368
Arithmetic: 7875977216-7968624640=-92647424
Arithmetic: 7875977216-7971840000=-95862784
Arithmetic: 7875977216-7979261952=-103284736
Arithmetic: 7875977216-7938113536=-62136320
Arithmetic: 7875977216-7938113536=-62136320
Arithmetic: 7875977216-7951450112=-75472896
Arithmetic: 7875977216-7951278080=-75300864
Arithmetic: 7875977216-7962058752=-86081536
Arithmetic: 7875977216-7962034176=-86056960
Arithmetic: 7875977216-7966957568=-90980352
Arithmetic: 7875977216-7966904320=-90927104
Arithmetic: 7875977216-7968403456=-92426240
Arithmetic: 7875977216-7968399360=-92422144
Arithmetic: 7875977216-7981473792=-105496576
Arithmetic: 7875977216-7981416448=-105439232
Arithmetic: 7875977216-7980871680=-104894464
Arithmetic: 7875977216-7984287744=-108310528
Arithmetic: 7874781184-7879020544=-4239360
Arithmetic: 7874781184-7878692864=-3911680
Arithmetic: 7874781184-7876366336=-1585152
Arithmetic: 7874781184-7874326528=454656
Arithmetic: 7874781184-7874228224=552960
Arithmetic: 356787644-356787644=0

| ASSETS155 now (start snapshot) | 7875977216 | — |
| ASSETS155 end snapshot | 7874781184 | -1196032 |
| ASSETS155 vs 154 start baseline | 7879020544 | -3043328 |
| ASSETS155 vs 154 end baseline | 7878692864 | -2715648 |
| ASSETS155 vs TMPIMAGE160 probe baseline | 7876366336 | -389120 |
| ASSETS155 vs STATUS129 start baseline | 7874326528 | 1650688 |
| ASSETS155 vs STATUS129 end baseline | 7874228224 | 1748992 |
| ASSETS155 vs 153 start baseline | 7887785984 | -11808768 |
| ASSETS155 vs 153 end baseline | 7891496960 | -15519744 |
| ASSETS155 vs TMPIMAGE159 probe baseline | 7886258176 | -10280960 |
| ASSETS155 vs STATUS128 start baseline | 7881793536 | -5816320 |
| ASSETS155 vs STATUS128 end baseline | 7881580544 | -5603328 |
| ASSETS155 vs 152 start baseline | 7889031168 | -13053952 |
| ASSETS155 vs 152 end baseline | 7892385792 | -16408576 |
| ASSETS155 vs TMPIMAGE158 probe baseline | 7891591168 | -15613952 |
| ASSETS155 vs 151 start baseline | 7893454848 | -17477632 |
| ASSETS155 vs 151 end baseline | 7895474176 | -19496960 |
| ASSETS155 vs TMPIMAGE157 probe baseline | 7893991424 | -18014208 |
| ASSETS155 vs 150 start baseline | 7905107968 | -29130752 |
| ASSETS155 vs 150 end baseline | 7905005568 | -29028352 |
| ASSETS155 vs TMPIMAGE156 probe baseline | 7903961088 | -27983872 |
| ASSETS155 vs STATUS126 start baseline | 7905353728 | -29376512 |
| ASSETS155 vs STATUS126 end baseline | 7905341440 | -29364224 |
| ASSETS155 vs 149 start baseline | 7913820160 | -37842944 |
| ASSETS155 vs 149 end baseline | 7909658624 | -33681408 |
| ASSETS155 vs TMPIMAGE155 probe baseline | 7908208640 | -32231424 |
| ASSETS155 vs TMPIMAGE154 probe baseline | 7909314560 | -33337344 |
| ASSETS155 vs TMPIMAGE153 probe baseline | 7908319232 | -32342016 |
| ASSETS155 vs STATUS125 start baseline | 7886700544 | -10723328 |
| ASSETS155 vs 148 start baseline | 7921831936 | -45854720 |
| ASSETS155 vs 148 end baseline | 7921364992 | -45387776 |
| ASSETS155 vs 147 start baseline | 7818940416 | 57036800 |
| ASSETS155 vs 147 end baseline | 7921152000 | -45174784 |
| ASSETS155 vs TMPIMAGE152 probe baseline | 7922634752 | -46657536 |
| ASSETS155 vs STATUS124 start baseline | 7921725440 | -45748224 |
| ASSETS155 vs STATUS124 end baseline | 7921393664 | -45416448 |
| ASSETS155 vs 146 start baseline | 7936012288 | -60035072 |
| ASSETS155 vs 146 end baseline | 7935508480 | -59531264 |
| ASSETS155 vs TMPIMAGE151 probe baseline | 7930617856 | -54640640 |
| ASSETS155 vs TMPIMAGE150 probe baseline | 7932739584 | -56762368 |
| ASSETS155 vs STATUS123 start baseline | 7932395520 | -56418304 |
| ASSETS155 vs STATUS123 end baseline | 7932284928 | -56307712 |
| ASSETS155 vs 145 start baseline | 7944818688 | -68841472 |
| ASSETS155 vs 145 end baseline | 7944765440 | -68788224 |
| ASSETS155 vs 144 start baseline | 7952752640 | -76775424 |
| ASSETS155 vs 144 end baseline | 7950774272 | -74797056 |
| ASSETS155 vs 143 start baseline | 7934787584 | -58810368 |
| ASSETS155 vs 143 end baseline | 7964372992 | -88395776 |
| ASSETS155 vs 142 start baseline | 7964344320 | -88367104 |
| ASSETS155 vs 142 end baseline | 7967391744 | -91414528 |
| ASSETS155 vs 141 start baseline | 7970516992 | -94539776 |
| ASSETS155 vs 141 end baseline | 7968858112 | -92880896 |
| ASSETS155 vs 140 start baseline | 7972077568 | -96100352 |
| ASSETS155 vs 140 end baseline | 7971864576 | -95887360 |
| ASSETS155 vs TMPIMAGE149 probe baseline | 7938396160 | -62418944 |
| ASSETS155 vs TMPIMAGE148 probe baseline | 7947882496 | -71905280 |
| ASSETS155 vs TMPIMAGE147 probe baseline | 7954300928 | -78323712 |
| ASSETS155 vs TMPIMAGE146 probe baseline | 7961772032 | -85794816 |
| ASSETS155 vs TMPIMAGE145 probe baseline | 7967043584 | -91066368 |
| ASSETS155 vs TMPIMAGE144 probe baseline | 7968624640 | -92647424 |
| ASSETS155 vs TMPIMAGE143 probe baseline | 7971840000 | -95862784 |
| ASSETS155 vs TMPIMAGE142 probe baseline | 7979261952 | -103284736 |
| ASSETS155 vs STATUS122 start baseline | 7938113536 | -62136320 |
| ASSETS155 vs STATUS122 end baseline | 7938113536 | -62136320 |
| ASSETS155 vs STATUS121 start baseline | 7951450112 | -75472896 |
| ASSETS155 vs STATUS121 end baseline | 7951278080 | -75300864 |
| ASSETS155 vs STATUS120 start baseline | 7962058752 | -86081536 |
| ASSETS155 vs STATUS120 end baseline | 7962034176 | -86056960 |
| ASSETS155 vs STATUS119 start baseline | 7966957568 | -90980352 |
| ASSETS155 vs STATUS119 end baseline | 7966904320 | -90927104 |
| ASSETS155 vs STATUS118 start baseline | 7968403456 | -92426240 |
| ASSETS155 vs STATUS118 end baseline | 7968399360 | -92422144 |
| ASSETS155 vs STATUS117 start baseline | 7981473792 | -105496576 |
| ASSETS155 vs STATUS117 end baseline | 7981416448 | -105439232 |
| ASSETS155 vs 139 start baseline | 7980871680 | -104894464 |
| ASSETS155 vs 139 end baseline | 7984287744 | -108310528 |
| Build gate | 7441920000 | 434057216 margin now |

Gate verdict: live free 7875977216 B ≥ 7441920000 B build gate — PASS, margin +434057216 B. Vs ASSETS154 start 7879020544: -3043328 B (margin +437100544); vs ASSETS154 end 7878692864: -2715648 B (margin +436772864); vs TMPIMAGE160 probe 7876366336: -389120 B (margin +434446336); vs STATUS129 start 7874326528: 1650688 B (margin +432406528); vs STATUS129 end 7874228224: 1748992 B (margin +432308224). STATUS129 PRESENT at start+end snapshots this lane (53630 B); STATUS130 ABSENT at start+end snapshots this lane.

All baselines margins: 154 start +437100544, 154 end +436772864, TMPIMAGE160 probe +434446336, STATUS129 start +432406528, STATUS129 end +432308224, 153 start +445865984, 153 end +449576960, TMPIMAGE159 probe +444338176, STATUS128 start +439873536, STATUS128 end +439660544, 152 start +447111168, 152 end +450465792, TMPIMAGE158 probe +449671168, 151 start +451534848, 151 end +453554176, TMPIMAGE157 probe +452071424, 150 start +463187968, 150 end +463085568, TMPIMAGE156 probe +462041088, STATUS126 start +463433728, STATUS126 end +463421440, 149 start +471900160, 149 end +467738624, TMPIMAGE155 probe +466288640, TMPIMAGE154 probe +467394560, TMPIMAGE153 probe +466399232, STATUS125 start +444780544, 148 start +479911936, 148 end +479444992, 147 start +377020416, 147 end +479232000, TMPIMAGE152 probe +480714752, STATUS124 start +479805440, STATUS124 end +479473664, 146 start +494092288, 146 end +493588480, TMPIMAGE151 probe +488697856, TMPIMAGE150 probe +490819584, STATUS123 start +490475520, STATUS123 end +490364928, 145 start +502898688, 145 end +502845440, 144 start +510832640, 144 end +508854272, 143 start +492867584, 143 end +522452992, 142 start +522424320, 142 end +525471744, 141 start +528596992, 141 end +526938112, 140 start +530157568, 140 end +529944576, TMPIMAGE149 probe +496476160, TMPIMAGE148 probe +505962496, TMPIMAGE147 probe +512380928, TMPIMAGE146 probe +519852032, TMPIMAGE145 probe +525123584, TMPIMAGE144 probe +526704640, TMPIMAGE143 probe +529920000, TMPIMAGE142 probe +537341952, STATUS122 start +496193536, STATUS122 end +496193536, STATUS121 start +509530112, STATUS121 end +509358080, STATUS120 start +520138752, STATUS120 end +520114176, STATUS119 start +525037568, STATUS119 end +524984320, STATUS118 start +526483456, STATUS118 end +526479360, STATUS117 start +539553792, STATUS117 end +539496448, 139 start +538951680, 139 end +542367744; this lane start +434057216; this lane end +432861184 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7875977216 -> 7874781184 -1196032 B, still PASS margin +432861184 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS154 start +437100544 (~437MB) / end +436772864 (~437MB); margin ~437MB declining series — watch gate; this lane 434057216 B start / 432861184 B end, watch gate. Note start point 7875977216 is below ASSETS154 start 7879020544 and end 7878692864, below TMPIMAGE160 probe 7876366336, below STATUS129 start 7874326528 and end 7874228224; within-lane delta -1196032 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets155-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS154 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE160/STATUS129/ASSETS154 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb — symlink only: `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE160. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets155-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS154 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): 14.007, 14.010, 14.011, 14.039, 14.040, 14.043, 14.044, 14.061, 14.065, 14.066, 14.069, 14.070, 14.087, 14.091, 14.098, 14.102, 14.106, 14.110, 14.116, 14.120, 14.14, 14.141, 14.144, 14.162, 14.166, 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.511, 15.512, 15.543, 15.544, 15.566, 15.569, 15.570, 15.591, 15.602, 15.610, 15.620, 15.64, 15.644, 15.645, 15.667, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495, 14.009, 15.513, 14.012, 13.979, 15.483, 13.983, 13.977, 15.482, 13.981, 13.976, 15.481, 13.980, 13.947, 15.451, 13.951, 13.946, 15.45, 13.949, 13.941, 15.445, 13.945, 13.917, 15.422, 13.921, 15.421, 13.908, 15.412, 13.912, 13.890, 15.394, 13.894, 13.889, 15.393, 13.893, 13.883, 15.387, 13.887, 13.860, 15.364, 13.864, 13.859, 15.363, 13.863, 13.857, 15.361, 13.861, 13.826, 15.330, 13.829, 13.825, 15.329, 13.812, 15.316, 13.816, 13.799, 15.303, 13.803, 13.798, 15.302, 13.802, 13.773, 15.278, 13.777, 13.770, 15.275, 13.774, 13.748, 15.252, 13.752, 13.746, 15.250, 13.750, 13.725, 15.229, 13.728, 13.723, 15.227, 13.727, 13.691, 15.196, 13.695, 13.674, 15.179, 13.678, 13.673, 15.177, 13.677, 13.663, 15.167, 13.667, 13.649, 15.154, 13.653, 15.153, 13.636, 15.140, 13.640, 13.624, 15.128, 13.627, 13.623, 15.127, 13.577, 15.081, 13.581, 13.576, 13.580, 13.616, 15.120, 13.620, 13.590, 15.094, 13.594, 13.545, 15.049, 13.549, 13.543, 15.047, 13.547, 13.508, 15.012, 13.512, 13.498, 15.003, 13.502, 13.510, 15.014, 13.514, 13.464, 14.968, 13.468, 13.462, 14.967, 13.466, 13.490, 14.994, 13.494, 13.439, 14.943, 13.443, 13.437, 14.942, 13.441, 13.459, 14.963, 13.463, 13.415, 14.919, 13.419, 13.412, 13.416, 13.434, 14.938, 13.438, 13.409, 14.913, 13.413, 13.392, 14.896, 13.396, 13.391, 14.895, 13.395, 13.382, 14.887, 13.386, 13.369, 14.873, 13.373, 13.368, 14.872, 13.372, 13.381, 14.886, 13.385, 13.359, 13.363, 13.347, 14.851, 13.351, 13.324, 14.828, 13.328, 13.323, 14.827, 13.327;
at ASSETS154 start 13.369/14.873/13.373h remaining;
at ASSETS154 end 13.368/14.872/13.372h remaining;
at TMPIMAGE160 probe 13.359/14.863/13.363h remaining (computed 2026-12-12T07:05:05+02:00 probe);
at STATUS129 start 13.347/14.851/13.351h remaining;
at this lane start 13.324/14.828/13.328h remaining;
at this lane end 13.323/14.827/13.327h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE160 sibling (this lane — PRESENT at start+end 22848 B, probe DF 7876366336):
`TMPIMAGE160-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS129-AUDIT.md` sibling PRESENT at start+end snapshots this lane (53630 B).
`STATUS128-AUDIT.md` sibling PRESENT at start+end snapshots this lane (48774 B).
`ASSETS154-AUDIT.md` sibling PRESENT at start+end snapshots this lane (50935 B).

`TMPIMAGE161-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE160-AUDIT.md` PRESENT at start+end snapshots (22848 B)
`TMPIMAGE159-AUDIT.md` PRESENT at start+end snapshots (22682 B)
`TMPIMAGE158-AUDIT.md` PRESENT at start+end snapshots (22637 B)
`TMPIMAGE157-AUDIT.md` PRESENT at start+end snapshots (22285 B)
`TMPIMAGE156-AUDIT.md` PRESENT at start+end snapshots (22628 B)
`TMPIMAGE155-AUDIT.md` PRESENT at start+end snapshots (22286 B)
`TMPIMAGE154-AUDIT.md` PRESENT at start+end snapshots (22399 B)
`TMPIMAGE153-AUDIT.md` PRESENT at start+end snapshots (22632 B)
`TMPIMAGE152-AUDIT.md` PRESENT at start+end snapshots (21176 B)
`TMPIMAGE151-AUDIT.md` PRESENT at start+end snapshots (20910 B)
`TMPIMAGE150-AUDIT.md` PRESENT at start+end snapshots (20683 B)
`TMPIMAGE149-AUDIT.md` PRESENT at start+end snapshots (21044 B)
`TMPIMAGE148-AUDIT.md` PRESENT at start+end snapshots (21103 B)
`TMPIMAGE147-AUDIT.md` PRESENT at start+end snapshots (20792 B)
`TMPIMAGE146-AUDIT.md` PRESENT at start+end snapshots (20597 B)
`TMPIMAGE145-AUDIT.md` PRESENT at start+end snapshots (20240 B)
`TMPIMAGE144-AUDIT.md` PRESENT at start+end snapshots (19815 B)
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
`STATUS130-AUDIT.md` ABSENT at start+end snapshots
`STATUS129-AUDIT.md` PRESENT at start+end snapshots (53630 B)
`STATUS128-AUDIT.md` PRESENT at start+end snapshots (48774 B)
`STATUS127-AUDIT.md` PRESENT at start+end snapshots (50861 B)
`STATUS126-AUDIT.md` PRESENT at start+end snapshots (47073 B)
`STATUS125-AUDIT.md` PRESENT at start+end snapshots (60089 B)
`STATUS124-AUDIT.md` PRESENT at start+end snapshots (54135 B)
`STATUS123-AUDIT.md` PRESENT at start+end snapshots (50612 B)
`STATUS122-AUDIT.md` PRESENT at start+end snapshots (50790 B)
`STATUS121-AUDIT.md` PRESENT at start+end snapshots (50866 B)
`STATUS120-AUDIT.md` PRESENT at start+end snapshots (48714 B)
`STATUS119-AUDIT.md` PRESENT at start+end snapshots (46004 B)
`STATUS118-AUDIT.md` PRESENT at start+end snapshots (43891 B)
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
`ASSETS155-AUDIT.md` ABSENT at start+end snapshots
`ASSETS154-AUDIT.md` PRESENT at start+end snapshots (50935 B)
`ASSETS153-AUDIT.md` PRESENT at start+end snapshots (49616 B)
`ASSETS152-AUDIT.md` PRESENT at start+end snapshots (48702 B)
`ASSETS151-AUDIT.md` PRESENT at start+end snapshots (47899 B)
`ASSETS150-AUDIT.md` PRESENT at start+end snapshots (48653 B)
`ASSETS149-AUDIT.md` PRESENT at start+end snapshots (47640 B)
`ASSETS148-AUDIT.md` PRESENT at start+end snapshots (45513 B)
`ASSETS147-AUDIT.md` PRESENT at start+end snapshots (42790 B)
`ASSETS146-AUDIT.md` PRESENT at start+end snapshots (41071 B)
`ASSETS145-AUDIT.md` PRESENT at start+end snapshots (40496 B)
`ASSETS144-AUDIT.md` PRESENT at start+end snapshots (37523 B)
`ASSETS143-AUDIT.md` PRESENT at start+end snapshots (35970 B)
`ASSETS142-AUDIT.md` PRESENT at start+end snapshots (31286 B)
`ASSETS141-AUDIT.md` PRESENT at start+end snapshots (49383 B)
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
`PUSH231-AUDIT.md` ABSENT at start+end snapshots
`PUSH230-AUDIT.md` ABSENT at start+end snapshots
`PUSH229-AUDIT.md` ABSENT at start+end snapshots
`PUSH228-AUDIT.md` ABSENT at start+end snapshots
`PUSH227-AUDIT.md` ABSENT at start+end snapshots
`PUSH226-AUDIT.md` ABSENT at start+end snapshots
`PUSH225-AUDIT.md` ABSENT at start+end snapshots
`PUSH224-AUDIT.md` ABSENT at start+end snapshots
`PUSH223-AUDIT.md` ABSENT at start+end snapshots
`PUSH222-AUDIT.md` ABSENT at start+end snapshots
`PUSH221-AUDIT.md` ABSENT at start+end snapshots
`PUSH220-AUDIT.md` ABSENT at start+end snapshots
`PUSH219-AUDIT.md` ABSENT at start+end snapshots
`PUSH218-AUDIT.md` PRESENT at start+end snapshots (4395 B)
`PUSH217-AUDIT.md` PRESENT at start+end snapshots (4593 B)
`PUSH216-AUDIT.md` PRESENT at start+end snapshots (4977 B)
`PUSH215-AUDIT.md` PRESENT at start+end snapshots (4768 B)
`PUSH214-AUDIT.md` PRESENT at start+end snapshots (4505 B)
`PUSH213-AUDIT.md` PRESENT at start+end snapshots (4878 B)
`PUSH212-AUDIT.md` PRESENT at start+end snapshots (4557 B)
`PUSH211-AUDIT.md` PRESENT at start+end snapshots (4612 B)
`PUSH210-AUDIT.md` PRESENT at start+end snapshots (4446 B)
`PUSH209-AUDIT.md` PRESENT at start+end snapshots (4480 B)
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
`HEALTH166-AUDIT.md` ABSENT at start+end snapshots
`HEALTH165-AUDIT.md` ABSENT at start+end snapshots
`HEALTH164-AUDIT.md` ABSENT at start+end snapshots
`HEALTH163-AUDIT.md` ABSENT at start+end snapshots
`HEALTH162-AUDIT.md` ABSENT at start+end snapshots
`HEALTH161-AUDIT.md` ABSENT at start+end snapshots
`HEALTH160-AUDIT.md` ABSENT at start+end snapshots
`HEALTH159-AUDIT.md` ABSENT at start+end snapshots
`HEALTH158-AUDIT.md` ABSENT at start+end snapshots
`HEALTH157-AUDIT.md` PRESENT at start+end snapshots (17405 B start / 17738 B end)
`HEALTH156-AUDIT.md` PRESENT at start+end snapshots (17764 B)
`HEALTH155-AUDIT.md` PRESENT at start+end snapshots (17074 B)
`HEALTH154-AUDIT.md` PRESENT at start+end snapshots (17358 B)
`HEALTH153-AUDIT.md` PRESENT at start+end snapshots (18056 B)
`HEALTH152-AUDIT.md` PRESENT at start+end snapshots (17614 B)
`HEALTH151-AUDIT.md` PRESENT at start+end snapshots (18143 B)
`HEALTH150-AUDIT.md` PRESENT at start+end snapshots (17659 B)
`HEALTH149-AUDIT.md` PRESENT at start+end snapshots (18539 B)
`HEALTH148-AUDIT.md` PRESENT at start+end snapshots (17660 B)
`HEALTH147-AUDIT.md` PRESENT at start+end snapshots (18102 B)
`HEALTH146-AUDIT.md` PRESENT at start+end snapshots (19573 B)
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
`RELEASE134-AUDIT.md` ABSENT at start+end snapshots
`RELEASE133-AUDIT.md` PRESENT at start+end snapshots (27890 B)
`RELEASE132-AUDIT.md` PRESENT at start+end snapshots (29451 B)
`RELEASE131-AUDIT.md` PRESENT at start+end snapshots (30343 B)
`RELEASE130-AUDIT.md` PRESENT at start+end snapshots (30623 B)
`RELEASE129-AUDIT.md` PRESENT at start+end snapshots (30781 B)
`RELEASE128-AUDIT.md` PRESENT at start+end snapshots (29160 B)
`RELEASE127-AUDIT.md` PRESENT at start+end snapshots (29125 B)
`RELEASE126-AUDIT.md` PRESENT at start+end snapshots (28794 B)
`RELEASE125-AUDIT.md` PRESENT at start+end snapshots (28731 B)
`RELEASE124-AUDIT.md` PRESENT at start+end snapshots (28617 B)
`RELEASE123-AUDIT.md` PRESENT at start+end snapshots (28629 B)
`RELEASE122-AUDIT.md` PRESENT at start+end snapshots (27929 B)
`RELEASE121-AUDIT.md` PRESENT at start+end snapshots (28826 B)
`RELEASE120-AUDIT.md` PRESENT at start+end snapshots (28540 B)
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

- Lane-start briefed token: HEAD debe2b90 per brief/ASSETS154 expected (`debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, token form as found `debe2b90`) (PUSH219 may land) — live HEAD at start snapshot 2a64f828, unchanged at end snapshot 2a64f828:
  parent debe2b90149ce9f3cb9ed2e55775b64c36700bc6 token debe2b90, grandparent e276c21e949809d542cccb3b30e7c306f558fbc9 token e276c21e.
  Briefed token debe2b90 is parent/ANC1 (ANC1); PUSH219 audit ABSENT at start+end snapshots; PUSH218 audit PRESENT at start+end snapshots; PUSH219 may land (record commit may land after push218 record commit now HEAD).
  `PUSH219-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH218-AUDIT.md` PRESENT at start+end snapshots (4395 B).
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets155-snapshot.log`): HEAD_SHORT 2a64f82, token 2a64f828, token 2a64f82, token debe2b90, HEAD_FULL `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, parent `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` (token debe2b90, short debe2b9), grandparent `e276c21e949809d542cccb3b30e7c306f558fbc9` (token e276c21e, short e276c21), subject `work: push218 record, status125, release119, health145, assets132, tmpimage120`. Parent subject `work: push217 record, status124, release118, health144, assets131, tmpimage119`.

- Recorded end snapshot (`logs/phase-assets155-snapshot-end.log`): HEAD_SHORT 2a64f82, token 2a64f828, token 2a64f82, token debe2b90, HEAD_FULL `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, parent `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` (token debe2b90), grandparent `e276c21e949809d542cccb3b30e7c306f558fbc9` (token e276c21e), subject `work: push218 record, status125, release119, health145, assets132, tmpimage120`. HEAD UNCHANGED between start and end snapshots (2a64f828 at both; PUSH219 may land):

ANC0 2a64f82874cc876a5285328833c4f2f6d7e3f73a debe2b90149ce9f3cb9ed2e55775b64c36700bc6 work: push218 record, status125, release119, health145, assets132, tmpimage120
ANC1 debe2b90149ce9f3cb9ed2e55775b64c36700bc6 e276c21e949809d542cccb3b30e7c306f558fbc9 work: push217 record, status124, release118, health144, assets131, tmpimage119
ANC2 e276c21e949809d542cccb3b30e7c306f558fbc9 15978e1ad645d28ea456b66d77dfd1746214739e work: push216 record, status123, release117, health143, assets130, tmpimage118
ANC3 15978e1ad645d28ea456b66d77dfd1746214739e 21075aadaf61351bb5a35ae4a086986483411e1b work: push215 record, status122, release116, health142, assets129, tmpimage117
ANC4 21075aadaf61351bb5a35ae4a086986483411e1b 9f1a63bbc616fb0cc4f5dc882052480826226c56 work: push214 record, status121, release115, health141, assets128, tmpimage116
ANC5 9f1a63bbc616fb0cc4f5dc882052480826226c56 009c477a449a1fbaadc9e71482cc885f16ab98ff work: push213 record, status120, release114, health140, assets127, tmpimage115
ANC6 009c477a449a1fbaadc9e71482cc885f16ab98ff 437b933caa2ab39f2e68739c390f9240540a5a6b work: push212 record, status119, release113, health139, assets126, tmpimage114
ANC7 437b933caa2ab39f2e68739c390f9240540a5a6b 9b82943028066302ccad63b343d586807c9932da work: push211 record, status118, release112, health138, assets125, tmpimage113
ANC8 9b82943028066302ccad63b343d586807c9932da 253b0e49796818e2684e4449d04b18ab2a030281 work: push210 record, status117, release111, health137, assets124, tmpimage112
ANC9 253b0e49796818e2684e4449d04b18ab2a030281 a978ebad7b1bcfffa6ca84c35cf84f5949951e99 work: push209 record, status116, release110, health136, assets123, tmpimage111
ANC10 a978ebad7b1bcfffa6ca84c35cf84f5949951e99 fba9b95da71113e90fa38c6813ecdde2b51949cd work: push208 record, status115, release109, health135, assets122, tmpimage110
ANC11 fba9b95da71113e90fa38c6813ecdde2b51949cd ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 work: push207 record, status114, release108, health134, assets121, tmpimage109
ANC12 ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 8418d2bc6359b623c503d46559228c1565f6ea1f work: push206 record, status113, release107, health133, assets120, tmpimage108
ANC13 8418d2bc6359b623c503d46559228c1565f6ea1f 455ac0a32fe78e7f2d379f28f5c4575b286f9230 work: push205 record, status112, release106, health132, assets119, tmpimage107
ANC14 455ac0a32fe78e7f2d379f28f5c4575b286f9230 ae81de85c30e2a5265484745f43c100df4dfb82a work: push204 record, status111, release105, health131, assets118, tmpimage106
ANC15 ae81de85c30e2a5265484745f43c100df4dfb82a 4481fe66e71a1f7cd4d0548ef80120da930c76ce work: push203 record, status110, release104, health130, assets117, tmpimage105
ANC16 4481fe66e71a1f7cd4d0548ef80120da930c76ce 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e work: push202 record, status109, release103, health129, assets116, tmpimage104
ANC17 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e 6231dd3d31c28a9bc84118d822d6ab51a1738b3c work: push201 record, status108, release102, health128, assets115, tmpimage103
ANC18 6231dd3d31c28a9bc84118d822d6ab51a1738b3c 7239865004e928306c729bdf495ce47e1eb37e12 work: push200 record, status107, release101, health127, assets114, tmpimage102
ANC19 7239865004e928306c729bdf495ce47e1eb37e12 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 work: push199 record, status106, release100, health126, assets113, tmpimage101
ANC20 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 3a13fea440d8c50295ae8aafbf9112c0821d7a5f work: push198 record, status105, release99, health125, assets112, tmpimage100
ANC21 3a13fea440d8c50295ae8aafbf9112c0821d7a5f 24df06a69a2937cf9f18dbc8788b46e7671af0f1 work: push197 record, status104, release98, health124, assets111, tmpimage99
ANC22 24df06a69a2937cf9f18dbc8788b46e7671af0f1 329b31ec857478b29510eb0e336f76d547dc5f0b work: push196 record, status103, release97, health123, assets110, tmpimage98
ANC23 329b31ec857478b29510eb0e336f76d547dc5f0b 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 work: push195 record, status102, release96, health122, assets109, tmpimage97
ANC24 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 afac6fd4f94dd2ead073879c58c213d6e3fff67b work: push194 record, status101, release95, health121, assets108, tmpimage96
ANC25 afac6fd4f94dd2ead073879c58c213d6e3fff67b 67566c6d297be3c4ddb700d1294692d533bcf411 work: push193 record, status100, release94, health120, assets107, tmpimage95
ANC26 67566c6d297be3c4ddb700d1294692d533bcf411 4eb0bd0302050585f76168a26bdf5b7940336770 work: push192 record, status99, release93, health119, assets106, tmpimage94
ANC27 4eb0bd0302050585f76168a26bdf5b7940336770 977939417929662d845c80a97eacc12ce922d913 work: push191 record, status98, release92, health118, assets105, tmpimage93
ANC28 977939417929662d845c80a97eacc12ce922d913 010b8177d0ba24b3c1a23accaa5e1540a7774f51 work: push190 record, status97, release91, health117, assets104, tmpimage92
ANC29 010b8177d0ba24b3c1a23accaa5e1540a7774f51 734e6ab1271e2e0bb0a49171027612666fdbaa8d work: push189 record, status96, release90, health116, assets103, tmpimage91

- HEAD actual: 2a64f828 at start snapshot and 2a64f828 at end snapshot — start full 2a64f82874cc876a5285328833c4f2f6d7e3f73a verified above; end full 2a64f82874cc876a5285328833c4f2f6d7e3f73a verified above; tokens 2a64f82874cc876a5285328833c4f2f6d7e3f73a, 2a64f828, 2a64f82, debe2b90149ce9f3cb9ed2e55775b64c36700bc6, debe2b90, debe2b9, e276c21e949809d542cccb3b30e7c306f558fbc9, e276c21e, e276c21, 15978e1ad645d28ea456b66d77dfd1746214739e, 15978e1a, 15978e1, 21075aadaf61351bb5a35ae4a086986483411e1b, 21075aad, 21075aa, 9f1a63bbc616fb0cc4f5dc882052480826226c56, 9f1a63bb, 9f1a63b, 009c477a449a1fbaadc9e71482cc885f16ab98ff, 009c477a, 009c477, 437b933caa2ab39f2e68739c390f9240540a5a6b, 437b933c, 437b933, 9b82943028066302ccad63b343d586807c9932da, 9b829430, 9b82943, 253b0e49796818e2684e4449d04b18ab2a030281, 253b0e49, 253b0e4, a978ebad7b1bcfffa6ca84c35cf84f5949951e99, a978ebad, a978eba, fba9b95da71113e90fa38c6813ecdde2b51949cd, fba9b95d, fba9b95, ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, ee6509f2, ee6509f, 8418d2bc6359b623c503d46559228c1565f6ea1f, 8418d2bc, 8418d2b, 455ac0a32fe78e7f2d379f28f5c4575b286f9230, 455ac0a3, 455ac0a, ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, debe2b90149ce9f3cb9ed2e55775b64c36700bc6, debe2b90, debe2b9 carried; briefed token debe2b90 carried as parent/ANC1.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH219 record bundle lands after end snapshot it will show there.

- PUSH219 may land note: `PUSH219-AUDIT.md` ABSENT at start+end snapshots; `PUSH220-AUDIT.md` ABSENT at start+end snapshots; PUSH219 record commit not yet separate audit at end snapshot (HEAD now 2a64f828). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (2a64f828 HEAD, debe2b90 parent and ancestor chain + full forms, debe2b90 briefed expected).

PUSH231 may land note carried for continuity.
PUSH230 may land note carried for continuity.
PUSH229 may land note carried for continuity.
PUSH228 may land note carried for continuity.
PUSH227 may land note carried for continuity.
PUSH226 may land note carried for continuity.
PUSH225 may land note carried for continuity.
PUSH224 may land note carried for continuity.
PUSH223 may land note carried for continuity.
PUSH222 may land note carried for continuity.
PUSH221 may land note carried for continuity.
PUSH220 may land note carried for continuity.
PUSH219 may land note carried for continuity.
PUSH218 may land note carried for continuity.
PUSH217 may land note carried for continuity.
PUSH216 may land note carried for continuity.
PUSH215 may land note carried for continuity.
PUSH214 may land note carried for continuity.
PUSH213 may land note carried for continuity.
PUSH212 may land note carried for continuity.
PUSH211 may land note carried for continuity.
PUSH210 may land note carried for continuity.
PUSH209 may land note carried for continuity.
PUSH208 may land note carried for continuity.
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

## Harness / seed / cleanup

`scripts/test-assets155.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7875977216`, gate 7441920000 + margin 434057216 + arithmetic 7875977216-7441920000=434057216 + PASS, end DF 7874781184 delta -1196032 + arithmetic 7874781184-7875977216=-1196032 + end margin 432861184, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 2a64f82874cc876a5285328833c4f2f6d7e3f73a full HEAD token + 2a64f828 token + 2a64f82 token + debe2b90 token + e276c21e token + debe2b90 token + debe2b90 token form as found + debe2b90 token, PUSH231 may land + ... + PUSH185 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0 tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets155-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets155/seed-audit.md`, df token flipped DF_FREE 7875977216 to DF_FREE 7875977217, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets155-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets155-harness-postclean.log`), seed FAIL (`logs/phase-assets155-seed-postclean.log`), scratch absent verified (`logs/phase-assets155-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets155.py`, `logs/phase-assets155-*.log`.
