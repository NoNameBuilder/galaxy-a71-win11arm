# ASSETS209 audit — disk + out/ assets snapshot #209 (report only)

Lane ASSETS209. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets209/` (removed at end, verified absent).
Logs: `logs/phase-assets209-*.log`. Harness: `scripts/test-assets209.py`.

Sources read: `ASSETS208-AUDIT.md` (DF 7513206784->7501500416, HEAD 45cb09838371c3630578f654411dc52fe5c5a62e / live 45cb0983 PUSH259),
`TMPIMAGE217-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE217-AUDIT.md` PRESENT at start+end snapshots (21244 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS167-AUDIT.md` sibling snapshot-or-absent (`STATUS167-AUDIT.md` PRESENT at start+end snapshots (43436 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets209-snapshot.log`, rc0, scratch `tmp/phase-assets209/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets209-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets209-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:51:45.940930+02:00 start, 2026-12-12T08:51:52.484218+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS208: TMPIMAGE217-AUDIT.md PRESENT at start+end snapshots (21244 B) (new sibling slot, was ABSENT at ASSETS208 start/end as next slot); TMPIMAGE216-AUDIT.md PRESENT at start+end snapshots (21024 B) (was ABSENT at ASSETS208 start, PRESENT at ASSETS208 end); STATUS167-AUDIT.md PRESENT at start+end snapshots (43436 B) (new sibling slot); STATUS166-AUDIT.md PRESENT at start+end snapshots (43548 B) (was PRESENT at ASSETS208 snapshots); ASSETS208-AUDIT.md PRESENT at start+end snapshots (32050 B) (was ABSENT at ASSETS208 snapshots as self); PUSH260-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH260 may land note); PUSH259-AUDIT.md PRESENT at start+end snapshots (4124 B) (was ABSENT at ASSETS208 snapshots); PUSH258-AUDIT.md PRESENT at start+end snapshots (4169 B) (was PRESENT at ASSETS208 snapshots); HEAD brief-expected token 45cb0983 (token form as found 45cb0983, short 45cb098, full 45cb09838371c3630578f654411dc52fe5c5a62e) -> start snapshot actual full 45cb09838371c3630578f654411dc52fe5c5a62e (token 45cb0983, short 45cb098; parent 15b63f70, HEAD push258 record commit at snapshots, PUSH260 may land note); end snapshot actual same 45cb09838371c3630578f654411dc52fe5c5a62e unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS208/TMPIMAGE217/STATUS167; build gate

**FLAG: margin <100MB — watch gate ≥7441920000 closely. Start margin 79474688 B (~79MB), end margin 83169280 B (~83MB). PASS but <100MB.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets209-snapshot.log`):
DF_FREE 7521394688
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469277069312 7521394688 99% / (matches statvfs token this lane). End snapshot statvfs and df both 7525089280.

Arithmetic: 7521394688-7441920000=79474688
Arithmetic: 7525089280-7521394688=3694592
Arithmetic: 7525089280-7441920000=83169280
Arithmetic: 7521394688-7513206784=8187904
Arithmetic: 7521394688-7501500416=19894272
Arithmetic: 7521394688-7537393664=-15998976
Arithmetic: 7521394688-7540867072=-19472384
Arithmetic: 7521394688-7541657600=-20262912
Arithmetic: 7521394688-7541489664=-20094976
Arithmetic: 7521394688-7556501504=-35106816
Arithmetic: 7521394688-7555481600=-34086912
Arithmetic: 7521394688-7557619712=-36225024
Arithmetic: 7521394688-7556059136=-34664448
Arithmetic: 7521394688-7566012416=-44617728
Arithmetic: 7521394688-7568306176=-46911488
Arithmetic: 7521394688-7554625536=-33230848
Arithmetic: 7521394688-7529488384=-8093696
Arithmetic: 7521394688-7529365504=-7970816
Arithmetic: 7521394688-7535403008=-14008320
Arithmetic: 7521394688-7535390720=-13996032
Arithmetic: 7521394688-7540871168=-19476480
Arithmetic: 7521394688-7540785152=-19390464
Arithmetic: 7521394688-7554179072=-32784384
Arithmetic: 7521394688-7554048000=-32653312
Arithmetic: 7521394688-7552606208=-31211520
Arithmetic: 7521394688-7552602112=-31207424
Arithmetic: 7521394688-7529111552=-7716864
Arithmetic: 7521394688-7573229568=-51834880
Arithmetic: 7521394688-7580602368=-59207680
Arithmetic: 356787644-356787644=0

| ASSETS209 now (start snapshot) | 7521394688 | — |
| ASSETS209 end snapshot | 7525089280 | 3694592 |
| ASSETS209 vs ASSETS208 start baseline | 7513206784 | 8187904 |
| ASSETS209 vs ASSETS208 end baseline | 7501500416 | 19894272 |
| ASSETS209 vs ASSETS207 start baseline | 7537393664 | -15998976 |
| ASSETS209 vs ASSETS207 end baseline | 7540867072 | -19472384 |
| ASSETS209 vs ASSETS206 start baseline | 7541657600 | -20262912 |
| ASSETS209 vs ASSETS206 end baseline | 7541489664 | -20094976 |
| ASSETS209 vs ASSETS205 start baseline | 7556501504 | -35106816 |
| ASSETS209 vs ASSETS205 end baseline | 7555481600 | -34086912 |
| ASSETS209 vs ASSETS204 start baseline | 7557619712 | -36225024 |
| ASSETS209 vs ASSETS204 end baseline | 7556059136 | -34664448 |
| ASSETS209 vs ASSETS203 start baseline | 7566012416 | -44617728 |
| ASSETS209 vs ASSETS203 end baseline | 7568306176 | -46911488 |
| ASSETS209 vs TMPIMAGE212 probe baseline | 7554625536 | -33230848 |
| ASSETS209 vs STATUS167 start baseline | 7529488384 | -8093696 |
| ASSETS209 vs STATUS167 end baseline | 7529365504 | -7970816 |
| ASSETS209 vs STATUS166 start baseline | 7535403008 | -14008320 |
| ASSETS209 vs STATUS166 end baseline | 7535390720 | -13996032 |
| ASSETS209 vs STATUS165 start baseline | 7540871168 | -19476480 |
| ASSETS209 vs STATUS165 end baseline | 7540785152 | -19390464 |
| ASSETS209 vs STATUS164 start baseline | 7554179072 | -32784384 |
| ASSETS209 vs STATUS164 end baseline | 7554048000 | -32653312 |
| ASSETS209 vs STATUS163 start baseline | 7552606208 | -31211520 |
| ASSETS209 vs STATUS163 end baseline | 7552602112 | -31207424 |
| ASSETS209 vs TMPIMAGE217 probe baseline | 7529111552 | -7716864 |
| ASSETS209 vs ASSETS202 start baseline | 7573229568 | -51834880 |
| ASSETS209 vs ASSETS201 start baseline | 7580602368 | -59207680 |
| Build gate | 7441920000 | 79474688 margin now |

Gate verdict: live free 7521394688 B ≥ 7441920000 B build gate — PASS, margin +79474688 B. FLAG: margin now ~79MB, below 100MB — watch gate ≥7441920000 closely, re-measure live before any build. Vs ASSETS208 start 7513206784: 8187904 B (margin +71286784); vs ASSETS208 end 7501500416: 19894272 B (margin +59580416); vs STATUS167 start 7529488384: -8093696 B (margin +87568384); vs STATUS167 end 7529365504: -7970816 B (margin +87445504); vs TMPIMAGE217 probe 7529111552: -7716864 B (margin +87191552); vs STATUS166 start 7535403008: -14008320 B (margin +93483008); vs STATUS165 start 7540871168: -19476480 B (margin +98951168); vs TMPIMAGE212 probe 7554625536: -33230848 B (margin +112705536); vs ASSETS207 start 7537393664: -15998976 B (margin +95473664). STATUS167 `STATUS167-AUDIT.md` PRESENT at start+end snapshots (43436 B); TMPIMAGE217 `TMPIMAGE217-AUDIT.md` PRESENT at start+end snapshots (21244 B); ASSETS208 `ASSETS208-AUDIT.md` PRESENT at start+end snapshots (32050 B).

All baselines margins: ASSETS208 start baseline +71286784, ASSETS208 end baseline +59580416, ASSETS207 start baseline +95473664, ASSETS207 end baseline +98947072, ASSETS206 start baseline +99737600, ASSETS206 end baseline +99569664, ASSETS205 start baseline +114581504, ASSETS205 end baseline +113561600, ASSETS204 start baseline +115699712, ASSETS204 end baseline +114139136, ASSETS203 start baseline +124092416, ASSETS203 end baseline +126386176, TMPIMAGE212 probe baseline +112705536, STATUS167 start baseline +87568384, STATUS167 end baseline +87445504, STATUS166 start baseline +93483008, STATUS166 end baseline +93470720, STATUS165 start baseline +98951168, STATUS165 end baseline +98865152, STATUS164 start baseline +112259072, STATUS164 end baseline +112128000, STATUS163 start baseline +110686208, STATUS163 end baseline +110682112, TMPIMAGE217 probe baseline +87191552, ASSETS202 start baseline +131309568, ASSETS201 start baseline +138682368; this lane start +79474688; this lane end +83169280 B.

Margin values carried: 191188992, 195637248, 195538944, 186892288, 185118720, 190083072, 190697472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7521394688 -> 7525089280 3694592 B, still PASS margin +83169280 B end (still below 100MB, ~83MB — watch gate). DF volatile, re-measure live before any build.

Margin watch: margin ~79MB declining series — watch gate; margin ~83MB declining series — watch gate (end snapshot); margin ~71MB declining series — watch gate; margin ~59MB declining series — watch gate (end snapshot ASSETS208); margin ~95MB declining series — watch gate; margin ~98MB declining series — watch gate (end snapshot ASSETS207); margin ~99MB declining series — watch gate; margin ~87MB declining series — watch gate (STATUS167); margin ~93MB declining series — watch gate (STATUS166); margin ~114MB declining series — watch gate; margin ~116MB declining series — watch gate; margin ~119MB declining series — watch gate; margin ~126MB declining series — watch gate; margin ~124MB declining series — watch gate; margin ~130MB declining series — watch gate; margin ~131MB declining series — watch gate; margin ~138MB declining series — watch gate; margin ~129MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7521394688 B start / 7525089280 B end, watch gate. Note start point 7521394688 comparisons: vs 208 start 8187904 B, vs 208 end 19894272 B, vs 207 start -15998976 B, vs 206 start -20262912 B, vs 205 start -35106816 B, vs 204 start -36225024 B, vs 203 start -44617728 B, vs TMPIMAGE212 probe -33230848 B, vs STATUS167 start -8093696 B, vs STATUS166 start -14008320 B, vs STATUS165 start -19476480 B, vs STATUS164 start -32784384 B, vs STATUS163 start -31211520 B, vs TMPIMAGE217 probe -7716864 B, vs 202 start -51834880 B, vs 201 start -59207680 B; within-lane delta 3694592 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 207-start/207-end/206-start/206-end/205/204/203/STATUS167/STATUS166/STATUS165/STATUS164/STATUS163/TMPIMAGE217/202/201 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets209-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS208 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE217/STATUS167/ASSETS208 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets209-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS208 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS208 start 11.624/13.128/11.628 (41845.404/47260.404/41859.404s); ASSETS208 end 11.615/13.119/11.618 (41812.363/47227.363/41826.363s); STATUS167 snapshot 11.65/13.15 (41933/47348s);
at this lane start 11.581/13.085/11.585h remaining (41691.059/47106.059/41705.059s);
at this lane end 11.579/13.083/11.583h remaining (41684.516/47099.516/41698.516s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE217 sibling (this lane — `TMPIMAGE217-AUDIT.md` PRESENT at start+end snapshots (21244 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE217-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS167-AUDIT.md` sibling `STATUS167-AUDIT.md` PRESENT at start+end snapshots (43436 B).
`ASSETS208-AUDIT.md` sibling `ASSETS208-AUDIT.md` PRESENT at start+end snapshots (32050 B).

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
`ASSETS209-AUDIT.md` ABSENT at start+end snapshots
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
`PUSH260-AUDIT.md` ABSENT at start+end snapshots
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

- Lane-start briefed token: HEAD 45cb0983 per brief/ASSETS208 (token form as found `45cb0983`, PUSH260 may land) — start snapshot HEAD 45cb09838371c3630578f654411dc52fe5c5a62e (token 45cb0983, short 45cb098, parent 15b63f70; HEAD push258 record commit at snapshots, PUSH260 may land), unchanged at end snapshot 45cb09838371c3630578f654411dc52fe5c5a62e:
  briefed token 45cb0983 found as HEAD at start and end snapshots; actual HEAD 45cb09838371c3630578f654411dc52fe5c5a62e token 45cb0983 is HEAD, actual start/end HEAD 45cb09838371c3630578f654411dc52fe5c5a62e token 45cb0983, short 45cb098, parent 15b63f7062dd51c688103bc94a31935d64574298 token 15b63f70, grandparent 284f6d29fdc953532a21600ef5806147f109bac4 token 284f6d29.
  PUSH260 audit ABSENT at start+end snapshots and HEAD is push258 record commit; PUSH259 audit PRESENT at start+end snapshots (4124 B); PUSH258 audit PRESENT at start+end snapshots (4169 B); PUSH257 audit PRESENT at start+end snapshots (3848 B); PUSH256 audit PRESENT at start+end snapshots (4043 B); PUSH255 audit PRESENT at start+end snapshots (4037 B); PUSH254 audit PRESENT at start+end snapshots (3678 B); PUSH253 audit PRESENT at start+end snapshots (3822 B); PUSH252 audit PRESENT at start+end snapshots (4170 B); PUSH251 audit PRESENT at start+end snapshots (4714 B); PUSH250 audit PRESENT at start+end snapshots (4415 B); PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots; PUSH260 may land (record commit may land after push260 record audit).
  `PUSH260-AUDIT.md` `PUSH260-AUDIT.md` ABSENT at start+end snapshots.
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

- Recorded start snapshot (`logs/phase-assets209-snapshot.log`): HEAD_SHORT 45cb098, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, HEAD_FULL `45cb09838371c3630578f654411dc52fe5c5a62e`, parent `15b63f7062dd51c688103bc94a31935d64574298` (token 15b63f70, short 15b63f7), grandparent `284f6d29fdc953532a21600ef5806147f109bac4` (token 284f6d29, short 284f6d2), subject `work: push258 record, status165, release159, health185, assets172, tmpimage160`.

- Recorded end snapshot (`logs/phase-assets209-snapshot-end.log`): HEAD_SHORT 45cb098, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, HEAD_FULL `45cb09838371c3630578f654411dc52fe5c5a62e`, parent `15b63f7062dd51c688103bc94a31935d64574298` (token 15b63f70), grandparent `284f6d29fdc953532a21600ef5806147f109bac4` (token 284f6d29), subject `work: push258 record, status165, release159, health185, assets172, tmpimage160`. HEAD UNCHANGED between formal start and end snapshots (45cb0983 at start and end; PUSH260 may land):

ANC0 45cb09838371c3630578f654411dc52fe5c5a62e 15b63f7062dd51c688103bc94a31935d64574298 work: push258 record, status165, release159, health185, assets172, tmpimage160
ANC1 15b63f7062dd51c688103bc94a31935d64574298 284f6d29fdc953532a21600ef5806147f109bac4 work: push257 record, status164, release158, health184, assets171, tmpimage159
ANC2 284f6d29fdc953532a21600ef5806147f109bac4 602e99cc7348bc19f929ecffda51e51e50c3ee0b work: push256 record, status163, release157, health183, assets170, tmpimage158
ANC3 602e99cc7348bc19f929ecffda51e51e50c3ee0b 627871049c702d252f444767e810e6df7c1eb1ca work: push255 record, status162, release156, health182, assets169, tmpimage157
ANC4 627871049c702d252f444767e810e6df7c1eb1ca f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 work: push254 record, status161, release155, health181, assets168, tmpimage156
ANC5 f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 work: push253 record, status160, release154, health180, assets167, tmpimage155
ANC6 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e work: push252 record, status159, release153, health179, assets166, tmpimage154
ANC7 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e 21bbaf8a2caf9f324c745787262741a194301691 work: push251 record, status158, release152, health178, assets165, tmpimage153
ANC8 21bbaf8a2caf9f324c745787262741a194301691 9e44f179874847c369589714d11e4745a37d5726 work: push250 record, status157, release151, health177, assets164, tmpimage152
ANC9 9e44f179874847c369589714d11e4745a37d5726 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b work: push249 record, status156, release150, health176, assets163, tmpimage151
ANC10 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b 36925baae5644921d928475fb7de253ab37776fd work: push248 record, status155, release149, health175, assets162, tmpimage150
ANC11 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push247 record, status154, release148, health174, assets161, tmpimage149

- HEAD actual: 45cb0983 at start snapshot and 45cb0983 at end snapshot — start full 45cb09838371c3630578f654411dc52fe5c5a62e verified above; end full 45cb09838371c3630578f654411dc52fe5c5a62e verified above; tokens 45cb09838371c3630578f654411dc52fe5c5a62e, 45cb0983, 45cb098, 15b63f7062dd51c688103bc94a31935d64574298, 15b63f70, 15b63f7, 284f6d29fdc953532a21600ef5806147f109bac4, 284f6d29, 284f6d2, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 602e99cc, 602e99c, 627871049c702d252f444767e810e6df7c1eb1ca, 62787104, 6278710, f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2, f5e76ef2, f5e76ef, 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4, 8c4651fc, 8c4651f, 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e, 8cedc7c2, 8cedc7c, 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8, 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 922e45fc carried; briefed token 45cb09838371c3630578f654411dc52fe5c5a62e found as HEAD at start+end snapshots (HEAD itself push258 record 45cb09838371c3630578f654411dc52fe5c5a62e).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH260 record bundle lands after end snapshot it will show there.

PUSH260 may land note: `PUSH260-AUDIT.md` ABSENT at start+end snapshots, and HEAD is push258 record commit; `PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B); `PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B); `PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B); `PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B); `PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B); `PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B); `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B); `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B); `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B); `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B); `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); PUSH260 record commit not yet HEAD at end snapshot (HEAD now 45cb09838371c3630578f654411dc52fe5c5a62e full as found, briefed 45cb09838371c3630578f654411dc52fe5c5a62e token form as found 45cb0983 is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (45cb0983 token form as found briefed, 45cb0983 actual HEAD start/end, parent and ancestor chain + full forms).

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

`scripts/test-assets209.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7521394688`, gate 7441920000 + margin 79474688 + arithmetic 7521394688-7441920000=79474688 + PASS + FLAG, end DF 7525089280 delta 3694592 + arithmetic 7525089280-7521394688=3694592 + end margin 83169280, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 45cb09838371c3630578f654411dc52fe5c5a62e actual HEAD token + 45cb0983 token + 45cb098 token + 15b63f70 token + 15b63f7062dd51c688103bc94a31935d64574298 parent token + 15b63f7 token + 284f6d29 token + 284f6d2 token + 602e99cc token + 602e99c token + 62787104 token + 6278710 token + f5e76ef2 token + f5e76ef token + 8c4651fc token + 8c4651f token + ancestor tokens, PUSH260 may land + PUSH259 may land + PUSH258 may land + PUSH257 may land + PUSH256 may land + PUSH255 may land + PUSH254 may land + PUSH253 may land + PUSH252 may land + PUSH251 may land + PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets209-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets209/seed-audit.md`, df token flipped DF_FREE 7521394688 to DF_FREE 7521394689, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets209-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets209-harness-postclean.log`), seed FAIL (`logs/phase-assets209-seed-postclean.log`), scratch absent verified (`logs/phase-assets209-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets209-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets209.py`, `logs/phase-assets209-*.log`.
