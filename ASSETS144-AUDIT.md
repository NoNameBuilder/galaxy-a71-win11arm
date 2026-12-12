# ASSETS144 audit — disk + out/ assets snapshot #144 (report only)

Lane ASSETS144. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets144/` (removed at end, verified absent).
Logs: `logs/phase-assets144-*.log`. Harness: `scripts/test-assets144.py`.

Sources read: `ASSETS143-AUDIT.md` (DF 7934787584->7964372992 volatile rebound, HEAD 253b0e49 PUSH210, margin 492867584 start / 522452992 end),
`TMPIMAGE147-AUDIT.md` sibling snapshot-or-absent (PRESENT 20792 B at start+end snapshots this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, specifically fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00; probe DF 7954300928),
`STATUS121-AUDIT.md` sibling snapshot-or-absent (PRESENT 48714 B at start+end snapshots this lane; STATUS120 PRESENT 48714 B, start DF 7962058752 end 7962034176 there; STATUS119 its own DF start 7966957568 end 7966904320 there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets144-snapshot.log`, rc0, scratch `tmp/phase-assets144/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets144-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets144-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T06:46:09.388157+02:00 start, 2026-12-12T06:46:15.392305+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS143: TMPIMAGE147 now PRESENT 20792 B, TMPIMAGE146 now PRESENT 20597 B, STATUS121 now PRESENT 48714 B, STATUS120 now PRESENT 48714 B, ASSETS143 now PRESENT 35970 B, PUSH211 now PRESENT 4612 B (was ABSENT ASSETS143), PUSH210 now PRESENT 4446 B at start+end (was ABSENT->PRESENT ASSETS143), RELEASE121 now PRESENT 28826 B (was ABSENT ASSETS143), RELEASE120 now PRESENT 28540 B at start+end. End-vs-start diff this lane: SNAPSHOT_TIME + DF_FREE + HOURS rounding only; all other sibling presence/sizes identical start vs end.

## 1. Disk free — now vs ASSETS143/TMPIMAGE147; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets144-snapshot.log`):
DF_FREE 7952752640

Arithmetic: 7952752640-7441920000=510832640
Arithmetic: 7950774272-7952752640=-1978368
Arithmetic: 7950774272-7441920000=508854272
Arithmetic: 7952752640-7934787584=17965056
Arithmetic: 7952752640-7964372992=-11620352
Arithmetic: 7952752640-7964344320=-11591680
Arithmetic: 7952752640-7967391744=-14639104
Arithmetic: 7952752640-7970516992=-17764352
Arithmetic: 7952752640-7968858112=-16105472
Arithmetic: 7952752640-7972077568=-19324928
Arithmetic: 7952752640-7971864576=-19111936
Arithmetic: 7952752640-7954300928=-1548288
Arithmetic: 7952752640-7961772032=-9019392
Arithmetic: 7952752640-7967043584=-14290944
Arithmetic: 7952752640-7968624640=-15872000
Arithmetic: 7952752640-7971840000=-19087360
Arithmetic: 7952752640-7962058752=-9306112
Arithmetic: 7952752640-7962034176=-9281536
Arithmetic: 7952752640-7966957568=-14204928
Arithmetic: 7952752640-7966904320=-14151680
Arithmetic: 7952752640-7968403456=-15650816
Arithmetic: 7952752640-7968399360=-15646720
Arithmetic: 7952752640-7981473792=-28721152
Arithmetic: 7952752640-7981416448=-28663808
Arithmetic: 7952752640-7980871680=-28119040
Arithmetic: 7952752640-7984287744=-31535104
Arithmetic: 7952752640-7979261952=-26509312
Arithmetic: 7950774272-7934787584=15986688
Arithmetic: 7950774272-7964372992=-13598720
Arithmetic: 7950774272-7964344320=-13570048
Arithmetic: 7950774272-7967391744=-16617472
Arithmetic: 7950774272-7970516992=-19742720
Arithmetic: 356787644-356787644=0

| ASSETS144 now (start snapshot) | 7952752640 | — |
| ASSETS144 end snapshot | 7950774272 | -1978368 |
| ASSETS144 vs 143 start baseline | 7934787584 | 17965056 |
| ASSETS144 vs 143 end baseline | 7964372992 | -11620352 |
| ASSETS144 vs 142 start baseline | 7964344320 | -11591680 |
| ASSETS144 vs 142 end baseline | 7967391744 | -14639104 |
| ASSETS144 vs 141 start baseline | 7970516992 | -17764352 |
| ASSETS144 vs 141 end baseline | 7968858112 | -16105472 |
| ASSETS144 vs 140 start baseline | 7972077568 | -19324928 |
| ASSETS144 vs 140 end baseline | 7971864576 | -19111936 |
| ASSETS144 vs TMPIMAGE147 probe baseline | 7954300928 | -1548288 |
| ASSETS144 vs TMPIMAGE146 probe baseline | 7961772032 | -9019392 |
| ASSETS144 vs TMPIMAGE145 probe baseline | 7967043584 | -14290944 |
| ASSETS144 vs TMPIMAGE144 probe baseline | 7968624640 | -15872000 |
| ASSETS144 vs TMPIMAGE143 probe baseline | 7971840000 | -19087360 |
| ASSETS144 vs STATUS120 start baseline | 7962058752 | -9306112 |
| ASSETS144 vs STATUS120 end baseline | 7962034176 | -9281536 |
| ASSETS144 vs STATUS119 start baseline | 7966957568 | -14204928 |
| ASSETS144 vs STATUS119 end baseline | 7966904320 | -14151680 |
| ASSETS144 vs STATUS118 start baseline | 7968403456 | -15650816 |
| ASSETS144 vs STATUS118 end baseline | 7968399360 | -15646720 |
| ASSETS144 vs STATUS117 start baseline | 7981473792 | -28721152 |
| ASSETS144 vs STATUS117 end baseline | 7981416448 | -28663808 |
| ASSETS144 vs 139 start baseline | 7980871680 | -28119040 |
| ASSETS144 vs 139 end baseline | 7984287744 | -31535104 |
| ASSETS144 vs TMPIMAGE142 probe baseline | 7979261952 | -26509312 |
| Build gate | 7441920000 | 510832640 margin now |

Gate verdict: live free 7952752640 B ≥ 7441920000 B build gate — PASS, margin +510832640 B. Vs ASSETS143 start 7934787584: 17965056 B (margin +492867584); vs ASSETS143 end 7964372992: -11620352 B (margin +522452992, the ~522MB end point); vs TMPIMAGE147 probe 7954300928: -1548288 B (margin +512380928); vs STATUS120 start 7962058752: -9306112 B (margin +520138752); vs STATUS120 end 7962034176: -9281536 B (margin +520114176).

All baselines margins: 143 start +492867584; 143 end +522452992; 142 start +522424320; 142 end +525471744; 141 start +528596992; 141 end +526938112; 140 start +530157568; 140 end +529944576; TMPIMAGE147 probe +512380928; TMPIMAGE146 probe +519852032; TMPIMAGE145 probe +525123584; TMPIMAGE144 probe +526704640; TMPIMAGE143 probe +529920000; STATUS120 start +520138752; STATUS120 end +520114176; STATUS119 start +525037568; STATUS119 end +524984320; STATUS118 start +526483456; STATUS118 end +526479360; STATUS117 start +539553792; STATUS117 end +539496448; 139 start +538951680; 139 end +542367744; TMPIMAGE142 probe +537341952; this lane start +510832640; this lane end +508854272.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7952752640 -> 7950774272 -1978368 B, still PASS margin +508854272 B end. DF volatile, re-measure live before any build.

Margin ~522MB end carried (ASSETS143 end +522452992, ASSETS142 end +525471744, TMPIMAGE145 probe +525123584, STATUS119 start +525037568); this lane 510832640 B start / 508854272 B end, watch gate. Note start dip below most baselines (only above ASSETS143 start) then end further -1978368 B within lane, volatility dominates single points.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets144-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS143 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS143 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS143 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE147/STATUS121/ASSETS143 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb — symlink only: `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS126/TMPIMAGE147. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets144-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS143 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): 14.007, 14.010, 14.011, 14.039, 14.040, 14.043, 14.044, 14.061, 14.065, 14.066, 14.069, 14.070, 14.087, 14.091, 14.098, 14.102, 14.106, 14.110, 14.116, 14.120, 14.14, 14.141, 14.144, 14.162, 14.166, 14.176, 14.178, 14.18, 14.182, 14.191, 14.195, 14.201, 14.202, 14.205, 14.206, 14.215, 14.219, 14.241, 14.244, 14.245, 14.248, 14.249, 14.250, 14.253, 14.254, 14.257, 14.261, 14.273, 14.276, 14.277, 14.285, 14.289, 14.298, 14.302, 14.306, 14.335, 14.337, 14.339, 14.34, 14.361, 14.365, 14.373, 14.377, 14.405, 14.407, 14.409, 14.410, 14.424, 14.428, 14.432, 14.436, 14.467, 14.471, 14.496, 14.499, 14.528, 14.532, 14.574, 14.578, 14.602, 14.606, 14.698, 14.702, 14.732, 14.735, 14.743, 14.747, 14.764, 14.768, 14.812, 14.816, 14.843, 14.847, 14.863, 14.866, 14.894, 14.898, 14.912, 14.916, 14.918, 14.922, 14.946, 14.95, 14.991, 14.995, 15.511, 15.512, 15.543, 15.544, 15.566, 15.569, 15.570, 15.591, 15.602, 15.610, 15.620, 15.64, 15.644, 15.645, 15.667, 15.68, 15.682, 15.696, 15.705, 15.707, 15.719, 15.745, 15.748, 15.753, 15.754, 15.762, 15.777, 15.789, 15.803, 15.806, 15.839, 15.841, 15.866, 15.877, 15.909, 15.911, 15.928, 15.937, 15.971, 16.0, 16.032, 16.078, 16.106, 16.202, 16.236, 16.247, 16.268, 16.316, 16.347, 16.367, 16.399, 16.416, 16.422, 16.451, 16.495, 14.009, 15.513, 14.012, 13.979, 15.483, 13.983, 13.977, 15.482, 13.981, 13.976, 15.481, 13.980, 13.947, 15.451, 13.951, 13.946, 15.45, 13.949, 13.941, 15.445, 13.945, 13.917, 15.422, 13.921, 15.421, 13.908, 15.412, 13.912, 13.890, 15.394, 13.894, 13.889, 15.393, 13.893, 13.883, 15.387, 13.887, 13.860, 15.364, 13.864, 13.859, 15.363, 13.863, 13.857, 15.361, 13.861, 13.826, 15.330, 13.829, 13.825, 15.329, 13.812, 15.316, 13.816, 13.799, 15.303, 13.803, 13.798, 15.302, 13.802, 13.773, 15.278, 13.777, 13.770, 15.275, 13.774, 13.748, 15.252, 13.752, 13.746, 15.250, 13.750, 13.725, 15.229, 13.728, 13.723, 15.227, 13.727, 13.691, 15.196, 13.695;
at ASSETS143 start 13.725/15.229/13.728h remaining;
at ASSETS143 end 13.723/15.227/13.727h remaining;
at TMPIMAGE147 probe 13.691/15.196/13.695h remaining;
at this lane start 13.674/15.179/13.678h remaining;
at this lane end 13.673/15.177/13.677h remaining;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE147 sibling (this lane — present start+end):
`TMPIMAGE147-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS121-AUDIT.md` sibling PRESENT at start+end snapshots this lane.
`ASSETS143-AUDIT.md` sibling PRESENT at start+end snapshots this lane.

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
`STATUS121-AUDIT.md` PRESENT at start+end snapshots (48714 B)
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
`PUSH219-AUDIT.md` ABSENT at start+end snapshots
`PUSH218-AUDIT.md` ABSENT at start+end snapshots
`PUSH217-AUDIT.md` ABSENT at start+end snapshots
`PUSH216-AUDIT.md` ABSENT at start+end snapshots
`PUSH215-AUDIT.md` ABSENT at start+end snapshots
`PUSH214-AUDIT.md` ABSENT at start+end snapshots
`PUSH213-AUDIT.md` ABSENT at start+end snapshots
`PUSH212-AUDIT.md` ABSENT at start+end snapshots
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
`HEALTH153-AUDIT.md` ABSENT at start+end snapshots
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
`RELEASE122-AUDIT.md` ABSENT at start+end snapshots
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

- Lane-start briefed token: HEAD 253b0e49 per brief/ASSETS143 (`253b0e49796818e2684e4449d04b18ab2a030281`, token form as found `253b0e49`) (PUSH211 may land) — live HEAD at start snapshot 9b829430, unchanged at end snapshot 9b829430:
  parent 253b0e49796818e2684e4449d04b18ab2a030281 token 253b0e49, grandparent a978ebad7b1bcfffa6ca84c35cf84f5949951e99 token a978ebad.
  Briefed token 253b0e49 is now parent (PUSH210 record commit landed as HEAD 9b829430; PUSH211 audit PRESENT at start+end snapshots but its record commit not yet HEAD; PUSH211 may land).
  `PUSH210-AUDIT.md` PRESENT at start+end snapshots (4446 B).
  `PUSH211-AUDIT.md` PRESENT at start+end snapshots (4612 B).
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets144-snapshot.log`): HEAD_SHORT 9b82943, token 9b829430, token 9b82943, token 253b0e49, token 253b0e4, token a978ebad, token a978eba, token fba9b95d, token fba9b95, HEAD_FULL `9b82943028066302ccad63b343d586807c9932da`, parent `253b0e49796818e2684e4449d04b18ab2a030281` (token 253b0e49, short 253b0e4), grandparent `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token a978ebad, short a978eba), subject `work: push210 record, status117, release111, health137, assets124, tmpimage112`. Parent subject `work: push209 record, status116, release110, health136, assets123, tmpimage111`.

- Recorded end snapshot (`logs/phase-assets144-snapshot-end.log`): HEAD_SHORT 9b82943, token 9b829430, token 9b82943, token 253b0e49, HEAD_FULL `9b82943028066302ccad63b343d586807c9932da`, parent `253b0e49796818e2684e4449d04b18ab2a030281` (token 253b0e49), grandparent `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (token a978ebad), subject `work: push210 record, status117, release111, health137, assets124, tmpimage112`. HEAD UNCHANGED between start and end snapshots (9b829430 at both; PUSH211 may land):

ANC0 9b82943028066302ccad63b343d586807c9932da	9b82943	work: push210 record, status117, release111, health137, assets124, tmpimage112
ANC1 253b0e49796818e2684e4449d04b18ab2a030281	253b0e4	work: push209 record, status116, release110, health136, assets123, tmpimage111
ANC2 a978ebad7b1bcfffa6ca84c35cf84f5949951e99	a978eba	work: push208 record, status115, release109, health135, assets122, tmpimage110
ANC3 fba9b95da71113e90fa38c6813ecdde2b51949cd	fba9b95	work: push207 record, status114, release108, health134, assets121, tmpimage109
ANC4 ee6509f2b4ad563c4187b2c5ebf3a6d566f79510	ee6509f	work: push206 record, status113, release107, health133, assets120, tmpimage108
ANC5 8418d2bc6359b623c503d46559228c1565f6ea1f	8418d2b	work: push205 record, status112, release106, health132, assets119, tmpimage107
ANC6 455ac0a32fe78e7f2d379f28f5c4575b286f9230	455ac0a	work: push204 record, status111, release105, health131, assets118, tmpimage106
ANC7 ae81de85c30e2a5265484745f43c100df4dfb82a	ae81de8	work: push203 record, status110, release104, health130, assets117, tmpimage105
ANC8 4481fe66e71a1f7cd4d0548ef80120da930c76ce	4481fe6	work: push202 record, status109, release103, health129, assets116, tmpimage104
ANC9 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e	5fa9171	work: push201 record, status108, release102, health128, assets115, tmpimage103
ANC10 6231dd3d31c28a9bc84118d822d6ab51a1738b3c	6231dd3	work: push200 record, status107, release101, health127, assets114, tmpimage102
ANC11 7239865004e928306c729bdf495ce47e1eb37e12	7239865	work: push199 record, status106, release100, health126, assets113, tmpimage101
ANC12 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2	96d31c0	work: push198 record, status105, release99, health125, assets112, tmpimage100
ANC13 3a13fea440d8c50295ae8aafbf9112c0821d7a5f	3a13fea	work: push197 record, status104, release98, health124, assets111, tmpimage99
ANC14 24df06a69a2937cf9f18dbc8788b46e7671af0f1	24df06a	work: push196 record, status103, release97, health123, assets110, tmpimage98
ANC15 329b31ec857478b29510eb0e336f76d547dc5f0b	329b31e	work: push195 record, status102, release96, health122, assets109, tmpimage97
ANC16 2833b38d51106d1894d5cb548f5fa50b9e0f9c24	2833b38	work: push194 record, status101, release95, health121, assets108, tmpimage96
ANC17 afac6fd4f94dd2ead073879c58c213d6e3fff67b	afac6fd	work: push193 record, status100, release94, health120, assets107, tmpimage95
ANC18 67566c6d297be3c4ddb700d1294692d533bcf411	67566c6	work: push192 record, status99, release93, health119, assets106, tmpimage94
ANC19 4eb0bd0302050585f76168a26bdf5b7940336770	4eb0bd0	work: push191 record, status98, release92, health118, assets105, tmpimage93
ANC20 977939417929662d845c80a97eacc12ce922d913	9779394	work: push190 record, status97, release91, health117, assets104, tmpimage92
ANC21 010b8177d0ba24b3c1a23accaa5e1540a7774f51	010b817	work: push189 record, status96, release90, health116, assets103, tmpimage91
ANC22 734e6ab1271e2e0bb0a49171027612666fdbaa8d	734e6ab	work: push188 record, status95, release89, health115, assets102, tmpimage90
ANC23 bab4323c622dc8e8413d3308c8aab2bbf9b2e344	bab4323	work: push187 record, status94, release88, health114, assets101, tmpimage89
ANC24 d89975f1b3abdb7c7eabf63c33137f122be85991	d89975f	work: push186 record, status93, release87, health113, assets100, tmpimage88

- HEAD actual: 9b829430 at start snapshot and 9b829430 at end snapshot — start full 9b82943028066302ccad63b343d586807c9932da verified above; end full 9b82943028066302ccad63b343d586807c9932da verified above; tokens 9b82943028066302ccad63b343d586807c9932da, 9b829430, 9b82943, 253b0e49796818e2684e4449d04b18ab2a030281, 253b0e49, 253b0e4, a978ebad7b1bcfffa6ca84c35cf84f5949951e99, a978ebad, a978eba, fba9b95da71113e90fa38c6813ecdde2b51949cd, fba9b95d, fba9b95, ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, ee6509f2, ee6509f, 8418d2bc6359b623c503d46559228c1565f6ea1f, 8418d2bc, 8418d2b, 455ac0a32fe78e7f2d379f28f5c4575b286f9230, 455ac0a3, 455ac0a, ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, 67566c6d297be3c4ddb700d1294692d533bcf411, 67566c6d, 67566c6, 4eb0bd0302050585f76168a26bdf5b7940336770, 4eb0bd03, 4eb0bd0, 977939417929662d845c80a97eacc12ce922d913, 97793941, 9779394, 010b8177d0ba24b3c1a23accaa5e1540a7774f51, 010b8177, 010b817, 734e6ab1271e2e0bb0a49171027612666fdbaa8d, 734e6ab1, 734e6ab, bab4323c622dc8e8413d3308c8aab2bbf9b2e344, bab4323c, bab4323, d89975f1b3abdb7c7eabf63c33137f122be85991, d89975f1, d89975f, 6ba012e9a1378bd96f3a83325801fcd8ab7e1f35, 6ba012e9, 6ba012e, fd10e1ea54a120cda0bdddc00d653707e3d911b4, fd10e1ea, fd10e1e carried;

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH211 bundle lands after end snapshot it will show there.

- PUSH211 may land note: PUSH210 audit PRESENT at start+end snapshots; `PUSH211-AUDIT.md` PRESENT at start+end snapshots (4612 B); PUSH211 record commit not yet HEAD at end snapshot (HEAD now 9b829430). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (9b829430, 253b0e49, a978ebad and ancestor chain + full forms).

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

`scripts/test-assets144.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7952752640`, gate 7441920000 + margin 510832640 + arithmetic 7952752640-7441920000=510832640 + PASS, end DF 7950774272 delta -1978368 + arithmetic 7950774272-7952752640=-1978368 + end margin 508854272, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 9b82943028066302ccad63b343d586807c9932da full HEAD token + 9b829430 token + 9b82943 token + 253b0e49 token form as found + 253b0e49 token + 253b0e4 token + a978ebad token, PUSH219 may land + ... + PUSH185 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum=16173 / depth1_file_sum=0 tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets144-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets144/seed-audit.md`, df token flipped DF_FREE 7952752640 to DF_FREE 7952752641, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets144-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets144-harness-postclean.log`), seed FAIL (`logs/phase-assets144-seed-postclean.log`), scratch absent verified (`logs/phase-assets144-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets144.py`, `logs/phase-assets144-*.log`.
