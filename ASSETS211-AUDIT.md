# ASSETS211 audit — disk + out/ assets snapshot #211 (report only)

Lane ASSETS211. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets211/` (removed at end, verified absent).
Logs: `logs/phase-assets211-*.log`. Harness: `scripts/test-assets211.py`.

**GATE ≥7441920000: PASS (start and end) but FLAG margin <100MB — start margin 66056192 B (~66MB), end margin 68698112 B (~68MB). Re-measure live before any build.**

Sources read: `ASSETS210-AUDIT.md` (DF 7522009088->7521783808, HEAD snapshot fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 / live 0a1a50d0490fe816f3232a587f84af70e4927d56 PUSH261, margin ~79MB FLAG),
`TMPIMAGE220-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE220-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS169-AUDIT.md` sibling snapshot-or-absent (`STATUS169-AUDIT.md` PRESENT at start+end snapshots (46556 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets211-snapshot.log`, rc0, scratch `tmp/phase-assets211/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets211-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets211-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:56:06.535392+02:00 start, 2026-12-12T08:56:10.103824+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS210: TMPIMAGE220-AUDIT.md ABSENT at start+end snapshots (new sibling slot, TMPIMAGE220 may land); TMPIMAGE219-AUDIT.md PRESENT at start+end snapshots (20929 B) (new sibling slot, was ABSENT at ASSETS210 snapshots); TMPIMAGE218-AUDIT.md PRESENT at start+end snapshots (21188 B) (was PRESENT at ASSETS210 snapshots); STATUS169-AUDIT.md PRESENT at start+end snapshots (46556 B) (new sibling slot); STATUS168-AUDIT.md PRESENT at start+end snapshots (44903 B) (was PRESENT at ASSETS210 snapshots); ASSETS210-AUDIT.md PRESENT at start+end snapshots (34146 B) (was ABSENT at ASSETS210 snapshots as self); ASSETS211-AUDIT.md ABSENT at start+end snapshots (self); PUSH262-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH262 may land note); PUSH261-AUDIT.md PRESENT at start+end snapshots (4210 B) (was ABSENT at ASSETS210 snapshots); PUSH260-AUDIT.md PRESENT at start+end snapshots (4200 B) (was PRESENT at ASSETS210 snapshots); HEAD brief-expected token 0a1a50d0 (token form as found 0a1a50d0, short 0a1a50d, full 0a1a50d0490fe816f3232a587f84af70e4927d56) -> start snapshot actual full 0a1a50d0490fe816f3232a587f84af70e4927d56 (token 0a1a50d0, short 0a1a50d; parent fc7953ca, HEAD push260 record commit at snapshots, PUSH262 may land note); end snapshot actual same 0a1a50d0490fe816f3232a587f84af70e4927d56 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS210/TMPIMAGE219/STATUS169; build gate

**FLAG: margin <100MB — watch gate ≥7441920000 closely. Start margin 66056192 B (~66MB), end margin 68698112 B (~68MB). PASS but <100MB. Gate ≥7441920000: PASS (start and end). Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets211-snapshot.log`):
DF_FREE 7507976192
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469290487808 7507976192 99% / (matches statvfs token this lane). End snapshot statvfs and df both 7510618112.

Arithmetic: 7507976192-7441920000=66056192
Arithmetic: 7510618112-7507976192=2641920
Arithmetic: 7510618112-7441920000=68698112
Arithmetic: 7507976192-7522009088=-14032896
Arithmetic: 7507976192-7521783808=-13807616
Arithmetic: 7507976192-7521394688=-13418496
Arithmetic: 7507976192-7525089280=-17113088
Arithmetic: 7507976192-7513206784=-5230592
Arithmetic: 7507976192-7501500416=6475776
Arithmetic: 7507976192-7537393664=-29417472
Arithmetic: 7507976192-7540867072=-32890880
Arithmetic: 7507976192-7541657600=-33681408
Arithmetic: 7507976192-7541489664=-33513472
Arithmetic: 7507976192-7556501504=-48525312
Arithmetic: 7507976192-7555481600=-47505408
Arithmetic: 7507976192-7557619712=-49643520
Arithmetic: 7507976192-7556059136=-48082944
Arithmetic: 7507976192-7566012416=-58036224
Arithmetic: 7507976192-7568306176=-60329984
Arithmetic: 7507976192-7554625536=-46649344
Arithmetic: 7507976192-7514079232=-6103040
Arithmetic: 7507976192-7513812992=-5836800
Arithmetic: 7507976192-7527329792=-19353600
Arithmetic: 7507976192-7526699008=-18722816
Arithmetic: 7507976192-7529488384=-21512192
Arithmetic: 7507976192-7529365504=-21389312
Arithmetic: 7507976192-7535403008=-27426816
Arithmetic: 7507976192-7535390720=-27414528
Arithmetic: 7507976192-7540871168=-32894976
Arithmetic: 7507976192-7540785152=-32808960
Arithmetic: 7507976192-7554179072=-46202880
Arithmetic: 7507976192-7554048000=-46071808
Arithmetic: 7507976192-7552606208=-44630016
Arithmetic: 7507976192-7552602112=-44625920
Arithmetic: 7507976192-7529111552=-21135360
Arithmetic: 7507976192-7522009088=-14032896
Arithmetic: 7507976192-7516893184=-8916992
Arithmetic: 7507976192-7573229568=-65253376
Arithmetic: 7507976192-7580602368=-72626176
Arithmetic: 356787644-356787644=0

| ASSETS211 now (start snapshot) | 7507976192 | — |
| ASSETS211 end snapshot | 7510618112 | 2641920 |
| ASSETS211 vs ASSETS210 start baseline | 7522009088 | -14032896 |
| ASSETS211 vs ASSETS210 end baseline | 7521783808 | -13807616 |
| ASSETS211 vs ASSETS209 start baseline | 7521394688 | -13418496 |
| ASSETS211 vs ASSETS209 end baseline | 7525089280 | -17113088 |
| ASSETS211 vs ASSETS208 start baseline | 7513206784 | -5230592 |
| ASSETS211 vs ASSETS208 end baseline | 7501500416 | 6475776 |
| ASSETS211 vs ASSETS207 start baseline | 7537393664 | -29417472 |
| ASSETS211 vs ASSETS207 end baseline | 7540867072 | -32890880 |
| ASSETS211 vs ASSETS206 start baseline | 7541657600 | -33681408 |
| ASSETS211 vs ASSETS206 end baseline | 7541489664 | -33513472 |
| ASSETS211 vs ASSETS205 start baseline | 7556501504 | -48525312 |
| ASSETS211 vs ASSETS205 end baseline | 7555481600 | -47505408 |
| ASSETS211 vs ASSETS204 start baseline | 7557619712 | -49643520 |
| ASSETS211 vs ASSETS204 end baseline | 7556059136 | -48082944 |
| ASSETS211 vs ASSETS203 start baseline | 7566012416 | -58036224 |
| ASSETS211 vs ASSETS203 end baseline | 7568306176 | -60329984 |
| ASSETS211 vs TMPIMAGE212 probe baseline | 7554625536 | -46649344 |
| ASSETS211 vs STATUS169 start baseline | 7514079232 | -6103040 |
| ASSETS211 vs STATUS169 end baseline | 7513812992 | -5836800 |
| ASSETS211 vs STATUS168 start baseline | 7527329792 | -19353600 |
| ASSETS211 vs STATUS168 end baseline | 7526699008 | -18722816 |
| ASSETS211 vs STATUS167 start baseline | 7529488384 | -21512192 |
| ASSETS211 vs STATUS167 end baseline | 7529365504 | -21389312 |
| ASSETS211 vs STATUS166 start baseline | 7535403008 | -27426816 |
| ASSETS211 vs STATUS166 end baseline | 7535390720 | -27414528 |
| ASSETS211 vs STATUS165 start baseline | 7540871168 | -32894976 |
| ASSETS211 vs STATUS165 end baseline | 7540785152 | -32808960 |
| ASSETS211 vs STATUS164 start baseline | 7554179072 | -46202880 |
| ASSETS211 vs STATUS164 end baseline | 7554048000 | -46071808 |
| ASSETS211 vs STATUS163 start baseline | 7552606208 | -44630016 |
| ASSETS211 vs STATUS163 end baseline | 7552602112 | -44625920 |
| ASSETS211 vs TMPIMAGE217 probe baseline | 7529111552 | -21135360 |
| ASSETS211 vs TMPIMAGE218 probe baseline | 7522009088 | -14032896 |
| ASSETS211 vs TMPIMAGE219 probe baseline | 7516893184 | -8916992 |
| ASSETS211 vs ASSETS202 start baseline | 7573229568 | -65253376 |
| ASSETS211 vs ASSETS201 start baseline | 7580602368 | -72626176 |
| Build gate | 7441920000 | 66056192 margin now |

Gate verdict: **PASS** — live free 7507976192 B ≥ 7441920000 B build gate — PASS, margin +66056192 B. FLAG: margin now ~66MB, below 100MB — watch gate ≥7441920000 closely, re-measure live before any build. Vs ASSETS210 start 7522009088: -14032896 B (margin +80089088); vs ASSETS210 end 7521783808: -13807616 B (margin +79863808); vs STATUS169 start 7514079232: -6103040 B (margin +72159232); vs STATUS169 end 7513812992: -5836800 B (margin +71892992); vs TMPIMAGE219 probe 7516893184: -8916992 B (margin +74973184); vs TMPIMAGE218 probe 7522009088: -14032896 B (margin +80089088); vs STATUS168 start 7527329792: -19353600 B (margin +85409792). STATUS169 `STATUS169-AUDIT.md` PRESENT at start+end snapshots (46556 B); TMPIMAGE220 `TMPIMAGE220-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE219 `TMPIMAGE219-AUDIT.md` PRESENT at start+end snapshots (20929 B); ASSETS210 `ASSETS210-AUDIT.md` PRESENT at start+end snapshots (34146 B).

All baselines margins: ASSETS210 start baseline +80089088, ASSETS210 end baseline +79863808, ASSETS209 start baseline +79474688, ASSETS209 end baseline +83169280, ASSETS208 start baseline +71286784, ASSETS208 end baseline +59580416, ASSETS207 start baseline +95473664, ASSETS207 end baseline +98947072, ASSETS206 start baseline +99737600, ASSETS206 end baseline +99569664, ASSETS205 start baseline +114581504, ASSETS205 end baseline +113561600, ASSETS204 start baseline +115699712, ASSETS204 end baseline +114139136, ASSETS203 start baseline +124092416, ASSETS203 end baseline +126386176, TMPIMAGE212 probe baseline +112705536, STATUS169 start baseline +72159232, STATUS169 end baseline +71892992, STATUS168 start baseline +85409792, STATUS168 end baseline +84779008, STATUS167 start baseline +87568384, STATUS167 end baseline +87445504, STATUS166 start baseline +93483008, STATUS166 end baseline +93470720, STATUS165 start baseline +98951168, STATUS165 end baseline +98865152, STATUS164 start baseline +112259072, STATUS164 end baseline +112128000, STATUS163 start baseline +110686208, STATUS163 end baseline +110682112, TMPIMAGE217 probe baseline +87191552, TMPIMAGE218 probe baseline +80089088, TMPIMAGE219 probe baseline +74973184, ASSETS202 start baseline +131309568, ASSETS201 start baseline +138682368; this lane start +66056192; this lane end +68698112 B.

Margin values carried: 191188992, 195637248, 195538944, 186892288, 185118720, 190083072, 190697472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7507976192 -> 7510618112 2641920 B, still PASS margin +68698112 B end (still below 100MB, ~68MB — watch gate). DF volatile, re-measure live before any build.

Margin watch: margin ~66MB declining series — watch gate; margin ~68MB declining series — watch gate (end snapshot); margin ~66MB declining series — watch gate (STATUS169 start +72159232 vs this lane start); margin ~72MB declining series — watch gate (STATUS169); margin ~79MB declining series — watch gate (ASSETS210 end +79863808); margin ~80MB declining series — watch gate (ASSETS210 start); margin ~85MB declining series — watch gate (STATUS168); margin ~87MB declining series — watch gate (STATUS167); margin ~93MB declining series — watch gate (STATUS166); margin ~114MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7507976192 B start / 7510618112 B end, watch gate. Note start point 7507976192 comparisons: vs 210 start -14032896 B, vs 210 end -13807616 B, vs 209 start -13418496 B, vs 208 start -5230592 B, vs 208 end 6475776 B, vs 207 start -29417472 B, vs 206 start -33681408 B, vs 205 start -48525312 B, vs 204 start -49643520 B, vs 203 start -58036224 B, vs TMPIMAGE212 probe -46649344 B, vs STATUS169 start -6103040 B, vs STATUS168 start -19353600 B, vs STATUS167 start -21512192 B, vs STATUS166 start -27426816 B, vs STATUS165 start -32894976 B, vs STATUS164 start -46202880 B, vs STATUS163 start -44630016 B, vs TMPIMAGE217 probe -21135360 B, vs TMPIMAGE218 probe -14032896 B, vs TMPIMAGE219 probe -8916992 B, vs 202 start -65253376 B, vs 201 start -72626176 B; within-lane delta 2641920 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 210/209/208-start/207/206/205/204/203/STATUS169/STATUS168/STATUS167/STATUS166/STATUS165/STATUS164/STATUS163/TMPIMAGE217/TMPIMAGE218/TMPIMAGE219/202/201 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets211-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS210 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE220/STATUS169/ASSETS210 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets211-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS210 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS210 start 11.548/13.052/11.551 (41571.034/46986.034/41585.034s); ASSETS210 end 11.547/13.051/11.551 (41567.922/46982.922/41581.922s); STATUS169 snapshot 11.53/13.03 (41501/46916s);
at this lane start 11.508/13.013/11.512h remaining (41430.465/46845.465/41444.465s);
at this lane end 11.507/13.012/11.511h remaining (41426.896/46841.896/41440.896s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE220 sibling (this lane — `TMPIMAGE220-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE220-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS169-AUDIT.md` sibling `STATUS169-AUDIT.md` PRESENT at start+end snapshots (46556 B).
`ASSETS210-AUDIT.md` sibling `ASSETS210-AUDIT.md` PRESENT at start+end snapshots (34146 B).

`TMPIMAGE220-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE219-AUDIT.md` PRESENT at start+end snapshots (20929 B)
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
`STATUS169-AUDIT.md` PRESENT at start+end snapshots (46556 B)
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
`ASSETS211-AUDIT.md` ABSENT at start+end snapshots
`ASSETS210-AUDIT.md` PRESENT at start+end snapshots (34146 B)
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
`PUSH262-AUDIT.md` ABSENT at start+end snapshots
`PUSH261-AUDIT.md` PRESENT at start+end snapshots (4210 B)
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

- Lane-start briefed token: HEAD 0a1a50d0 per brief/ASSETS210 live (token form as found `0a1a50d0`, PUSH262 may land) — start snapshot HEAD 0a1a50d0490fe816f3232a587f84af70e4927d56 (token 0a1a50d0, short 0a1a50d, parent fc7953ca; HEAD push260 record commit at snapshots, PUSH262 may land), unchanged at end snapshot 0a1a50d0490fe816f3232a587f84af70e4927d56:
  briefed token 0a1a50d0 found as HEAD at start and end snapshots; actual HEAD 0a1a50d0490fe816f3232a587f84af70e4927d56 token 0a1a50d0 is HEAD, actual start/end HEAD 0a1a50d0490fe816f3232a587f84af70e4927d56 token 0a1a50d0, short 0a1a50d, parent fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 token fc7953ca, grandparent 45cb09838371c3630578f654411dc52fe5c5a62e token 45cb0983.
  PUSH262 audit ABSENT at start+end snapshots and HEAD is push260 record commit; PUSH261 audit PRESENT at start+end snapshots (4210 B); PUSH260 audit PRESENT at start+end snapshots (4200 B); PUSH259 audit PRESENT at start+end snapshots (4124 B); PUSH258 audit PRESENT at start+end snapshots (4169 B); PUSH257 audit PRESENT at start+end snapshots (3848 B); PUSH256 audit PRESENT at start+end snapshots (4043 B); PUSH255 audit PRESENT at start+end snapshots (4037 B); PUSH254 audit PRESENT at start+end snapshots (3678 B); PUSH253 audit PRESENT at start+end snapshots (3822 B); PUSH252 audit PRESENT at start+end snapshots (4170 B); PUSH251 audit PRESENT at start+end snapshots (4714 B); PUSH250 audit PRESENT at start+end snapshots (4415 B); PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots; PUSH262 may land (record commit may land after push262 record audit).
  `PUSH262-AUDIT.md` `PUSH262-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH261-AUDIT.md` `PUSH261-AUDIT.md` PRESENT at start+end snapshots (4210 B).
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

- Recorded start snapshot (`logs/phase-assets211-snapshot.log`): HEAD_SHORT 0a1a50d, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, HEAD_FULL `0a1a50d0490fe816f3232a587f84af70e4927d56`, parent `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token fc7953ca, short fc7953c), grandparent `45cb09838371c3630578f654411dc52fe5c5a62e` (token 45cb0983, short 45cb098), subject `work: push260 record, status167, release161, health187, assets174, tmpimage162`.

- Recorded end snapshot (`logs/phase-assets211-snapshot-end.log`): HEAD_SHORT 0a1a50d, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, HEAD_FULL `0a1a50d0490fe816f3232a587f84af70e4927d56`, parent `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token fc7953ca), grandparent `45cb09838371c3630578f654411dc52fe5c5a62e` (token 45cb0983), subject `work: push260 record, status167, release161, health187, assets174, tmpimage162`. HEAD UNCHANGED between formal start and end snapshots (0a1a50d0 at start and end; PUSH262 may land):

ANC0 0a1a50d0490fe816f3232a587f84af70e4927d56 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 work: push260 record, status167, release161, health187, assets174, tmpimage162
ANC1 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 45cb09838371c3630578f654411dc52fe5c5a62e work: push259 record, status166, release160, health186, assets173, tmpimage161
ANC2 45cb09838371c3630578f654411dc52fe5c5a62e 15b63f7062dd51c688103bc94a31935d64574298 work: push258 record, status165, release159, health185, assets172, tmpimage160
ANC3 15b63f7062dd51c688103bc94a31935d64574298 284f6d29fdc953532a21600ef5806147f109bac4 work: push257 record, status164, release158, health184, assets171, tmpimage159
ANC4 284f6d29fdc953532a21600ef5806147f109bac4 602e99cc7348bc19f929ecffda51e51e50c3ee0b work: push256 record, status163, release157, health183, assets170, tmpimage158
ANC5 602e99cc7348bc19f929ecffda51e51e50c3ee0b 627871049c702d252f444767e810e6df7c1eb1ca work: push255 record, status162, release156, health182, assets169, tmpimage157
ANC6 627871049c702d252f444767e810e6df7c1eb1ca f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 work: push254 record, status161, release155, health181, assets168, tmpimage156
ANC7 f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 work: push253 record, status160, release154, health180, assets167, tmpimage155
ANC8 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e work: push252 record, status159, release153, health179, assets166, tmpimage154
ANC9 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e 21bbaf8a2caf9f324c745787262741a194301691 work: push251 record, status158, release152, health178, assets165, tmpimage153
ANC10 21bbaf8a2caf9f324c745787262741a194301691 9e44f179874847c369589714d11e4745a37d5726 work: push250 record, status157, release151, health177, assets164, tmpimage152
ANC11 9e44f179874847c369589714d11e4745a37d5726 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b work: push249 record, status156, release150, health176, assets163, tmpimage151

- HEAD actual: 0a1a50d0 at start snapshot and 0a1a50d0 at end snapshot — start full 0a1a50d0490fe816f3232a587f84af70e4927d56 verified above; end full 0a1a50d0490fe816f3232a587f84af70e4927d56 verified above; tokens 0a1a50d0490fe816f3232a587f84af70e4927d56, 0a1a50d0, 0a1a50d, fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466, fc7953ca, fc7953c, 45cb09838371c3630578f654411dc52fe5c5a62e, 45cb0983, 45cb098, 15b63f7062dd51c688103bc94a31935d64574298, 15b63f70, 15b63f7, 284f6d29fdc953532a21600ef5806147f109bac4, 284f6d29, 284f6d2, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 602e99cc, 602e99c, 627871049c702d252f444767e810e6df7c1eb1ca, 62787104, 6278710, f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2, f5e76ef2, f5e76ef, 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4, 8c4651fc, 8c4651f, 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e, 8cedc7c2, 8cedc7c, 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8, 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 922e45fc carried; briefed token 0a1a50d0490fe816f3232a587f84af70e4927d56 found as HEAD at start+end snapshots (HEAD itself push260 record 0a1a50d0490fe816f3232a587f84af70e4927d56).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH262 record bundle lands after end snapshot it will show there.

PUSH262 may land note: `PUSH262-AUDIT.md` ABSENT at start+end snapshots, and HEAD is push260 record commit; `PUSH261-AUDIT.md` PRESENT at start+end snapshots (4210 B); `PUSH260-AUDIT.md` PRESENT at start+end snapshots (4200 B); `PUSH259-AUDIT.md` PRESENT at start+end snapshots (4124 B); `PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B); `PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B); `PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B); `PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B); `PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B); `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B); `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B); `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B); `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B); `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); PUSH262 record commit not yet HEAD at end snapshot (HEAD now 0a1a50d0490fe816f3232a587f84af70e4927d56 full as found, briefed 0a1a50d0490fe816f3232a587f84af70e4927d56 token form as found 0a1a50d0 is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (0a1a50d0 token form as found briefed, 0a1a50d0 actual HEAD start/end, parent and ancestor chain + full forms).

PUSH262 may land note carried for continuity.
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

`scripts/test-assets211.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7507976192`, gate 7441920000 + margin 66056192 + arithmetic 7507976192-7441920000=66056192 + PASS + FLAG, end DF 7510618112 delta 2641920 + arithmetic 7510618112-7507976192=2641920 + end margin 68698112, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 0a1a50d0490fe816f3232a587f84af70e4927d56 actual HEAD token + 0a1a50d0 token + 0a1a50d token + fc7953ca token + fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 parent token + fc7953c token + 45cb0983 token + 45cb098 token + 15b63f70 token + 15b63f7 token + 284f6d29 token + 284f6d2 token + 602e99cc token + 602e99c token + 62787104 token + 6278710 token + f5e76ef2 token + f5e76ef token + 8c4651fc token + 8c4651f token + ancestor tokens, PUSH262 may land + PUSH261 may land + PUSH260 may land + PUSH259 may land + PUSH258 may land + PUSH257 may land + PUSH256 may land + PUSH255 may land + PUSH254 may land + PUSH253 may land + PUSH252 may land + PUSH251 may land + PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets211-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets211/seed-audit.md`, df token flipped DF_FREE 7507976192 to DF_FREE 7507976193, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets211-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets211-harness-postclean.log`), seed FAIL (`logs/phase-assets211-seed-postclean.log`), scratch absent verified (`logs/phase-assets211-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets211-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets211.py`, `logs/phase-assets211-*.log`.
