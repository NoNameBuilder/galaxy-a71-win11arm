# ASSETS143 audit — disk + out/ assets snapshot #143 (report only)

Lane ASSETS143. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets143/` (removed at end, verified absent).
Logs: `logs/phase-assets143-*.log`. Harness: `scripts/test-assets143.py`.

Sources read: `ASSETS142-AUDIT.md` (DF 7964344320->7967391744 rebound, HEAD a978ebad PUSH209, margin 522424320 start / 525471744 end),
`TMPIMAGE145-AUDIT.md` sibling snapshot-or-absent (PRESENT 20240 B at start+end snapshots this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, specifically fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00; probe DF 7967043584),
`STATUS119-AUDIT.md` sibling snapshot-or-absent (PRESENT 46004 B at start+end snapshots this lane; STATUS118 PRESENT 43891 B, start DF 7968403456 end 7968399360 there; STATUS119 its own DF start 7966957568 end 7966904320 there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets143-snapshot.log`, rc0, scratch `tmp/phase-assets143/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets143-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets143-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T06:43:08.654860+02:00 start, 2026-12-12T06:43:14.759683+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS142: TMPIMAGE145 now PRESENT 20240 B, STATUS119 now PRESENT 46004 B (was ABSENT ASSETS142), ASSETS142 now PRESENT 31286 B, HEALTH146 now PRESENT 19573 B, RELEASE120 now PRESENT (28255 B at start, 28310 B at end; was ABSENT ASSETS142), PUSH210 ABSENT at start snapshot / PRESENT at end snapshot (4446 B). End-vs-start diff this lane: SNAPSHOT_TIME + DF_FREE + HOURS rounding + PUSH210 ABSENT->PRESENT + RELEASE120 size 28255->28310 only; all other sibling presence/sizes identical start vs end.

## 1. Disk free — now vs ASSETS142/TMPIMAGE145; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets143-snapshot.log`):
DF_FREE 7934787584

Arithmetic: 7934787584-7441920000=492867584
Arithmetic: 7964372992-7934787584=29585408
Arithmetic: 7964372992-7441920000=522452992
Arithmetic: 7934787584-7964344320=-29556736
Arithmetic: 7934787584-7967391744=-32604160
Arithmetic: 7934787584-7970516992=-35729408
Arithmetic: 7934787584-7968858112=-34070528
Arithmetic: 7934787584-7972077568=-37289984
Arithmetic: 7934787584-7971864576=-37076992
Arithmetic: 7934787584-7967043584=-32256000
Arithmetic: 7934787584-7968624640=-33837056
Arithmetic: 7934787584-7971840000=-37052416
Arithmetic: 7934787584-7966957568=-32169984
Arithmetic: 7934787584-7966904320=-32116736
Arithmetic: 7934787584-7968403456=-33615872
Arithmetic: 7934787584-7968399360=-33611776
Arithmetic: 7934787584-7981473792=-46686208
Arithmetic: 7934787584-7981416448=-46628864
Arithmetic: 7934787584-7980871680=-46084096
Arithmetic: 7934787584-7984287744=-49500160
Arithmetic: 7934787584-7979261952=-44474368
Arithmetic: 7964372992-7964344320=28672
Arithmetic: 7964372992-7967391744=-3018752
Arithmetic: 7964372992-7970516992=-6144000
Arithmetic: 7964372992-7968858112=-4485120
Arithmetic: 7964372992-7972077568=-7704576
Arithmetic: 356787644-356787644=0

| ASSETS143 now (start snapshot) | 7934787584 | — |
| ASSETS143 end snapshot | 7964372992 | 29585408 |
| ASSETS143 vs 142 start baseline | 7964344320 | -29556736 |
| ASSETS143 vs 142 end baseline | 7967391744 | -32604160 |
| ASSETS143 vs 141 start baseline | 7970516992 | -35729408 |
| ASSETS143 vs 141 end baseline | 7968858112 | -34070528 |
| ASSETS143 vs 140 start baseline | 7972077568 | -37289984 |
| ASSETS143 vs 140 end baseline | 7971864576 | -37076992 |
| ASSETS143 vs TMPIMAGE145 probe baseline | 7967043584 | -32256000 |
| ASSETS143 vs TMPIMAGE144 probe baseline | 7968624640 | -33837056 |
| ASSETS143 vs TMPIMAGE143 probe baseline | 7971840000 | -37052416 |
| ASSETS143 vs STATUS119 start baseline | 7966957568 | -32169984 |
| ASSETS143 vs STATUS119 end baseline | 7966904320 | -32116736 |
| ASSETS143 vs STATUS118 start baseline | 7968403456 | -33615872 |
| ASSETS143 vs STATUS118 end baseline | 7968399360 | -33611776 |
| ASSETS143 vs STATUS117 start baseline | 7981473792 | -46686208 |
| ASSETS143 vs STATUS117 end baseline | 7981416448 | -46628864 |
| ASSETS143 vs 139 start baseline | 7980871680 | -46084096 |
| ASSETS143 vs 139 end baseline | 7984287744 | -49500160 |
| ASSETS143 vs TMPIMAGE142 probe baseline | 7979261952 | -44474368 |
| Build gate | 7441920000 | 492867584 margin now |

Gate verdict: live free 7934787584 B ≥ 7441920000 B build gate — PASS, margin +492867584 B. Vs ASSETS142 start 7964344320: -29556736 B (margin +522424320); vs ASSETS142 end 7967391744: -32604160 B (margin +525471744, the ~525MB declining-series point); vs TMPIMAGE145 probe 7967043584: -32256000 B (margin +525123584); vs STATUS119 start 7966957568: -32169984 B (margin +525037568); vs STATUS119 end 7966904320: -32116736 B (margin +524984320).

All baselines margins: 142 start +522424320; 142 end +525471744; 141 start +528596992; 141 end +526938112; 140 start +530157568; 140 end +529944576; TMPIMAGE145 probe +525123584; TMPIMAGE144 probe +526704640; TMPIMAGE143 probe +529920000; STATUS119 start +525037568; STATUS119 end +524984320; STATUS118 start +526483456; STATUS118 end +526479360; STATUS117 start +539553792; STATUS117 end +539496448; 139 start +538951680; 139 end +542367744; TMPIMAGE142 probe +537341952; this lane start +492867584; this lane end +522452992.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7934787584 -> 7964372992 29585408 B, still PASS margin +522452992 B end. DF volatile, re-measure live before any build.

Margin ~525MB declining series carried (ASSETS142 start +522424320, ASSETS142 end +525471744, TMPIMAGE145 probe +525123584, STATUS119 start +525037568); this lane 492867584 B start / 522452992 B end, watch gate. Note start dip below all baselines then end rebound +29585408 B within lane, volatility dominates single points.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets143-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS142 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS142 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS142 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE145/STATUS119/ASSETS142 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb — symlink only: `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE145. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets143-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS142 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): 14.007, 14.010, 14.011, 14.039, 14.040, 14.043, 14.044, 14.061, 14.065, 14.066, 14.069, 14.070, 14.087, 14.091, 14.098, 14.102, 14.106, 14.110, 14.116, 14.120, 14.14, 14.141, 14.144, 14.162, 14.166, 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.511, 15.512, 15.543, 15.544, 15.566, 15.569, 15.570, 15.591, 15.602, 15.610, 15.620, 15.64, 15.644, 15.645, 15.667, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495, 14.009, 15.513, 14.012, 13.979, 15.483, 13.983, 13.977, 15.482, 13.981, 13.976, 15.481, 13.980, 13.947, 15.451, 13.951, 13.946, 15.45, 13.949, 13.941, 15.445, 13.945, 13.917, 15.422, 13.921, 15.421, 13.908, 15.412, 13.912, 13.890, 15.394, 13.894, 13.889, 15.393, 13.893, 13.883, 15.387, 13.887, 13.860, 15.364, 13.864, 13.859, 15.363, 13.863, 13.857, 15.361, 13.861, 13.826, 15.330, 13.829, 13.825, 15.329, 13.812, 15.316, 13.816, 13.799, 15.303, 13.803, 13.798, 15.302, 13.802, 13.773, 15.278, 13.777, 13.770, 15.275, 13.774, 13.748, 15.252, 13.752, 13.746, 15.250, 13.750, 13.725, 15.229, 13.728, 13.723, 15.227, 13.727;
at ASSETS142 start 13.748/15.252/13.752h remaining;
at ASSETS142 end 13.746/15.250/13.750h remaining;
at this lane start 13.725/15.229/13.728h remaining;
at this lane end 13.723/15.227/13.727h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE145 sibling (this lane — present start+end):
`TMPIMAGE145-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS119-AUDIT.md` sibling PRESENT at start+end snapshots this lane.
`ASSETS142-AUDIT.md` sibling PRESENT at start+end snapshots this lane.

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
`PUSH218-AUDIT.md` ABSENT at start+end snapshots
`PUSH217-AUDIT.md` ABSENT at start+end snapshots
`PUSH216-AUDIT.md` ABSENT at start+end snapshots
`PUSH215-AUDIT.md` ABSENT at start+end snapshots
`PUSH214-AUDIT.md` ABSENT at start+end snapshots
`PUSH213-AUDIT.md` ABSENT at start+end snapshots
`PUSH212-AUDIT.md` ABSENT at start+end snapshots
`PUSH211-AUDIT.md` ABSENT at start+end snapshots
`PUSH210-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (4446 B)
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
`HEALTH152-AUDIT.md` ABSENT at start+end snapshots
`HEALTH151-AUDIT.md` ABSENT at start+end snapshots
`HEALTH150-AUDIT.md` ABSENT at start+end snapshots
`HEALTH149-AUDIT.md` ABSENT at start+end snapshots
`HEALTH148-AUDIT.md` ABSENT at start+end snapshots
`HEALTH147-AUDIT.md` ABSENT at start+end snapshots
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
`RELEASE121-AUDIT.md` ABSENT at start+end snapshots
`RELEASE120-AUDIT.md` PRESENT at start+end snapshots (28255 B at start, 28310 B at end)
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

- Lane-start briefed token: HEAD a978ebad per brief/ASSETS142 (`a978ebad7b1bcfffa6ca84c35cf84f5949951e99`, token form as found `a978ebad`) (PUSH210 may land) — live HEAD at start snapshot 253b0e49, unchanged at end snapshot 253b0e49:
  parent a978ebad7b1bcfffa6ca84c35cf84f5949951e99 token a978ebad, grandparent fba9b95da71113e90fa38c6813ecdde2b51949cd token fba9b95d.
  Briefed token a978ebad is now parent (PUSH209 record commit landed as HEAD 253b0e49; PUSH210 audit PRESENT at end snapshot but its record commit not yet HEAD; PUSH210 may land).
  `PUSH209-AUDIT.md` PRESENT at start+end snapshots (4480 B).
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets143-snapshot.log`): HEAD_SHORT 253b0e4, token 253b0e49, token 253b0e4, token a978ebad, token a978eba, token fba9b95d, token fba9b95, HEAD_FULL `253b0e49796818e2684e4449d04b18ab2a030281`, parent `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token a978ebad, short a978eba), grandparent `fba9b95da71113e90fa38c6813ecdde2b51949cd` (token fba9b95d, short fba9b95), subject `work: push209 record, status116, release110, health136, assets123, tmpimage111`. Parent subject `work: push208 record, status115, release109, health135, assets122, tmpimage110`.

- Recorded end snapshot (`logs/phase-assets143-snapshot-end.log`): HEAD_SHORT 253b0e4, token 253b0e49, token 253b0e4, token a978ebad, HEAD_FULL `253b0e49796818e2684e4449d04b18ab2a030281`, parent `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token a978ebad), grandparent `fba9b95da71113e90fa38c6813ecdde2b51949cd` (token fba9b95d), subject `work: push209 record, status116, release110, health136, assets123, tmpimage111`. HEAD UNCHANGED between start and end snapshots (253b0e49 at both; PUSH210 may land):

ANC0 253b0e49796818e2684e4449d04b18ab2a030281 253b0e4 work: push209 record, status116, release110, health136, assets123, tmpimage111
ANC1 a978ebad7b1bcfffa6ca84c35cf84f5949951e99 a978eba work: push208 record, status115, release109, health135, assets122, tmpimage110
ANC2 fba9b95da71113e90fa38c6813ecdde2b51949cd fba9b95 work: push207 record, status114, release108, health134, assets121, tmpimage109
ANC3 ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 ee6509f work: push206 record, status113, release107, health133, assets120, tmpimage108
ANC4 8418d2bc6359b623c503d46559228c1565f6ea1f 8418d2b work: push205 record, status112, release106, health132, assets119, tmpimage107
ANC5 455ac0a32fe78e7f2d379f28f5c4575b286f9230 455ac0a work: push204 record, status111, release105, health131, assets118, tmpimage106
ANC6 ae81de85c30e2a5265484745f43c100df4dfb82a ae81de8 work: push203 record, status110, release104, health130, assets117, tmpimage105
ANC7 4481fe66e71a1f7cd4d0548ef80120da930c76ce 4481fe6 work: push202 record, status109, release103, health129, assets116, tmpimage104
ANC8 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e 5fa9171 work: push201 record, status108, release102, health128, assets115, tmpimage103
ANC9 6231dd3d31c28a9bc84118d822d6ab51a1738b3c 6231dd3 work: push200 record, status107, release101, health127, assets114, tmpimage102
ANC10 7239865004e928306c729bdf495ce47e1eb37e12 7239865 work: push199 record, status106, release100, health126, assets113, tmpimage101
ANC11 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 96d31c0 work: push198 record, status105, release99, health125, assets112, tmpimage100
ANC12 3a13fea440d8c50295ae8aafbf9112c0821d7a5f 3a13fea work: push197 record, status104, release98, health124, assets111, tmpimage99
ANC13 24df06a69a2937cf9f18dbc8788b46e7671af0f1 24df06a work: push196 record, status103, release97, health123, assets110, tmpimage98
ANC14 329b31ec857478b29510eb0e336f76d547dc5f0b 329b31e work: push195 record, status102, release96, health122, assets109, tmpimage97
ANC15 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 2833b38 work: push194 record, status101, release95, health121, assets108, tmpimage96
ANC16 afac6fd4f94dd2ead073879c58c213d6e3fff67b afac6fd work: push193 record, status100, release94, health120, assets107, tmpimage95
ANC17 67566c6d297be3c4ddb700d1294692d533bcf411 67566c6 work: push192 record, status99, release93, health119, assets106, tmpimage94
ANC18 4eb0bd0302050585f76168a26bdf5b7940336770 4eb0bd0 work: push191 record, status98, release92, health118, assets105, tmpimage93
ANC19 977939417929662d845c80a97eacc12ce922d913 9779394 work: push190 record, status97, release91, health117, assets104, tmpimage92
ANC20 010b8177d0ba24b3c1a23accaa5e1540a7774f51 010b817 work: push189 record, status96, release90, health116, assets103, tmpimage91
ANC21 734e6ab1271e2e0bb0a49171027612666fdbaa8d 734e6ab work: push188 record, status95, release89, health115, assets102, tmpimage90
ANC22 bab4323c622dc8e8413d3308c8aab2bbf9b2e344 bab4323 work: push187 record, status94, release88, health114, assets101, tmpimage89
ANC23 d89975f1b3abdb7c7eabf63c33137f122be85991 d89975f work: push186 record, status93, release87, health113, assets100, tmpimage88
ANC24 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 6ba012e work: push185 record, status92, release86, health112, assets99, tmpimage87

- HEAD actual: 253b0e49 at start snapshot and 253b0e49 at end snapshot — start full 253b0e49796818e2684e4449d04b18ab2a030281 verified above; end full 253b0e49796818e2684e4449d04b18ab2a030281 verified above; tokens 253b0e49796818e2684e4449d04b18ab2a030281, 253b0e49, 253b0e4, a978ebad7b1bcfffa6ca84c35cf84f5949951e99, a978ebad, a978eba, fba9b95da71113e90fa38c6813ecdde2b51949cd, fba9b95d, fba9b95, ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, ee6509f2, ee6509f, 8418d2bc6359b623c503d46559228c1565f6ea1f, 8418d2bc, 8418d2b, 455ac0a32fe78e7f2d379f28f5c4575b286f9230, 455ac0a3, 455ac0a, ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e carried;

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH210 bundle lands after end snapshot it will show there.

- PUSH210 may land note: PUSH209 audit PRESENT at start+end snapshots; `PUSH210-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (4446 B); PUSH210 record commit not yet HEAD at end snapshot (HEAD now 253b0e49). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (253b0e49, a978ebad, fba9b95d and ancestor chain + full forms).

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

`scripts/test-assets143.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7934787584`, gate 7441920000 + margin 492867584 + arithmetic 7934787584-7441920000=492867584 + PASS, end DF 7964372992 delta 29585408 + arithmetic 7964372992-7934787584=29585408 + end margin 522452992, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 253b0e49796818e2684e4449d04b18ab2a030281 full HEAD token + 253b0e49 token + 253b0e4 token + a978ebad token form as found + a978ebad token + a978eba token + fba9b95d token, PUSH218 may land + ... + PUSH185 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0 tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets143-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets143/seed-audit.md`, df token flipped DF_FREE 7934787584 to DF_FREE 7934787585, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets143-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets143-harness-postclean.log`), seed FAIL (`logs/phase-assets143-seed-postclean.log`), scratch absent verified (`logs/phase-assets143-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets143.py`, `logs/phase-assets143-*.log`.
