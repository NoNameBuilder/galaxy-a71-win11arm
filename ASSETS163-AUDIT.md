# ASSETS163 audit — disk + out/ assets snapshot #163 (report only)

Lane ASSETS163. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets163/` (removed at end, verified absent).
Logs: `logs/phase-assets163-*.log`. Harness: `scripts/test-assets163.py`.

Sources read: `ASSETS162-AUDIT.md` (DF 7816433664->7822098432, HEAD ec580bf3 PUSH224 may land),
`TMPIMAGE170-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE170-AUDIT.md` PRESENT at start+end snapshots (20721 B); probe DF 7810498560 at 2026-12-12T07:22:18+02:00 probe window, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS134-AUDIT.md` sibling snapshot-or-absent (`STATUS134-AUDIT.md` PRESENT at start+end snapshots (47933 B); STATUS134 disk start 7822286848 end 7822221312 there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets163-snapshot.log`, rc0, scratch `tmp/phase-assets163/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets163-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets163-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:22:47.368525+02:00 start, 2026-12-12T07:22:55.464170+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS162: TMPIMAGE170-AUDIT.md was NOT-IN-162-RANGE ASSETS162, now PRESENT at start+end snapshots (20721 B); TMPIMAGE169-AUDIT.md was NOT-IN-162-RANGE ASSETS162, now PRESENT at start+end snapshots (21408 B); STATUS134-AUDIT.md was ABSENT ASSETS162, now PRESENT at start+end snapshots (47933 B); ASSETS162-AUDIT.md was ABSENT ASSETS162, now PRESENT at start+end snapshots (44835 B); PUSH224-AUDIT.md was ABSENT ASSETS162, now PRESENT at start+end snapshots (4574 B); PUSH225-AUDIT.md was ABSENT ASSETS162, now ABSENT at start+end snapshots; HEALTH162-AUDIT.md was ABSENT ASSETS162, now PRESENT at start+end snapshots (21583 B); RELEASE141-AUDIT.md was ABSENT ASSETS162, now PRESENT at start+end snapshots (27254 B); RELEASE142-AUDIT.md was NOT-IN-162-RANGE ASSETS162, now PRESENT at start+end snapshots (27078 B); PUSH223-AUDIT.md was 4713 ASSETS162, now PRESENT at start+end snapshots (4713 B); HEALTH161-AUDIT.md was 21778 ASSETS162, now PRESENT at start+end snapshots (21778 B); RELEASE140-AUDIT.md was 27139 ASSETS162, now PRESENT at start+end snapshots (27139 B); HEAD brief-expected ec580bf3 (PUSH224 in ASSETS162) -> snapshot actual 74dc6b17 (PUSH225 may land note; PUSH225 audit ABSENT at start+end snapshots, PUSH224 audit PRESENT at start+end snapshots). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all other sibling presence/sizes identical start vs end.

## 1. Disk free — now vs ASSETS162/TMPIMAGE170/STATUS134; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets163-snapshot.log`):
DF_FREE 7810478080

Arithmetic: 7810478080-7441920000=368558080
Arithmetic: 7809806336-7810478080=-671744
Arithmetic: 7809806336-7441920000=367886336
Arithmetic: 7810478080-7816433664=-5955584
Arithmetic: 7810478080-7822098432=-11620352
Arithmetic: 7810478080-7810498560=-20480
Arithmetic: 7810478080-7817240576=-6762496
Arithmetic: 7810478080-7822286848=-11808768
Arithmetic: 7810478080-7822221312=-11743232
Arithmetic: 7810478080-7827394560=-16916480
Arithmetic: 7810478080-7827197952=-16719872
Arithmetic: 7810478080-7826722816=-16244736
Arithmetic: 7810478080-7830462464=-19984384
Arithmetic: 7810478080-7830523904=-20045824
Arithmetic: 7810478080-7830740992=-20262912
Arithmetic: 7810478080-7830122496=-19644416
Arithmetic: 7810478080-7827406848=-16928768
Arithmetic: 7810478080-7837749248=-27271168
Arithmetic: 7810478080-7840243712=-29765632
Arithmetic: 7810478080-7839821824=-29343744
Arithmetic: 7810478080-7846547456=-36069376
Arithmetic: 7810478080-7846014976=-35536896
Arithmetic: 7810478080-7847014400=-36536320
Arithmetic: 7810478080-7847096320=-36618240
Arithmetic: 7810478080-7859240960=-48762880
Arithmetic: 7810478080-7858065408=-47587328
Arithmetic: 7810478080-7859314688=-48836608
Arithmetic: 7810478080-7859298304=-48820224
Arithmetic: 7810478080-7862583296=-52105216
Arithmetic: 7810478080-7862374400=-51896320
Arithmetic: 356787644-356787644=0

| ASSETS163 now (start snapshot) | 7810478080 | — |
| ASSETS163 end snapshot | 7809806336 | -671744 |
| ASSETS163 vs ASSETS162 start baseline | 7816433664 | -5955584 |
| ASSETS163 vs ASSETS162 end baseline | 7822098432 | -11620352 |
| ASSETS163 vs TMPIMAGE170 probe baseline | 7810498560 | -20480 |
| ASSETS163 vs TMPIMAGE169 probe baseline | 7817240576 | -6762496 |
| ASSETS163 vs STATUS134 start baseline | 7822286848 | -11808768 |
| ASSETS163 vs STATUS134 end baseline | 7822221312 | -11743232 |
| ASSETS163 vs ASSETS161 start baseline | 7827394560 | -16916480 |
| ASSETS163 vs ASSETS161 end baseline | 7827197952 | -16719872 |
| ASSETS163 vs TMPIMAGE168 probe baseline | 7826722816 | -16244736 |
| ASSETS163 vs STATUS133 start baseline | 7830462464 | -19984384 |
| ASSETS163 vs STATUS133 end baseline | 7830523904 | -20045824 |
| ASSETS163 vs ASSETS160 start baseline | 7830740992 | -20262912 |
| ASSETS163 vs ASSETS160 end baseline | 7830122496 | -19644416 |
| ASSETS163 vs TMPIMAGE167 probe baseline | 7827406848 | -16928768 |
| ASSETS163 vs TMPIMAGE166 probe baseline | 7837749248 | -27271168 |
| ASSETS163 vs ASSETS159 start baseline | 7840243712 | -29765632 |
| ASSETS163 vs ASSETS159 end baseline | 7839821824 | -29343744 |
| ASSETS163 vs STATUS132 start baseline | 7846547456 | -36069376 |
| ASSETS163 vs STATUS132 end baseline | 7846014976 | -35536896 |
| ASSETS163 vs ASSETS158 start baseline | 7847014400 | -36536320 |
| ASSETS163 vs ASSETS158 end baseline | 7847096320 | -36618240 |
| ASSETS163 vs ASSETS157 start baseline | 7859240960 | -48762880 |
| ASSETS163 vs ASSETS157 end baseline | 7858065408 | -47587328 |
| ASSETS163 vs STATUS131 start baseline | 7859314688 | -48836608 |
| ASSETS163 vs STATUS131 end baseline | 7859298304 | -48820224 |
| ASSETS163 vs ASSETS156 start baseline | 7862583296 | -52105216 |
| ASSETS163 vs ASSETS156 end baseline | 7862374400 | -51896320 |
| Build gate | 7441920000 | 368558080 margin now |

Gate verdict: live free 7810478080 B ≥ 7441920000 B build gate — PASS, margin +368558080 B. Vs ASSETS162 start 7816433664: -5955584 B (margin +374513664); vs ASSETS162 end 7822098432: -11620352 B (margin +380178432); vs TMPIMAGE170 probe 7810498560: -20480 B (margin +368578560); vs TMPIMAGE169 probe 7817240576: -6762496 B (margin +375320576); vs STATUS134 start 7822286848: -11808768 B (margin +380366848). STATUS134 `STATUS134-AUDIT.md` PRESENT at start+end snapshots (47933 B); TMPIMAGE170 `TMPIMAGE170-AUDIT.md` PRESENT at start+end snapshots (20721 B); ASSETS162 `ASSETS162-AUDIT.md` PRESENT at start+end snapshots (44835 B).

All baselines margins: ASSETS162 start baseline baseline +374513664, ASSETS162 end baseline baseline +380178432, TMPIMAGE170 probe baseline baseline +368578560, TMPIMAGE169 probe baseline baseline +375320576, STATUS134 start baseline baseline +380366848, STATUS134 end baseline baseline +380301312, ASSETS161 start baseline baseline +385474560, ASSETS161 end baseline baseline +385277952, TMPIMAGE168 probe baseline baseline +384802816, STATUS133 start baseline baseline +388542464, STATUS133 end baseline baseline +388603904, ASSETS160 start baseline baseline +388820992, ASSETS160 end baseline baseline +388202496, TMPIMAGE167 probe baseline baseline +385486848, TMPIMAGE166 probe baseline baseline +395829248, ASSETS159 start baseline baseline +398323712, ASSETS159 end baseline baseline +397901824, STATUS132 start baseline baseline +404627456, STATUS132 end baseline baseline +404094976, ASSETS158 start baseline baseline +405094400, ASSETS158 end baseline baseline +405176320, ASSETS157 start baseline baseline +417320960, ASSETS157 end baseline baseline +416145408, STATUS131 start baseline baseline +417394688, STATUS131 end baseline baseline +417378304, ASSETS156 start baseline baseline +420663296, ASSETS156 end baseline baseline +420454400; this lane start +368558080; this lane end +367886336 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7810478080 -> 7809806336 -671744 B, still PASS margin +367886336 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS162 start +374513664 (~380MB) / end +380178432 (~380MB); margin ~380MB declining series — watch gate; this lane 7810478080 B start / 7809806336 B end, watch gate. Note start point 7810478080 comparisons: vs 162 start -5955584 B, vs 162 end -11620352 B, vs TMPIMAGE170 probe -20480 B; within-lane delta -671744 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets163-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS162 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE170/STATUS134/ASSETS162 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE170. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets163-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS162 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): TMPIMAGE170 probe 13.072/14.576/13.076; TMPIMAGE169 probe 13.094/14.598/13.098; TMPIMAGE168 probe 13.125/14.629/13.129; ASSETS161 start 13.128/14.632/13.132; ASSETS161 end 13.127/14.631/13.131; ASSETS162 start 13.093/14.597/13.097; ASSETS162 end 13.091/14.595/13.095; TMPIMAGE167 probe 13.153/14.657/13.157; ASSETS160 start 13.171/14.675/13.175; ASSETS160 end 13.170/14.674/13.174;

at TMPIMAGE170 probe 13.072/14.576/13.076h remaining;
at TMPIMAGE169 probe 13.094/14.598/13.098h remaining;
at TMPIMAGE168 probe 13.125/14.629/13.129h remaining;
at ASSETS161 start 13.128/14.632/13.132h remaining;
at ASSETS161 end 13.127/14.631/13.131h remaining;
at ASSETS162 start 13.093/14.597/13.097h remaining;
at ASSETS162 end 13.091/14.595/13.095h remaining;
at TMPIMAGE167 probe 13.153/14.657/13.157h remaining;
at ASSETS160 start 13.171/14.675/13.175h remaining;
at ASSETS160 end 13.170/14.674/13.174h remaining;
at this lane start 13.064/14.568/13.068h remaining (47029/52444/47043s);
at this lane end 13.062/14.566/13.065h remaining (47021/52436/47035s);
carried seconds tokens 47260/52675/47274/47257/52672/47271;
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE170 sibling (this lane — `TMPIMAGE170-AUDIT.md` PRESENT at start+end snapshots (20721 B), probe DF 7810498560):
`TMPIMAGE170-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS134-AUDIT.md` sibling `STATUS134-AUDIT.md` PRESENT at start+end snapshots (47933 B).
`ASSETS162-AUDIT.md` sibling `ASSETS162-AUDIT.md` PRESENT at start+end snapshots (44835 B).

`TMPIMAGE170-AUDIT.md` PRESENT at start+end snapshots (20721 B)
`TMPIMAGE169-AUDIT.md` PRESENT at start+end snapshots (21408 B)
`TMPIMAGE168-AUDIT.md` PRESENT at start+end snapshots (21168 B)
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
`STATUS135-AUDIT.md` ABSENT at start+end snapshots
`STATUS134-AUDIT.md` PRESENT at start+end snapshots (47933 B)
`STATUS133-AUDIT.md` PRESENT at start+end snapshots (45714 B)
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
`ASSETS163-AUDIT.md` ABSENT at start+end snapshots
`ASSETS162-AUDIT.md` PRESENT at start+end snapshots (44835 B)
`ASSETS161-AUDIT.md` PRESENT at start+end snapshots (43624 B)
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
`PUSH226-AUDIT.md` ABSENT at start+end snapshots
`PUSH225-AUDIT.md` ABSENT at start+end snapshots
`PUSH224-AUDIT.md` PRESENT at start+end snapshots (4574 B)
`PUSH223-AUDIT.md` PRESENT at start+end snapshots (4713 B)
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
`HEALTH173-AUDIT.md` ABSENT at start+end snapshots
`HEALTH172-AUDIT.md` ABSENT at start+end snapshots
`HEALTH171-AUDIT.md` ABSENT at start+end snapshots
`HEALTH170-AUDIT.md` ABSENT at start+end snapshots
`HEALTH169-AUDIT.md` ABSENT at start+end snapshots
`HEALTH168-AUDIT.md` ABSENT at start+end snapshots
`HEALTH167-AUDIT.md` ABSENT at start+end snapshots
`HEALTH166-AUDIT.md` ABSENT at start+end snapshots
`HEALTH165-AUDIT.md` ABSENT at start+end snapshots
`HEALTH164-AUDIT.md` ABSENT at start+end snapshots
`HEALTH163-AUDIT.md` ABSENT at start+end snapshots
`HEALTH162-AUDIT.md` PRESENT at start+end snapshots (21583 B)
`HEALTH161-AUDIT.md` PRESENT at start+end snapshots (21778 B)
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
`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)
`RELEASE141-AUDIT.md` PRESENT at start+end snapshots (27254 B)
`RELEASE140-AUDIT.md` PRESENT at start+end snapshots (27139 B)
`RELEASE139-AUDIT.md` PRESENT at start+end snapshots (27097 B)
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

- Lane-start briefed token: HEAD ec580bf3 per brief/ASSETS162 (`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`, token form as found `ec580bf3`) (PUSH225 may land) — live HEAD at start snapshot 74dc6b17, unchanged at end snapshot 74dc6b17:
  parent ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token ec580bf3, grandparent b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f token b0ba53a8.
  Briefed token ec580bf3 is parent at snapshots; PUSH225 audit ABSENT at start+end snapshots; PUSH224 audit PRESENT at start+end snapshots; PUSH225 may land (record commit may land after push224 record commit now parent).
  `PUSH225-AUDIT.md` `PUSH225-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH224-AUDIT.md` `PUSH224-AUDIT.md` PRESENT at start+end snapshots (4574 B).
  Actual HEAD full stated.

- Recorded start snapshot (`logs/phase-assets163-snapshot.log`): HEAD_SHORT 74dc6b1, token 74dc6b17, token 74dc6b1, token ec580bf3, token ec580bf, HEAD_FULL `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`, parent `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (token ec580bf3, short ec580bf), grandparent `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` (token b0ba53a8, short b0ba53a), subject `work: push224 record, status131, release125, health151, assets138, tmpimage126`.

- Recorded end snapshot (`logs/phase-assets163-snapshot-end.log`): HEAD_SHORT 74dc6b1, token 74dc6b17, token 74dc6b1, token ec580bf3, token ec580bf, HEAD_FULL `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`, parent `ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (token ec580bf3), grandparent `b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` (token b0ba53a8), subject `work: push224 record, status131, release125, health151, assets138, tmpimage126`. HEAD UNCHANGED between formal start and end snapshots (74dc6b17 at start, 74dc6b17 at end; PUSH225 may land):

ANC0 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 work: push224 record, status131, release125, health151, assets138, tmpimage126
ANC1 ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f work: push223 record, status130, release124, health150, assets137, tmpimage125
ANC2 b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f 48d610439d81755b8c3f5e5fc09e04e59b72aecb work: push222 record, status129, release123, health149, assets136, tmpimage124
ANC3 48d610439d81755b8c3f5e5fc09e04e59b72aecb e4a84422b318396791844ca5145c050a64f6d06d work: push221 record, status128, release122, health148, assets135, tmpimage123
ANC4 e4a84422b318396791844ca5145c050a64f6d06d ef72667ca6c1926331402b69b3ece30be2c56a0f work: push220 record, status127, release121, health147, assets134, tmpimage122
ANC5 ef72667ca6c1926331402b69b3ece30be2c56a0f 2a64f82874cc876a5285328833c4f2f6d7e3f73a work: push219 record, status126, release120, health146, assets133, tmpimage121
ANC6 2a64f82874cc876a5285328833c4f2f6d7e3f73a debe2b90149ce9f3cb9ed2e55775b64c36700bc6 work: push218 record, status125, release119, health145, assets132, tmpimage120
ANC7 debe2b90149ce9f3cb9ed2e55775b64c36700bc6 e276c21e949809d542cccb3b30e7c306f558fbc9 work: push217 record, status124, release118, health144, assets131, tmpimage119
ANC8 e276c21e949809d542cccb3b30e7c306f558fbc9 15978e1ad645d28ea456b66d77dfd1746214739e work: push216 record, status123, release117, health143, assets130, tmpimage118
ANC9 15978e1ad645d28ea456b66d77dfd1746214739e 21075aadaf61351bb5a35ae4a086986483411e1b work: push215 record, status122, release116, health142, assets129, tmpimage117
ANC10 21075aadaf61351bb5a35ae4a086986483411e1b 9f1a63bbc616fb0cc4f5dc882052480826226c56 work: push214 record, status121, release115, health141, assets128, tmpimage116
ANC11 9f1a63bbc616fb0cc4f5dc882052480826226c56 009c477a449a1fbaadc9e71482cc885f16ab98ff work: push213 record, status120, release114, health140, assets127, tmpimage115
ANC12 009c477a449a1fbaadc9e71482cc885f16ab98ff 437b933caa2ab39f2e68739c390f9240540a5a6b work: push212 record, status119, release113, health139, assets126, tmpimage114
ANC13 437b933caa2ab39f2e68739c390f9240540a5a6b 9b82943028066302ccad63b343d586807c9932da work: push211 record, status118, release112, health138, assets125, tmpimage113
ANC14 9b82943028066302ccad63b343d586807c9932da 253b0e49796818e2684e4449d04b18ab2a030281 work: push210 record, status117, release111, health137, assets124, tmpimage112
ANC15 253b0e49796818e2684e4449d04b18ab2a030281 a978ebad7b1bcfffa6ca84c35cf84f5949951e99 work: push209 record, status116, release110, health136, assets123, tmpimage111
ANC16 a978ebad7b1bcfffa6ca84c35cf84f5949951e99 fba9b95da71113e90fa38c6813ecdde2b51949cd work: push208 record, status115, release109, health135, assets122, tmpimage110
ANC17 fba9b95da71113e90fa38c6813ecdde2b51949cd ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 work: push207 record, status114, release108, health134, assets121, tmpimage109
ANC18 ee6509f2b4ad563c4187b2c5ebf3a6d566f79510 8418d2bc6359b623c503d46559228c1565f6ea1f work: push206 record, status113, release107, health133, assets120, tmpimage108
ANC19 8418d2bc6359b623c503d46559228c1565f6ea1f 455ac0a32fe78e7f2d379f28f5c4575b286f9230 work: push205 record, status112, release106, health132, assets119, tmpimage107
ANC20 455ac0a32fe78e7f2d379f28f5c4575b286f9230 ae81de85c30e2a5265484745f43c100df4dfb82a work: push204 record, status111, release105, health131, assets118, tmpimage106
ANC21 ae81de85c30e2a5265484745f43c100df4dfb82a 4481fe66e71a1f7cd4d0548ef80120da930c76ce work: push203 record, status110, release104, health130, assets117, tmpimage105
ANC22 4481fe66e71a1f7cd4d0548ef80120da930c76ce 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e work: push202 record, status109, release103, health129, assets116, tmpimage104
ANC23 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e 6231dd3d31c28a9bc84118d822d6ab51a1738b3c work: push201 record, status108, release102, health128, assets115, tmpimage103
ANC24 6231dd3d31c28a9bc84118d822d6ab51a1738b3c 7239865004e928306c729bdf495ce47e1eb37e12 work: push200 record, status107, release101, health127, assets114, tmpimage102
ANC25 7239865004e928306c729bdf495ce47e1eb37e12 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 work: push199 record, status106, release100, health126, assets113, tmpimage101
ANC26 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 3a13fea440d8c50295ae8aafbf9112c0821d7a5f work: push198 record, status105, release99, health125, assets112, tmpimage100
ANC27 3a13fea440d8c50295ae8aafbf9112c0821d7a5f 24df06a69a2937cf9f18dbc8788b46e7671af0f1 work: push197 record, status104, release98, health124, assets111, tmpimage99
ANC28 24df06a69a2937cf9f18dbc8788b46e7671af0f1 329b31ec857478b29510eb0e336f76d547dc5f0b work: push196 record, status103, release97, health123, assets110, tmpimage98
ANC29 329b31ec857478b29510eb0e336f76d547dc5f0b 2833b38d51106d1894d5cb548f5fa50b9e0f9c24 work: push195 record, status102, release96, health122, assets109, tmpimage97

- HEAD actual: 74dc6b17 at start snapshot and 74dc6b17 at end snapshot — start full 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 verified above; end full 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 verified above; tokens 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a, 48d610439d81755b8c3f5e5fc09e04e59b72aecb, 48d61043, 48d6104, e4a84422b318396791844ca5145c050a64f6d06d, e4a84422, e4a8442, ef72667ca6c1926331402b69b3ece30be2c56a0f, ef72667c, ef72667, 2a64f82874cc876a5285328833c4f2f6d7e3f73a, 2a64f828, 2a64f82, debe2b90149ce9f3cb9ed2e55775b64c36700bc6, debe2b90, debe2b9, e276c21e949809d542cccb3b30e7c306f558fbc9, e276c21e, e276c21, 15978e1ad645d28ea456b66d77dfd1746214739e, 15978e1a, 15978e1, 21075aadaf61351bb5a35ae4a086986483411e1b, 21075aad, 21075aa, 9f1a63bbc616fb0cc4f5dc882052480826226c56, 9f1a63bb, 9f1a63b, 009c477a449a1fbaadc9e71482cc885f16ab98ff, 009c477a, 009c477, 437b933caa2ab39f2e68739c390f9240540a5a6b, 437b933c, 437b933, 9b82943028066302ccad63b343d586807c9932da, 9b829430, 9b82943, 253b0e49796818e2684e4449d04b18ab2a030281, 253b0e49, 253b0e4, a978ebad7b1bcfffa6ca84c35cf84f5949951e99, a978ebad, a978eba, fba9b95da71113e90fa38c6813ecdde2b51949cd, fba9b95d, fba9b95, ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, ee6509f2, ee6509f, 8418d2bc6359b623c503d46559228c1565f6ea1f, 8418d2bc, 8418d2b, 455ac0a32fe78e7f2d379f28f5c4575b286f9230, 455ac0a3, 455ac0a, ae81de85c30e2a5265484745f43c100df4dfb82a, ae81de85, ae81de8, 4481fe66e71a1f7cd4d0548ef80120da930c76ce, 4481fe66, 4481fe6, 5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e, 5fa9171a, 5fa9171, 6231dd3d31c28a9bc84118d822d6ab51a1738b3c, 6231dd3d, 6231dd3, 7239865004e928306c729bdf495ce47e1eb37e12, 72398650, 7239865, 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, 96d31c0a, 96d31c0, 3a13fea440d8c50295ae8aafbf9112c0821d7a5f, 3a13fea4, 3a13fea, 24df06a69a2937cf9f18dbc8788b46e7671af0f1, 24df06a6, 24df06a, 329b31ec857478b29510eb0e336f76d547dc5f0b, 329b31ec, 329b31e, 2833b38d51106d1894d5cb548f5fa50b9e0f9c24, 2833b38d, 2833b38, ec580bf3 carried; briefed token ec580bf3 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH225 record bundle lands after end snapshot it will show there.

PUSH225 may land note: `PUSH225-AUDIT.md` ABSENT at start+end snapshots; `PUSH224-AUDIT.md` `PUSH224-AUDIT.md` PRESENT at start+end snapshots (4574 B); PUSH225 record commit not yet separate audit at end snapshot (HEAD now 74dc6b17, briefed ec580bf3 parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (ec580bf3 briefed HEAD/BRIEFED parent, 74dc6b17 actual HEAD, parent and ancestor chain + full forms).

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

`scripts/test-assets163.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7810478080`, gate 7441920000 + margin 368558080 + arithmetic 7810478080-7441920000=368558080 + PASS, end DF 7809806336 delta -671744 + arithmetic 7809806336-7810478080=-671744 + end margin 367886336, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807 full HEAD token + 74dc6b17 token + 74dc6b1 token + ec580bf3 token + ec580bf token + ec580bf3 token form as found, PUSH225 may land + ... + PUSH185 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets163-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets163/seed-audit.md`, df token flipped DF_FREE 7810478080 to DF_FREE 7810478081, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets163-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets163-harness-postclean.log`), seed FAIL (`logs/phase-assets163-seed-postclean.log`), scratch absent verified (`logs/phase-assets163-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets163-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets163.py`, `logs/phase-assets163-*.log`.
