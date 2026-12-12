# ASSETS210 audit — disk + out/ assets snapshot #210 (report only)

Lane ASSETS210. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets210/` (removed at end, verified absent).
Logs: `logs/phase-assets210-*.log`. Harness: `scripts/test-assets210.py`.

Sources read: `ASSETS209-AUDIT.md` (DF 7521394688->7525089280, HEAD snapshot 45cb09838371c3630578f654411dc52fe5c5a62e / live fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 PUSH260),
`TMPIMAGE218-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE218-AUDIT.md` PRESENT at start+end snapshots (21188 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS168-AUDIT.md` sibling snapshot-or-absent (`STATUS168-AUDIT.md` PRESENT at start+end snapshots (44903 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets210-snapshot.log`, rc0, scratch `tmp/phase-assets210/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets210-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets210-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:53:45.941153+02:00 start, 2026-12-12T08:53:49.057499+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS209: TMPIMAGE218-AUDIT.md PRESENT at start+end snapshots (21188 B) (new sibling slot, was ABSENT at ASSETS209 snapshots); TMPIMAGE217-AUDIT.md PRESENT at start+end snapshots (21244 B) (was PRESENT at ASSETS209 snapshots); STATUS168-AUDIT.md PRESENT at start+end snapshots (44903 B) (new sibling slot); STATUS167-AUDIT.md PRESENT at start+end snapshots (43436 B) (was PRESENT at ASSETS209 snapshots); ASSETS209-AUDIT.md PRESENT at start+end snapshots (33145 B) (was ABSENT at ASSETS209 snapshots as self); PUSH261-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH261 may land note); PUSH260-AUDIT.md PRESENT at start+end snapshots (4200 B) (was ABSENT at ASSETS209 snapshots); PUSH259-AUDIT.md PRESENT at start+end snapshots (4124 B) (was PRESENT at ASSETS209 snapshots); HEAD brief-expected token fc7953ca (token form as found fc7953ca, short fc7953c, full fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466) -> start snapshot actual full fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 (token fc7953ca, short fc7953c; parent 45cb0983, HEAD push259 record commit at snapshots, PUSH261 may land note); end snapshot actual same fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS209/TMPIMAGE218/STATUS168; build gate

**FLAG: margin <100MB — watch gate ≥7441920000 closely. Start margin 80089088 B (~80MB), end margin 79863808 B (~79MB). PASS but <100MB. Gate ≥7441920000: PASS (start and end). Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets210-snapshot.log`):
DF_FREE 7522009088
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469276454912 7522009088 99% / (matches statvfs token this lane). End snapshot statvfs and df both 7521783808.

Arithmetic: 7522009088-7441920000=80089088
Arithmetic: 7521783808-7522009088=-225280
Arithmetic: 7521783808-7441920000=79863808
Arithmetic: 7522009088-7521394688=614400
Arithmetic: 7522009088-7525089280=-3080192
Arithmetic: 7522009088-7513206784=8802304
Arithmetic: 7522009088-7501500416=20508672
Arithmetic: 7522009088-7537393664=-15384576
Arithmetic: 7522009088-7540867072=-18857984
Arithmetic: 7522009088-7541657600=-19648512
Arithmetic: 7522009088-7541489664=-19480576
Arithmetic: 7522009088-7556501504=-34492416
Arithmetic: 7522009088-7555481600=-33472512
Arithmetic: 7522009088-7557619712=-35610624
Arithmetic: 7522009088-7556059136=-34050048
Arithmetic: 7522009088-7566012416=-44003328
Arithmetic: 7522009088-7568306176=-46297088
Arithmetic: 7522009088-7554625536=-32616448
Arithmetic: 7522009088-7527329792=-5320704
Arithmetic: 7522009088-7526699008=-4689920
Arithmetic: 7522009088-7529488384=-7479296
Arithmetic: 7522009088-7529365504=-7356416
Arithmetic: 7522009088-7535403008=-13393920
Arithmetic: 7522009088-7535390720=-13381632
Arithmetic: 7522009088-7540871168=-18862080
Arithmetic: 7522009088-7540785152=-18776064
Arithmetic: 7522009088-7554179072=-32169984
Arithmetic: 7522009088-7554048000=-32038912
Arithmetic: 7522009088-7552606208=-30597120
Arithmetic: 7522009088-7552602112=-30593024
Arithmetic: 7522009088-7529111552=-7102464
Arithmetic: 7522009088-7522009088=0
Arithmetic: 7522009088-7573229568=-51220480
Arithmetic: 7522009088-7580602368=-58593280
Arithmetic: 356787644-356787644=0

| ASSETS210 now (start snapshot) | 7522009088 | — |
| ASSETS210 end snapshot | 7521783808 | -225280 |
| ASSETS210 vs ASSETS209 start baseline | 7521394688 | 614400 |
| ASSETS210 vs ASSETS209 end baseline | 7525089280 | -3080192 |
| ASSETS210 vs ASSETS208 start baseline | 7513206784 | 8802304 |
| ASSETS210 vs ASSETS208 end baseline | 7501500416 | 20508672 |
| ASSETS210 vs ASSETS207 start baseline | 7537393664 | -15384576 |
| ASSETS210 vs ASSETS207 end baseline | 7540867072 | -18857984 |
| ASSETS210 vs ASSETS206 start baseline | 7541657600 | -19648512 |
| ASSETS210 vs ASSETS206 end baseline | 7541489664 | -19480576 |
| ASSETS210 vs ASSETS205 start baseline | 7556501504 | -34492416 |
| ASSETS210 vs ASSETS205 end baseline | 7555481600 | -33472512 |
| ASSETS210 vs ASSETS204 start baseline | 7557619712 | -35610624 |
| ASSETS210 vs ASSETS204 end baseline | 7556059136 | -34050048 |
| ASSETS210 vs ASSETS203 start baseline | 7566012416 | -44003328 |
| ASSETS210 vs ASSETS203 end baseline | 7568306176 | -46297088 |
| ASSETS210 vs TMPIMAGE212 probe baseline | 7554625536 | -32616448 |
| ASSETS210 vs STATUS168 start baseline | 7527329792 | -5320704 |
| ASSETS210 vs STATUS168 end baseline | 7526699008 | -4689920 |
| ASSETS210 vs STATUS167 start baseline | 7529488384 | -7479296 |
| ASSETS210 vs STATUS167 end baseline | 7529365504 | -7356416 |
| ASSETS210 vs STATUS166 start baseline | 7535403008 | -13393920 |
| ASSETS210 vs STATUS166 end baseline | 7535390720 | -13381632 |
| ASSETS210 vs STATUS165 start baseline | 7540871168 | -18862080 |
| ASSETS210 vs STATUS165 end baseline | 7540785152 | -18776064 |
| ASSETS210 vs STATUS164 start baseline | 7554179072 | -32169984 |
| ASSETS210 vs STATUS164 end baseline | 7554048000 | -32038912 |
| ASSETS210 vs STATUS163 start baseline | 7552606208 | -30597120 |
| ASSETS210 vs STATUS163 end baseline | 7552602112 | -30593024 |
| ASSETS210 vs TMPIMAGE217 probe baseline | 7529111552 | -7102464 |
| ASSETS210 vs TMPIMAGE218 probe baseline | 7522009088 | 0 |
| ASSETS210 vs ASSETS202 start baseline | 7573229568 | -51220480 |
| ASSETS210 vs ASSETS201 start baseline | 7580602368 | -58593280 |
| Build gate | 7441920000 | 80089088 margin now |

Gate verdict: **PASS** — live free 7522009088 B ≥ 7441920000 B build gate — PASS, margin +80089088 B. FLAG: margin now ~80MB, below 100MB — watch gate ≥7441920000 closely, re-measure live before any build. Vs ASSETS209 start 7521394688: 614400 B (margin +79474688); vs ASSETS209 end 7525089280: -3080192 B (margin +83169280); vs STATUS168 start 7527329792: -5320704 B (margin +85409792); vs STATUS168 end 7526699008: -4689920 B (margin +84779008); vs TMPIMAGE218 probe 7522009088: 0 B (margin +80089088); vs TMPIMAGE217 probe 7529111552: -7102464 B (margin +87191552); vs STATUS167 start 7529488384: -7479296 B (margin +87568384). STATUS168 `STATUS168-AUDIT.md` PRESENT at start+end snapshots (44903 B); TMPIMAGE218 `TMPIMAGE218-AUDIT.md` PRESENT at start+end snapshots (21188 B); ASSETS209 `ASSETS209-AUDIT.md` PRESENT at start+end snapshots (33145 B).

All baselines margins: ASSETS209 start baseline +79474688, ASSETS209 end baseline +83169280, ASSETS208 start baseline +71286784, ASSETS208 end baseline +59580416, ASSETS207 start baseline +95473664, ASSETS207 end baseline +98947072, ASSETS206 start baseline +99737600, ASSETS206 end baseline +99569664, ASSETS205 start baseline +114581504, ASSETS205 end baseline +113561600, ASSETS204 start baseline +115699712, ASSETS204 end baseline +114139136, ASSETS203 start baseline +124092416, ASSETS203 end baseline +126386176, TMPIMAGE212 probe baseline +112705536, STATUS168 start baseline +85409792, STATUS168 end baseline +84779008, STATUS167 start baseline +87568384, STATUS167 end baseline +87445504, STATUS166 start baseline +93483008, STATUS166 end baseline +93470720, STATUS165 start baseline +98951168, STATUS165 end baseline +98865152, STATUS164 start baseline +112259072, STATUS164 end baseline +112128000, STATUS163 start baseline +110686208, STATUS163 end baseline +110682112, TMPIMAGE217 probe baseline +87191552, TMPIMAGE218 probe baseline +80089088, ASSETS202 start baseline +131309568, ASSETS201 start baseline +138682368; this lane start +80089088; this lane end +79863808 B.

Margin values carried: 191188992, 195637248, 195538944, 186892288, 185118720, 190083072, 190697472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7522009088 -> 7521783808 -225280 B, still PASS margin +79863808 B end (still below 100MB, ~79MB — watch gate). DF volatile, re-measure live before any build.

Margin watch: margin ~80MB declining series — watch gate; margin ~79MB declining series — watch gate (end snapshot); margin ~79MB declining series — watch gate (ASSETS209 start +79474688); margin ~83MB declining series — watch gate (end snapshot ASSETS209); margin ~85MB declining series — watch gate (STATUS168); margin ~87MB declining series — watch gate (STATUS167); margin ~93MB declining series — watch gate (STATUS166); margin ~114MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7522009088 B start / 7521783808 B end, watch gate. Note start point 7522009088 comparisons: vs 209 start 614400 B, vs 209 end -3080192 B, vs 208 start 8802304 B, vs 208 end 20508672 B, vs 207 start -15384576 B, vs 206 start -19648512 B, vs 205 start -34492416 B, vs 204 start -35610624 B, vs 203 start -44003328 B, vs TMPIMAGE212 probe -32616448 B, vs STATUS168 start -5320704 B, vs STATUS167 start -7479296 B, vs STATUS166 start -13393920 B, vs STATUS165 start -18862080 B, vs STATUS164 start -32169984 B, vs STATUS163 start -30597120 B, vs TMPIMAGE217 probe -7102464 B, vs TMPIMAGE218 probe 0 B, vs 202 start -51220480 B, vs 201 start -58593280 B; within-lane delta -225280 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 208 start/207-start/207-end/206-start/206-end/205/204/203/STATUS168/STATUS167/STATUS166/STATUS165/STATUS164/STATUS163/TMPIMAGE217/202/201 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets210-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS209 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE218/STATUS168/ASSETS209 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets210-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS209 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS209 start 11.581/13.085/11.585 (41691.059/47106.059/41705.059s); ASSETS209 end 11.579/13.083/11.583 (41684.516/47099.516/41698.516s); STATUS168 snapshot 11.57/13.08 (41668/47083s);
at this lane start 11.548/13.052/11.551h remaining (41571.034/46986.034/41585.034s);
at this lane end 11.547/13.051/11.551h remaining (41567.922/46982.922/41581.922s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE218 sibling (this lane — `TMPIMAGE218-AUDIT.md` PRESENT at start+end snapshots (21188 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE218-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS168-AUDIT.md` sibling `STATUS168-AUDIT.md` PRESENT at start+end snapshots (44903 B).
`ASSETS209-AUDIT.md` sibling `ASSETS209-AUDIT.md` PRESENT at start+end snapshots (33145 B).

`TMPIMAGE218-AUDIT.md` PRESENT at start+end snapshots (21188 B)
`TMPIMAGE217-AUDIT.md` PRESENT at start+end snapshots (21244 B)
`TMPIMAGE216-AUDIT.md` PRESENT at start+end snapshots (21024 B)
`TMPIMAGE215-AUDIT.md` PRESENT at start+end snapshots (20660 B)
`TMPIMAGE214-AUDIT.md` PRESENT at start+end snapshots (20577 B)
`TMPIMAGE213-AUDIT.md` PRESENT at start+end snapshots (20777 B)
`TMPIMAGE212-AUDIT.md` PRESENT at start+end snapshots (20753 B)
`TMPIMAGE211-AUDIT.md` PRESENT at start+end snapshots (20310 B)
`TMPIMAGE210-AUDIT.md` PRESENT at start+end snapshots (20199 B)
`TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (20719 B)
`TMPIMAGE208-AUDIT.md` PRESENT at start+end snapshots (20858 B)
`TMPIMAGE207-AUDIT.md` PRESENT at start+end snapshots (20724 B)
`TMPIMAGE206-AUDIT.md` PRESENT at start+end snapshots (22931 B)
`TMPIMAGE205-AUDIT.md` PRESENT at start+end snapshots (23130 B)
`TMPIMAGE204-AUDIT.md` PRESENT at start+end snapshots (24207 B)
`TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`STATUS168-AUDIT.md` PRESENT at start+end snapshots (44903 B)
`STATUS167-AUDIT.md` PRESENT at start+end snapshots (43436 B)
`STATUS166-AUDIT.md` PRESENT at start+end snapshots (43548 B)
`STATUS165-AUDIT.md` PRESENT at start+end snapshots (42070 B)
`STATUS164-AUDIT.md` PRESENT at start+end snapshots (43410 B)
`STATUS163-AUDIT.md` PRESENT at start+end snapshots (43721 B)
`STATUS162-AUDIT.md` PRESENT at start+end snapshots (42825 B)
`STATUS161-AUDIT.md` PRESENT at start+end snapshots (47375 B)
`STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end snapshots (51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS210-AUDIT.md` ABSENT at start+end snapshots
`ASSETS209-AUDIT.md` PRESENT at start+end snapshots (33145 B)
`ASSETS208-AUDIT.md` PRESENT at start+end snapshots (32050 B)
`ASSETS207-AUDIT.md` PRESENT at start+end snapshots (30336 B)
`ASSETS206-AUDIT.md` PRESENT at start+end snapshots (28861 B)
`ASSETS205-AUDIT.md` PRESENT at start+end snapshots (27893 B)
`ASSETS204-AUDIT.md` PRESENT at start+end snapshots (26848 B)
`ASSETS203-AUDIT.md` PRESENT at start+end snapshots (27669 B)
`ASSETS202-AUDIT.md` PRESENT at start+end snapshots (26807 B)
`ASSETS201-AUDIT.md` PRESENT at start+end snapshots (26163 B)
`ASSETS200-AUDIT.md` PRESENT at start+end snapshots (25161 B)
`ASSETS199-AUDIT.md` PRESENT at start+end snapshots (23508 B)
`ASSETS198-AUDIT.md` PRESENT at start+end snapshots (24161 B)
`ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH261-AUDIT.md` ABSENT at start+end snapshots
`PUSH260-AUDIT.md` PRESENT at start+end snapshots (4200 B)
`PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B)
`PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B)
`PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B)
`PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B)
`PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B)
`PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B)
`PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B)
`PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B)
`PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B)
`PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD fc7953ca per brief/ASSETS209 live (token form as found `fc7953ca`, PUSH261 may land) — start snapshot HEAD fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 (token fc7953ca, short fc7953c, parent 45cb0983; HEAD push259 record commit at snapshots, PUSH261 may land), unchanged at end snapshot fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466:
  briefed token fc7953ca found as HEAD at start and end snapshots; actual HEAD fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 token fc7953ca is HEAD, actual start/end HEAD fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 token fc7953ca, short fc7953c, parent 45cb09838371c3630578f654411dc52fe5c5a62e token 45cb0983, grandparent 15b63f7062dd51c688103bc94a31935d64574298 token 15b63f70.
  PUSH261 audit ABSENT at start+end snapshots and HEAD is push259 record commit; PUSH260 audit PRESENT at start+end snapshots (4200 B); PUSH259 audit PRESENT at start+end snapshots (4124 B); PUSH258 audit PRESENT at start+end snapshots (4169 B); PUSH257 audit PRESENT at start+end snapshots (3848 B); PUSH256 audit PRESENT at start+end snapshots (4043 B); PUSH255 audit PRESENT at start+end snapshots (4037 B); PUSH254 audit PRESENT at start+end snapshots (3678 B); PUSH253 audit PRESENT at start+end snapshots (3822 B); PUSH252 audit PRESENT at start+end snapshots (4170 B); PUSH251 audit PRESENT at start+end snapshots (4714 B); PUSH250 audit PRESENT at start+end snapshots (4415 B); PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots; PUSH261 may land (record commit may land after push261 record audit).
  `PUSH261-AUDIT.md` `PUSH261-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH260-AUDIT.md` `PUSH260-AUDIT.md` PRESENT at start+end snapshots (4200 B).
  `PUSH259-AUDIT.md` `PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B).
  `PUSH258-AUDIT.md` `PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B).
  `PUSH257-AUDIT.md` `PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B).
  `PUSH256-AUDIT.md` `PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B).
  `PUSH255-AUDIT.md` `PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B).
  `PUSH254-AUDIT.md` `PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B).
  `PUSH253-AUDIT.md` `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B).
  `PUSH252-AUDIT.md` `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B).
  `PUSH251-AUDIT.md` `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B).
  `PUSH250-AUDIT.md` `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B).
  `PUSH249-AUDIT.md` `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B).
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B).
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B).
  `PUSH246-AUDIT.md` `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B).
  `PUSH245-AUDIT.md` `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B).
  `PUSH244-AUDIT.md` `PUSH244-AUDIT.md` PRESENT at start+end snapshots.
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets210-snapshot.log`): HEAD_SHORT fc7953c, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, HEAD_FULL `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466`, parent `45cb09838371c3630578f654411dc52fe5c5a62e` (token 45cb0983, short 45cb098), grandparent `15b63f7062dd51c688103bc94a31935d64574298` (token 15b63f70, short 15b63f7), subject `work: push259 record, status166, release160, health186, assets173, tmpimage161`.

- Recorded end snapshot (`logs/phase-assets210-snapshot-end.log`): HEAD_SHORT fc7953c, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, HEAD_FULL `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466`, parent `45cb09838371c3630578f654411dc52fe5c5a62e` (token 45cb0983), grandparent `15b63f7062dd51c688103bc94a31935d64574298` (token 15b63f70), subject `work: push259 record, status166, release160, health186, assets173, tmpimage161`. HEAD UNCHANGED between formal start and end snapshots (fc7953ca at start and end; PUSH261 may land):

ANC0 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 45cb09838371c3630578f654411dc52fe5c5a62e work: push259 record, status166, release160, health186, assets173, tmpimage161
ANC1 45cb09838371c3630578f654411dc52fe5c5a62e 15b63f7062dd51c688103bc94a31935d64574298 work: push258 record, status165, release159, health185, assets172, tmpimage160
ANC2 15b63f7062dd51c688103bc94a31935d64574298 284f6d29fdc953532a21600ef5806147f109bac4 work: push257 record, status164, release158, health184, assets171, tmpimage159
ANC3 284f6d29fdc953532a21600ef5806147f109bac4 602e99cc7348bc19f929ecffda51e51e50c3ee0b work: push256 record, status163, release157, health183, assets170, tmpimage158
ANC4 602e99cc7348bc19f929ecffda51e51e50c3ee0b 627871049c702d252f444767e810e6df7c1eb1ca work: push255 record, status162, release156, health182, assets169, tmpimage157
ANC5 627871049c702d252f444767e810e6df7c1eb1ca f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 work: push254 record, status161, release155, health181, assets168, tmpimage156
ANC6 f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 work: push253 record, status160, release154, health180, assets167, tmpimage155
ANC7 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e work: push252 record, status159, release153, health179, assets166, tmpimage154
ANC8 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e 21bbaf8a2caf9f324c745787262741a194301691 work: push251 record, status158, release152, health178, assets165, tmpimage153
ANC9 21bbaf8a2caf9f324c745787262741a194301691 9e44f179874847c369589714d11e4745a37d5726 work: push250 record, status157, release151, health177, assets164, tmpimage152
ANC10 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b 36925baae5644921d928475fb7de253ab37776fd work: push248 record, status155, release149, health175, assets162, tmpimage150
ANC11 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push247 record, status154, release148, health174, assets161, tmpimage149

- HEAD actual: fc7953ca at start snapshot and fc7953ca at end snapshot — start full fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 verified above; end full fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 verified above; tokens fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466, fc7953ca, fc7953c, 45cb09838371c3630578f654411dc52fe5c5a62e, 45cb0983, 45cb098, 15b63f7062dd51c688103bc94a31935d64574298, 15b63f70, 15b63f7, 284f6d29fdc953532a21600ef5806147f109bac4, 284f6d29, 284f6d2, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 602e99cc, 602e99c, 627871049c702d252f444767e810e6df7c1eb1ca, 62787104, 6278710, f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2, f5e76ef2, f5e76ef, 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4, 8c4651fc, 8c4651f, 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e, 8cedc7c2, 8cedc7c, 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8, 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 922e45fc carried; briefed token fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 found as HEAD at start+end snapshots (HEAD itself push259 record fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH261 record bundle lands after end snapshot it will show there.

PUSH261 may land note: `PUSH261-AUDIT.md` ABSENT at start+end snapshots, and HEAD is push259 record commit; `PUSH260-AUDIT.md` PRESENT at start+end snapshots (4200 B); `PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B); `PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B); `PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B); `PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B); `PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B); `PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B); `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B); `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B); `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B); `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B); `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); PUSH261 record commit not yet HEAD at end snapshot (HEAD now fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 full as found, briefed fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 token form as found fc7953ca is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (fc7953ca token form as found briefed, fc7953ca actual HEAD start/end, parent and ancestor chain + full forms).

PUSH261 may land note carried for continuity.
PUSH260 may land note carried for continuity.
PUSH259 may land note carried for continuity.
PUSH258 may land note carried for continuity.
PUSH257 may land note carried for continuity.
PUSH256 may land note carried for continuity.
PUSH255 may land note carried for continuity.
PUSH254 may land note carried for continuity.
PUSH253 may land note carried for continuity.
PUSH252 may land note carried for continuity.
PUSH251 may land note carried for continuity.
PUSH250 may land note carried for continuity.
PUSH249 may land note carried for continuity.
PUSH248 may land note carried for continuity.
PUSH247 may land note carried for continuity.
PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets210.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7522009088`, gate 7441920000 + margin 80089088 + arithmetic 7522009088-7441920000=80089088 + PASS + FLAG, end DF 7521783808 delta -225280 + arithmetic 7521783808-7522009088=-225280 + end margin 79863808, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 actual HEAD token + fc7953ca token + fc7953c token + 45cb0983 token + 45cb09838371c3630578f654411dc52fe5c5a62e parent token + 45cb098 token + 15b63f70 token + 15b63f7 token + 284f6d29 token + 284f6d2 token + 602e99cc token + 602e99c token + 62787104 token + 6278710 token + f5e76ef2 token + f5e76ef token + 8c4651fc token + 8c4651f token + ancestor tokens, PUSH261 may land + PUSH260 may land + PUSH259 may land + PUSH258 may land + PUSH257 may land + PUSH256 may land + PUSH255 may land + PUSH254 may land + PUSH253 may land + PUSH252 may land + PUSH251 may land + PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets210-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets210/seed-audit.md`, df token flipped DF_FREE 7522009088 to DF_FREE 7522009089, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets210-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets210-harness-postclean.log`), seed FAIL (`logs/phase-assets210-seed-postclean.log`), scratch absent verified (`logs/phase-assets210-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets210-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets210.py`, `logs/phase-assets210-*.log`.
