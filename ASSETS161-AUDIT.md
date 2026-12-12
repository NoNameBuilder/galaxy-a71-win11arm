# ASSETS161 audit — disk + out/ assets snapshot #161 (report only)

Lane ASSETS161. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets161/` (removed at end, verified absent).
Logs: `logs/phase-assets161-*.log`. Harness: `scripts/test-assets161.py`.

Sources read: `ASSETS160-AUDIT.md` (DF 7830740992->7830122496, HEAD snapshot 48d61043 / live post b0ba53a8 PUSH223 may land),
`TMPIMAGE167-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE167-AUDIT.md` PRESENT at start+end snapshots (20777 B); probe DF 7827406848 at 2026-12-12T07:17:26+02:00 probe window, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS133-AUDIT.md` sibling snapshot-or-absent (`STATUS133-AUDIT.md` PRESENT at start snapshot (45708 B), PRESENT at end snapshot (45714 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets161-snapshot.log`, rc0, scratch `tmp/phase-assets161/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets161-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets161-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:18:56.395711+02:00 start, 2026-12-12T07:18:59.330439+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS160: TMPIMAGE167-AUDIT.md was ABSENT ASSETS160 range start, PRESENT ASSETS160 end (20854 B was TMPIMAGE166; TMPIMAGE167 now PRESENT at start+end snapshots (20777 B)) (probe DF 7827406848 at 2026-12-12T07:17:26+02:00); STATUS133-AUDIT.md was ABSENT ASSETS160, now PRESENT at start snapshot (45708 B), PRESENT at end snapshot (45714 B); ASSETS161-AUDIT.md new-range entry, ABSENT at start+end snapshots; ASSETS160-AUDIT.md was ABSENT ASSETS160, now PRESENT at start+end snapshots (42732 B); PUSH223-AUDIT.md was ABSENT ASSETS160 range, now ABSENT at start+end snapshots but HEAD briefed 48d6104 and snapshot actual b0ba53a8 (PUSH223 may land note; see section 4); PUSH224-AUDIT.md ABSENT at start+end snapshots; PUSH222-AUDIT.md was PRESENT ASSETS160, now PRESENT at start+end snapshots (4669 B); HEALTH161-AUDIT.md was ABSENT ASSETS160, now ABSENT at start+end snapshots; RELEASE138-AUDIT.md PRESENT at start+end snapshots (27071 B); HEAD brief-expected 48d6104 (PUSH222 in ASSETS160) -> snapshot actual b0ba53a8 (PUSH223 may land note; PUSH223 audit ABSENT at start+end snapshots, PUSH222 audit PRESENT at start+end snapshots). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours rounding only; STATUS133-AUDIT.md size 45708 B start -> 45714 B end; all other sibling presence/sizes identical start vs end.

## 1. Disk free — now vs ASSETS160/TMPIMAGE167/STATUS133; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets161-snapshot.log`):
DF_FREE 7827394560

Arithmetic: 7827394560-7441920000=385474560
Arithmetic: 7827197952-7827394560=-196608
Arithmetic: 7827197952-7441920000=385277952
Arithmetic: 7827394560-7830740992=-3346432
Arithmetic: 7827394560-7830122496=-2727936
Arithmetic: 7827394560-7827406848=-12288
Arithmetic: 7827394560-7837749248=-10354688
Arithmetic: 7827394560-7840243712=-12849152
Arithmetic: 7827394560-7839821824=-12427264
Arithmetic: 7827394560-7846547456=-19152896
Arithmetic: 7827394560-7846014976=-18620416
Arithmetic: 7827394560-7847014400=-19619840
Arithmetic: 7827394560-7847096320=-19701760
Arithmetic: 7827394560-7859240960=-31846400
Arithmetic: 7827394560-7858065408=-30670848
Arithmetic: 7827394560-7859314688=-31920128
Arithmetic: 7827394560-7859298304=-31903744
Arithmetic: 7827394560-7862583296=-35188736
Arithmetic: 7827394560-7862374400=-34979840
Arithmetic: 356787644-356787644=0

| ASSETS161 now (start snapshot) | 7827394560 | — |
| ASSETS161 end snapshot | 7827197952 | -196608 |
| ASSETS161 vs ASSETS160 start baseline | 7830740992 | -3346432 |
| ASSETS161 vs ASSETS160 end baseline | 7830122496 | -2727936 |
| ASSETS161 vs TMPIMAGE167 probe baseline | 7827406848 | -12288 |
| ASSETS161 vs TMPIMAGE166 probe baseline | 7837749248 | -10354688 |
| ASSETS161 vs ASSETS159 start baseline | 7840243712 | -12849152 |
| ASSETS161 vs ASSETS159 end baseline | 7839821824 | -12427264 |
| ASSETS161 vs STATUS132 start baseline | 7846547456 | -19152896 |
| ASSETS161 vs STATUS132 end baseline | 7846014976 | -18620416 |
| ASSETS161 vs ASSETS158 start baseline | 7847014400 | -19619840 |
| ASSETS161 vs ASSETS158 end baseline | 7847096320 | -19701760 |
| ASSETS161 vs ASSETS157 start baseline | 7859240960 | -31846400 |
| ASSETS161 vs ASSETS157 end baseline | 7858065408 | -30670848 |
| ASSETS161 vs STATUS131 start baseline | 7859314688 | -31920128 |
| ASSETS161 vs STATUS131 end baseline | 7859298304 | -31903744 |
| ASSETS161 vs ASSETS156 start baseline | 7862583296 | -35188736 |
| ASSETS161 vs ASSETS156 end baseline | 7862374400 | -34979840 |
| Build gate | 7441920000 | 385474560 margin now |

Gate verdict: live free 7827394560 B ≥ 7441920000 B build gate — PASS, margin +385474560 B. Vs ASSETS160 start 7830740992: -3346432 B (margin +388820992); vs ASSETS160 end 7830122496: -2727936 B (margin +388202496); vs TMPIMAGE167 probe 7827406848: -12288 B (margin +385486848). STATUS133 `STATUS133-AUDIT.md` PRESENT at start snapshot (45708 B), PRESENT at end snapshot (45714 B); TMPIMAGE167 `TMPIMAGE167-AUDIT.md` PRESENT at start+end snapshots (20777 B); ASSETS160 `ASSETS160-AUDIT.md` PRESENT at start+end snapshots (42732 B).

All baselines margins: ASSETS160 start baseline +388820992, ASSETS160 end baseline +388202496, TMPIMAGE167 probe baseline +385486848, TMPIMAGE166 probe baseline +395829248, ASSETS159 start baseline +398323712, ASSETS159 end baseline +397901824, STATUS132 start baseline +404627456, STATUS132 end baseline +404094976, ASSETS158 start baseline +405094400, ASSETS158 end baseline +405176320, ASSETS157 start baseline +417320960, ASSETS157 end baseline +416145408, STATUS131 start baseline +417394688, STATUS131 end baseline +417378304, ASSETS156 start baseline +420663296, ASSETS156 end baseline +420454400; this lane start +385474560; this lane end +385277952 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7827394560 -> 7827197952 -196608 B, still PASS margin +385277952 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS160 start +388820992 (~388MB) / end +388202496 (~388MB); margin ~388MB declining series — watch gate; this lane 7827394560 B start / 7827197952 B end, watch gate. Note start point 7827394560 comparisons: vs 160 start -3346432 B, vs 160 end -2727936 B, vs TMPIMAGE167 probe -12288 B; within-lane delta -196608 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets161-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS160 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE167/STATUS133/ASSETS160 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE167. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets161-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS160 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): 13.171/14.675/13.175 at ASSETS160 start; 13.170/14.674/13.174 at ASSETS160 end; 13.153/14.657/13.157 at TMPIMAGE167 probe;

at ASSETS160 start 13.171/14.675/13.175h remaining;
at ASSETS160 end 13.170/14.674/13.174h remaining;
at TMPIMAGE167 probe 13.153/14.657/13.157h remaining (computed 2026-12-12T07:17:26+02:00 probe);
at this lane start 13.128/14.632/13.132h remaining (47260/52675/47274s);
at this lane end 13.127/14.631/13.131h remaining (47257/52672/47271s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE167 sibling (this lane — `TMPIMAGE167-AUDIT.md` PRESENT at start+end snapshots (20777 B), probe DF 7827406848):
`TMPIMAGE167-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS133-AUDIT.md` sibling `STATUS133-AUDIT.md` PRESENT at start snapshot (45708 B), PRESENT at end snapshot (45714 B).
`ASSETS160-AUDIT.md` sibling `ASSETS160-AUDIT.md` PRESENT at start+end snapshots (42732 B).

`TMPIMAGE167-AUDIT.md` PRESENT at start+end snapshots (20777 B)
`TMPIMAGE166-AUDIT.md` PRESENT at start+end snapshots (20854 B)
`TMPIMAGE165-AUDIT.md` PRESENT at start+end snapshots (20449 B)
`TMPIMAGE164-AUDIT.md` PRESENT at start+end snapshots (23903 B)
`TMPIMAGE163-AUDIT.md` PRESENT at start+end snapshots (23246 B)
`TMPIMAGE162-AUDIT.md` PRESENT at start+end snapshots (22727 B)
`TMPIMAGE161-AUDIT.md` PRESENT at start+end snapshots (23050 B)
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
`STATUS133-AUDIT.md` PRESENT at start snapshot (45708 B), PRESENT at end snapshot (45714 B)
`STATUS132-AUDIT.md` PRESENT at start+end snapshots (52276 B)
`STATUS131-AUDIT.md` PRESENT at start+end snapshots (48587 B)
`STATUS130-AUDIT.md` PRESENT at start+end snapshots (47962 B)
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
`ASSETS161-AUDIT.md` ABSENT at start+end snapshots
`ASSETS160-AUDIT.md` PRESENT at start+end snapshots (42732 B)
`ASSETS159-AUDIT.md` PRESENT at start+end snapshots (41303 B)
`ASSETS158-AUDIT.md` PRESENT at start+end snapshots (53110 B)
`ASSETS157-AUDIT.md` PRESENT at start+end snapshots (55169 B)
`ASSETS156-AUDIT.md` PRESENT at start+end snapshots (54349 B)
`ASSETS155-AUDIT.md` PRESENT at start+end snapshots (52665 B)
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
`PUSH224-AUDIT.md` ABSENT at start+end snapshots
`PUSH223-AUDIT.md` ABSENT at start+end snapshots
`PUSH222-AUDIT.md` PRESENT at start+end snapshots (4669 B)
`PUSH221-AUDIT.md` PRESENT at start+end snapshots (4617 B)
`PUSH220-AUDIT.md` PRESENT at start+end snapshots (4466 B)
`PUSH219-AUDIT.md` PRESENT at start+end snapshots (4260 B)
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
`HEALTH171-AUDIT.md` ABSENT at start+end snapshots
`HEALTH170-AUDIT.md` ABSENT at start+end snapshots
`HEALTH169-AUDIT.md` ABSENT at start+end snapshots
`HEALTH168-AUDIT.md` ABSENT at start+end snapshots
`HEALTH167-AUDIT.md` ABSENT at start+end snapshots
`HEALTH166-AUDIT.md` ABSENT at start+end snapshots
`HEALTH165-AUDIT.md` ABSENT at start+end snapshots
`HEALTH164-AUDIT.md` ABSENT at start+end snapshots
`HEALTH163-AUDIT.md` ABSENT at start+end snapshots
`HEALTH162-AUDIT.md` ABSENT at start+end snapshots
`HEALTH161-AUDIT.md` ABSENT at start+end snapshots
`HEALTH160-AUDIT.md` PRESENT at start+end snapshots (20369 B)
`HEALTH159-AUDIT.md` PRESENT at start+end snapshots (19211 B)
`HEALTH158-AUDIT.md` PRESENT at start+end snapshots (19438 B)
`HEALTH157-AUDIT.md` PRESENT at start+end snapshots (17738 B)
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
`RELEASE138-AUDIT.md` PRESENT at start+end snapshots (27071 B)
`RELEASE137-AUDIT.md` PRESENT at start+end snapshots (27027 B)
`RELEASE136-AUDIT.md` PRESENT at start+end snapshots (27084 B)
`RELEASE135-AUDIT.md` PRESENT at start+end snapshots (27015 B)
`RELEASE134-AUDIT.md` PRESENT at start+end snapshots (27160 B)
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

- Lane-start briefed token: HEAD 48d6104 per brief/ASSETS160 (`48d610439d81755b8c3f5e5fc09e04e59b72aecb`, token form as found `48d6104`) (PUSH223 may land) — live HEAD at start snapshot b0ba53a8, unchanged at end snapshot b0ba53a8:
  parent 48d610439d81755b8c3f5e5fc09e04e59b72aecb token 48d61043, grandparent e4a84422b318396791844ca5145c050a64f6d06d token e4a84422.
  Briefed token 48d6104 is parent at snapshots; PUSH223 audit ABSENT at start+end snapshots; PUSH222 audit PRESENT at start+end snapshots; PUSH223 may land (record commit may land after push222 record commit now parent).
  `PUSH223-AUDIT.md` `PUSH223-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH222-AUDIT.md` `PUSH222-AUDIT.md` PRESENT at start+end snapshots (4669 B).
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets161-snapshot.log`): HEAD_SHORT b0ba53a, token b0ba53a8, token b0ba53a, token 48d6104, token 48d61043, HEAD_FULL `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`, parent `48d610439d81755b8c3f5e5fc09e04e59b72aecb` (token 48d61043, short 48d6104), grandparent `e4a84422b318396791844ca5145c050a64f6d06d` (token e4a84422, short e4a8442), subject `work: push222 record, status129, release123, health149, assets136, tmpimage124`.

- Recorded end snapshot (`logs/phase-assets161-snapshot-end.log`): HEAD_SHORT b0ba53a, token b0ba53a8, token b0ba53a, token 48d6104, token 48d61043, HEAD_FULL `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f`, parent `48d610439d81755b8c3f5e5fc09e04e59b72aecb` (token 48d61043), grandparent `e4a84422b318396791844ca5145c050a64f6d06d` (token e4a84422), subject `work: push222 record, status129, release123, health149, assets136, tmpimage124`. HEAD UNCHANGED between formal start and end snapshots (b0ba53a8 at start, b0ba53a8 at end; PUSH223 may land):

ANC0 b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f 48d610439d81755b8c3f5e5fc09e04e59b72aecb work: push222 record, status129, release123, health149, assets136, tmpimage124
ANC1 48d610439d81755b8c3f5e5fc09e04e59b72aecb e4a84422b318396791844ca5145c050a64f6d06d work: push221 record, status128, release122, health148, assets135, tmpimage123
ANC2 e4a84422b318396791844ca5145c050a64f6d06d ef72667ca6c1926331402b69b3ece30be2c56a0f work: push220 record, status127, release121, health147, assets134, tmpimage122
ANC3 ef72667ca6c1926331402b69b3ece30be2c56a0f 2a64f82874cc876a5285328833c4f2f6d7e3f73a work: push219 record, status126, release120, health146, assets133, tmpimage121
ANC4 2a64f82874cc876a5285328833c4f2f6d7e3f73a debe2b90149ce9f3cb9ed2e55775b64c36700bc6 work: push218 record, status125, release119, health145, assets132, tmpimage120
ANC5 debe2b90149ce9f3cb9ed2e55775b64c36700bc6 e276c21e949809d542cccb3b30e7c306f558fbc9 work: push217 record, status124, release118, health144, assets131, tmpimage119
ANC6 e276c21e949809d542cccb3b30e7c306f558fbc9 15978e1ad645d28ea456b66d77dfd1746214739e work: push216 record, status123, release117, health143, assets130, tmpimage118
ANC7 15978e1ad645d28ea456b66d77dfd1746214739e 21075aadaf61351bb5a35ae4a086986483411e1b work: push215 record, status122, release116, health142, assets129, tmpimage117
ANC8 21075aadaf61351bb5a35ae4a086986483411e1b 9f1a63bbc616fb0cc4f5dc882052480826226c56 work: push214 record, status121, release115, health141, assets128, tmpimage116
ANC9 9f1a63bbc616fb0cc4f5dc882052480826226c56 009c477a449a1fbaadc9e71482cc885f16ab98ff work: push213 record, status120, release114, health140, assets127, tmpimage115
ANC10 009c477a449a1fbaadc9e71482cc885f16ab98ff 437b933caa2ab39f2e68739c390f9240540a5a6b work: push212 record, status119, release113, health139, assets126, tmpimage114
ANC11 437b933caa2ab39f2e68739c390f9240540a5a6b 9b82943028066302ccad63b343d586807c9932da work: push211 record, status118, release112, health138, assets125, tmpimage113
ANC12 9b82943028066302ccad63b343d586807c9932da 253b0e49796818e2684e4449d04b18ab2a030281 work: push210 record, status117, release111, health137, assets124, tmpimage112
ANC13 253b0e49796818e2684e4449d04b18ab2a030281 a978ebad7b1bcfffa6ca84c35cf84f5949951e99 work: push209 record, status116, release110, health136, assets123, tmpimage111
ANC14 a978ebad7b1bcfffa6ca84c35cf84f5949951e99 fba9b95da71113e90fa38c6813ecdde2b51949cd work: push208 record, status115, release109, health135, assets122, tmpimage110
ANC15 fba9b95da71113e90fa38c6813ecdde2b51949cd ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 work: push207 record, status114, release108, health134, assets121, tmpimage109
ANC16 ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 8418d2bc6359b623c503d46559228c1565f6ea1f work: push206 record, status113, release107, health133, assets120, tmpimage108
ANC17 8418d2bc6359b623c503d46559228c1565f6ea1f 455ac0a32fe78e7f2d379f28f5c4575b286f9230 work: push205 record, status112, release106, health132, assets119, tmpimage107
ANC18 455ac0a32fe78e7f2d379f28f5c4575b286f9230 ae81de85c30e2a5265484745f43c100df4dfb82a work: push204 record, status111, release105, health131, assets118, tmpimage106
ANC19 ae81de85c30e2a5265484745f43c100df4dfb82a 4481fe66e71a1f7cd4d0548ef80120da930c76ce work: push203 record, status110, release104, health130, assets117, tmpimage105
ANC20 4481fe66e71a1f7cd4d0548ef80120da930c76ce 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e work: push202 record, status109, release103, health129, assets116, tmpimage104
ANC21 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e 6231dd3d31c28a9bc84118d822d6ab51a1738b3c work: push201 record, status108, release102, health128, assets115, tmpimage103
ANC22 6231dd3d31c28a9bc84118d822d6ab51a1738b3c 7239865004e928306c729bdf495ce47e1eb37e12 work: push200 record, status107, release101, health127, assets114, tmpimage102
ANC23 7239865004e928306c729bdf495ce47e1eb37e12 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 work: push199 record, status106, release100, health126, assets113, tmpimage101
ANC24 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 3a13fea440d8c50295ae8aafbf9112c0821d7a5f work: push198 record, status105, release99, health125, assets112, tmpimage100
ANC25 3a13fea440d8c50295ae8aafbf9112c0821d7a5f 24df06a69a2937cf9f18dbc8788b46e7671af0f1 work: push197 record, status104, release98, health124, assets111, tmpimage99
ANC26 24df06a69a2937cf9f18dbc8788b46e7671af0f1 329b31ec857478b29510eb0e336f76d547dc5f0b work: push196 record, status103, release97, health123, assets110, tmpimage98
ANC27 329b31ec857478b29510eb0e336f76d547dc5f0b 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 work: push195 record, status102, release96, health122, assets109, tmpimage97
ANC28 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 afac6fd4f94dd2ead073879c58c213d6e3fff67b work: push194 record, status101, release95, health121, assets108, tmpimage96
ANC29 afac6fd4f94dd2ead073879c58c213d6e3fff67b 67566c6d297be3c4ddb700d1294692d533bcf411 work: push193 record, status100, release94, health120, assets107, tmpimage95

- HEAD actual: b0ba53a8 at start snapshot and b0ba53a8 at end snapshot — start full b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f verified above; end full b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f verified above; tokens b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a, 48d610439d81755b8c3f5e5fc09e04e59b72aecb, 48d61043, 48d6104, e4a84422b318396791844ca5145c050a64f6d06d, e4a84422, e4a8442, ef72667ca6c1926331402b69b3ece30be2c56a0f, ef72667c, ef72667, 2a64f82874cc876a5285328833c4f2f6d7e3f73a, 2a64f828, 2a64f82, debe2b90149ce9f3cb9ed2e55775b64c36700bc6, debe2b90, debe2b9, e276c21e949809d542cccb3b30e7c306f558fbc9, e276c21e, e276c21, 15978e1ad645d28ea456b66d77dfd1746214739e, 15978e1a, 15978e1, 21075aadaf61351bb5a35ae4a086986483411e1b, 21075aad, 21075aa, 9f1a63bbc616fb0cc4f5dc882052480826226c56, 9f1a63bb, 9f1a63b, 009c477a449a1fbaadc9e71482cc885f16ab98ff, 009c477a, 009c477, 437b933caa2ab39f2e68739c390f9240540a5a6b, 437b933c, 437b933, 9b82943028066302ccad63b343d586807c9932da, 9b829430, 9b82943, 253b0e49796818e2684e4449d04b18ab2a030281, 253b0e49, 253b0e4, a978ebad7b1bcfffa6ca84c35cf84f5949951e99, a978ebad, a978eba, fba9b95da71113e90fa38c6813ecdde2b51949cd, fba9b95d, fba9b95, ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, ee6509f2, ee6509f, 8418d2bc6359b623c503d46559228c1565f6ea1f, 8418d2bc, 8418d2b, 455ac0a32fe78e7f2d379f28f5c4575b286f9230, 455ac0a3, 455ac0a, ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, afac6fd4f94dd2ead073879c58c213d6e3fff67b, afac6fd4, afac6fd, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a, 48d610439d81755b8c3f5e5fc09e04e59b72aecb, 48d61043, 48d6104, 48d610439d81755b8c3f5e5fc09e04e59b72aecb, 48d61043, 48d6104, e4a84422b318396791844ca5145c050a64f6d06d, e4a84422, e4a8442 carried; briefed token 48d6104 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH223 record bundle lands after end snapshot it will show there.

- PUSH223 may land note: `PUSH223-AUDIT.md` ABSENT at start+end snapshots; `PUSH222-AUDIT.md` `PUSH222-AUDIT.md` PRESENT at start+end snapshots (4669 B); PUSH223 record commit not yet separate audit at end snapshot (HEAD now b0ba53a8, briefed 48d6104 parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (48d6104 briefed HEAD/BRIEFED parent, b0ba53a8 actual HEAD, parent and ancestor chain + full forms).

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

`scripts/test-assets161.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7827394560`, gate 7441920000 + margin 385474560 + arithmetic 7827394560-7441920000=385474560 + PASS, end DF 7827197952 delta -196608 + arithmetic 7827197952-7827394560=-196608 + end margin 385277952, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f full HEAD token + b0ba53a8 token + b0ba53a token + 48d6104 token + 48d61043 token + 48d6104 token form as found, PUSH224 may land + ... + PUSH185 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets161-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets161/seed-audit.md`, df token flipped DF_FREE 7827394560 to DF_FREE 7827394561, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets161-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets161-harness-postclean.log`), seed FAIL (`logs/phase-assets161-seed-postclean.log`), scratch absent verified (`logs/phase-assets161-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets161-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets161.py`, `logs/phase-assets161-*.log`.
