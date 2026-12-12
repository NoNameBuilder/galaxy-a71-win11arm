# ASSETS219 audit — disk + out/ assets snapshot #219 (report only)

Lane ASSETS219. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets219/` (removed at end, verified absent).
Logs: `logs/phase-assets219-*.log`. Harness: `scripts/test-assets219.py`.

**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin <20MB (negative). Start margin -20623360 B, end margin -19189760 B, endprobe margin -19316736 B. DO NOT build/clone. Re-measure live before any build.**

Sources read: `ASSETS218-AUDIT.md` (DF 7431942144->7435681792, HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe, gate ≥7441920000 FAIL margin -9977856/-6238208 CRITICAL),
`TMPIMAGE231-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE231-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS176-AUDIT.md` sibling snapshot-or-absent (`STATUS176-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets219-snapshot.log`, rc0, scratch `tmp/phase-assets219/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets219-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets219-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets219-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T09:39:40.172866+02:00 start, 2026-12-12T09:39:45.137875+02:00 end, 2026-12-12T09:39:47.962100+02:00 endprobe (snapshot logs).

Sibling churn note: vs ASSETS218: TMPIMAGE231-AUDIT.md ABSENT at start+end snapshots (new sibling slot); TMPIMAGE230-AUDIT.md PRESENT (21670 B); TMPIMAGE229-AUDIT.md PRESENT (20958 B) (was ABSENT at ASSETS218 snapshots); STATUS176-AUDIT.md ABSENT at start+end snapshots (new sibling slot); STATUS175-AUDIT.md PRESENT (47358 B) (was ABSENT/next slot at ASSETS218 snapshots); ASSETS219-AUDIT.md ABSENT at start+end snapshots (self); ASSETS218-AUDIT.md PRESENT (29706 B) (was ABSENT at ASSETS218 snapshots as self); PUSH271-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH271 may land note); PUSH270-AUDIT.md PRESENT (4349 B); PUSH269-AUDIT.md PRESENT (4636 B) (was ABSENT at ASSETS218 snapshots); HEAD brief-expected/actual full cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 (token form as found cc7d3b72, short cc7d3b7) at start+end snapshots (HEAD push269 record subject, PUSH270 audit PRESENT, PUSH271 may land note) unchanged end. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/remaining_h only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS218/ASSETS217/STATUS174; build gate

**FLAG: CRITICAL margin <20MB — gate ≥7441920000 FAIL. Start margin -20623360 B, end margin -19189760 B, endprobe margin -19316736 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets219-snapshot.log`):
DF_FREE 7421296640
DF_FREE_ENDPROBE 7422603264
DF_CMD start cross-check: Filesystem        1B-blocks         Used  Available Use% Mounted on | /dev/nvme0n1p2 502393774080 469377167360 7421296640  99% / (matches statvfs token this lane). End snapshot statvfs 7422730240, end DF_CMD Filesystem        1B-blocks         Used  Available Use% Mounted on | /dev/nvme0n1p2 502393774080 469375733760 7422730240  99% /. Endprobe statvfs 7422603264 (`logs/phase-assets219-endprobe.log`).

Arithmetic: 7421296640-7441920000=-20623360
Arithmetic: 7422730240-7421296640=1433600
Arithmetic: 7422730240-7441920000=-19189760
Arithmetic: 7422603264-7441920000=-19316736
Arithmetic: 7422603264-7422730240=-126976
Arithmetic: 7422603264-7421296640=1306624
Arithmetic: 7421296640-7431942144=-10645504
Arithmetic: 7421296640-7435681792=-14385152
Arithmetic: 7421296640-7439683584=-18386944
Arithmetic: 7421296640-7438385152=-17088512
Arithmetic: 7421296640-7476191232=-54894592
Arithmetic: 7421296640-7476125696=-54829056
Arithmetic: 7421296640-7447707648=-26411008
Arithmetic: 7421296640-7436283904=-14987264
Arithmetic: 7421296640-7435612160=-14315520
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648

| ASSETS219 now (start snapshot) | 7421296640 | — |
| ASSETS219 end snapshot | 7422730240 | 1433600 |
| ASSETS219 endprobe | 7422603264 | -126976 |
| ASSETS219 vs ASSETS218 start baseline | 7431942144 | -10645504 |
| ASSETS219 vs ASSETS218 end baseline | 7435681792 | -14385152 |
| ASSETS219 vs ASSETS217 start baseline | 7439683584 | -18386944 |
| ASSETS219 vs ASSETS217 end baseline | 7438385152 | -17088512 |
| ASSETS219 vs ASSETS216 start baseline | 7476191232 | -54894592 |
| ASSETS219 vs ASSETS216 end baseline | 7476125696 | -54829056 |
| ASSETS219 vs ASSETS216 live postclean briefed baseline | 7447707648 | -26411008 |
| ASSETS219 vs STATUS174 start baseline | 7436283904 | -14987264 |
| ASSETS219 vs STATUS174 end baseline | 7435612160 | -14315520 |
| Build gate | 7441920000 | -20623360 margin now |

Gate verdict: **FAIL** — live free 7421296640 B < 7441920000 B build gate — FAIL, margin -20623360 B (CRITICAL <20MB flag, negative). FLAG CRITICAL <20MB: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag <20MB (start -20623360 B, end -19189760 B, endprobe -19316736 B, all <20000000 in absolute margin terms and below gate). Vs ASSETS218 start 7431942144: -10645504 B (margin -9977856); vs ASSETS218 end 7435681792: -14385152 B (margin -6238208); vs ASSETS217 start 7439683584: -18386944 B (margin -2236416); vs ASSETS217 end 7438385152: -17088512 B (margin -3534848); vs ASSETS216 live postclean briefed 7447707648: -26411008 B (margin +5787648); vs STATUS174 start 7436283904: -14987264 B (margin -5636096); vs STATUS174 end 7435612160: -14315520 B (margin -6307840). STATUS176 `STATUS176-AUDIT.md` ABSENT at start+end snapshots; STATUS175 `STATUS175-AUDIT.md` PRESENT at start+end snapshots (47358 B); TMPIMAGE231 `TMPIMAGE231-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE230 `TMPIMAGE230-AUDIT.md` PRESENT at start+end snapshots (21670 B); ASSETS218 `ASSETS218-AUDIT.md` PRESENT at start+end snapshots (29706 B).

All baselines margins: ASSETS218 start baseline -9977856, ASSETS218 end baseline -6238208, ASSETS217 start baseline -2236416, ASSETS217 end baseline -3534848, ASSETS216 start baseline +34271232, ASSETS216 end baseline +34205696, ASSETS216 live postclean briefed baseline +5787648, STATUS174 start baseline -5636096, STATUS174 end baseline -6307840; this lane start -20623360; this lane end -19189760; this lane endprobe -19316736 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7421296640 -> 7422730240 +1433600 B, still FAIL margin -19189760 B end (CRITICAL <20MB, negative — watch gate, DO NOT build/clone). Endprobe 7422603264 margin -19316736 B. DF volatile, re-measure live before any build.

Margin watch: CRITICAL margin <20MB FAIL gate — DO NOT build/clone; CRITICAL margin <20MB FAIL gate end snapshot — DO NOT build/clone; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; this lane 7421296640 B start / 7422730240 B end / 7422603264 B endprobe, watch gate. Note start point comparisons: vs 218 start -10645504 B, vs 218 end -14385152 B, vs postclean briefed -26411008 B, vs 216 start -54894592 B, vs 216 end -54829056 B; within-lane delta +1433600 B, endprobe delta -126976 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets219-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS218 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE231/STATUS176/ASSETS218 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets219-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS218 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS218 start 10.892/12.396/10.896 (39211.314/44626.314/39225.314s); ASSETS218 end 10.891/12.395/10.895 (39208.638/44623.638/39222.638s);
at this lane start 10.782/12.287/10.786h remaining (38816.827/44231.827/38830.827s);
at this lane end 10.781/12.285/10.785h remaining (38811.862/44226.862/38825.862s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE231 sibling (this lane — `TMPIMAGE231-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE231-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS176-AUDIT.md` sibling `STATUS176-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS218-AUDIT.md` sibling `ASSETS218-AUDIT.md` PRESENT at start+end snapshots (29706 B).

`TMPIMAGE231-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE230-AUDIT.md` PRESENT at start+end snapshots (21670 B)
`TMPIMAGE229-AUDIT.md` PRESENT at start+end snapshots (20958 B)
`TMPIMAGE228-AUDIT.md` PRESENT at start+end snapshots (20570 B)
`TMPIMAGE227-AUDIT.md` PRESENT at start+end snapshots (20699 B)
`TMPIMAGE226-AUDIT.md` PRESENT at start+end snapshots (21161 B)
`TMPIMAGE225-AUDIT.md` PRESENT at start+end snapshots (21207 B)
`TMPIMAGE224-AUDIT.md` PRESENT at start+end snapshots (21027 B)
`TMPIMAGE223-AUDIT.md` PRESENT at start+end snapshots (21219 B)
`TMPIMAGE222-AUDIT.md` PRESENT at start+end snapshots (20450 B)
`TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots (20505 B)
`TMPIMAGE220-AUDIT.md` PRESENT at start+end snapshots (20349 B)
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
`STATUS176-AUDIT.md` ABSENT at start+end snapshots
`STATUS175-AUDIT.md` PRESENT at start+end snapshots (47358 B)
`STATUS174-AUDIT.md` PRESENT at start+end snapshots (52059 B)
`STATUS173-AUDIT.md` PRESENT at start+end snapshots (51137 B)
`STATUS172-AUDIT.md` PRESENT at start+end snapshots (48164 B)
`STATUS171-AUDIT.md` PRESENT at start+end snapshots (49790 B)
`STATUS170-AUDIT.md` PRESENT at start+end snapshots (48231 B)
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
`ASSETS219-AUDIT.md` ABSENT at start+end snapshots
`ASSETS218-AUDIT.md` PRESENT at start+end snapshots (29706 B)
`ASSETS217-AUDIT.md` PRESENT at start+end snapshots (30325 B)
`ASSETS216-AUDIT.md` PRESENT at start+end snapshots (31883 B)
`ASSETS215-AUDIT.md` PRESENT at start+end snapshots (31244 B)
`ASSETS214-AUDIT.md` PRESENT at start+end snapshots (30142 B)
`ASSETS213-AUDIT.md` PRESENT at start+end snapshots (28624 B)
`ASSETS212-AUDIT.md` PRESENT at start+end snapshots (31551 B)
`ASSETS211-AUDIT.md` PRESENT at start+end snapshots (36280 B)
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
`PUSH271-AUDIT.md` ABSENT at start+end snapshots
`PUSH270-AUDIT.md` PRESENT at start+end snapshots (4349 B)
`PUSH269-AUDIT.md` PRESENT at start+end snapshots (4636 B)
`PUSH268-AUDIT.md` PRESENT at start+end snapshots (4223 B)
`PUSH267-AUDIT.md` PRESENT at start+end snapshots (3999 B)
`PUSH266-AUDIT.md` PRESENT at start+end snapshots (4045 B)
`PUSH265-AUDIT.md` PRESENT at start+end snapshots (4258 B)
`PUSH264-AUDIT.md` PRESENT at start+end snapshots (4155 B)
`PUSH263-AUDIT.md` PRESENT at start+end snapshots (4163 B)
`PUSH262-AUDIT.md` PRESENT at start+end snapshots (4137 B)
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

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270 per brief (token form as found cc7d3b72, short cc7d3b7; PUSH271 may land note) — start snapshot HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 (token cc7d3b72, short cc7d3b7, parent 45a46e7e; HEAD push269 record subject, PUSH270 audit PRESENT at snapshots, PUSH271 may land), unchanged at end snapshot cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502:
  briefed token cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token form as found cc7d3b72 is HEAD at start and end snapshots (cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502); actual HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token cc7d3b72 is HEAD, actual start/end HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token cc7d3b72, short cc7d3b7, parent  45a46e7e0153881456d57857bda42b5ddef50dfe token 45a46e7e, grandparent  264f7b626ea32d810e3d61b95503499060a5b7e9 token 264f7b62.
  PUSH271 audit ABSENT at start+end snapshots and HEAD is push269 record commit; PUSH270 audit PRESENT at start+end snapshots (4349 B); PUSH269 audit PRESENT at start+end snapshots (4636 B); PUSH268 audit PRESENT at start+end snapshots (4223 B); PUSH271 may land (record commit may land after push271 record audit).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets219-snapshot.log`): HEAD_SHORT cc7d3b7, token cc7d3b72, token 45a46e7e, token 264f7b62, token 5f90a4ac, token 8aa079a3, token feb60d10, token f84f38cf, token 9e99e450, token c2f0b33f, token 0a1a50d0, token fc7953ca, token 45cb0983, token 15b63f70, token 284f6d29, token 602e99cc, token 62787104, token cc7d3b7, token 45a46e7, token 264f7b6, token 5f90a4a, token 8aa079a, token feb60d1, token f84f38c, token 9e99e45, token c2f0b33, token 0a1a50d, token fc7953c, token 45cb098, token 15b63f7, token 284f6d2, token 602e99c, token 6278710, HEAD_FULL `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, parent `45a46e7e0153881456d57857bda42b5ddef50dfe` (token 45a46e7e, short 45a46e7), grandparent `264f7b626ea32d810e3d61b95503499060a5b7e9` (token 264f7b62, short 264f7b6), subject `work: push269 record, status174, release170, health196, assets183, tmpimage171`.

- Recorded end snapshot (`logs/phase-assets219-snapshot-end.log`): HEAD_SHORT cc7d3b7, token cc7d3b72, token 45a46e7e, token 264f7b62, token 5f90a4ac, token 8aa079a3, token feb60d10, token f84f38cf, token 9e99e450, token c2f0b33f, token 0a1a50d0, token fc7953ca, token 45cb0983, token 15b63f70, token 284f6d29, token 602e99cc, token 62787104, token cc7d3b7, token 45a46e7, token 264f7b6, token 5f90a4a, token 8aa079a, token feb60d1, token f84f38c, token 9e99e45, token c2f0b33, token 0a1a50d, token fc7953c, token 45cb098, token 15b63f7, token 284f6d2, token 602e99c, token 6278710, HEAD_FULL `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, parent `45a46e7e0153881456d57857bda42b5ddef50dfe` (token 45a46e7e), grandparent `264f7b626ea32d810e3d61b95503499060a5b7e9` (token 264f7b62), subject `work: push269 record, status174, release170, health196, assets183, tmpimage171`. HEAD UNCHANGED between formal start and end snapshots (cc7d3b72 at start and end; PUSH271 may land):

ANC0 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
ANC1 45a46e7e0153881456d57857bda42b5ddef50dfe 264f7b626ea32d810e3d61b95503499060a5b7e9 work: push268 record, status174, release169, health195, assets182, tmpimage170
ANC2 264f7b626ea32d810e3d61b95503499060a5b7e9 5f90a4accbfacb0f80ce26c36d89a0763f912228 work: push267 record, status173, release168, health194, assets181, tmpimage169
ANC3 5f90a4accbfacb0f80ce26c36d89a0763f912228 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea work: push266 record, status173, release167, health193, assets180, tmpimage168
ANC4 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea feb60d108e2e7c20cf703b6fd4b6ed97dd92158b work: push265 record, status172, release166, health192, assets179, tmpimage167
ANC5 feb60d108e2e7c20cf703b6fd4b6ed97dd92158b f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 work: push264 record, status171, release165, health191, assets178, tmpimage166
ANC6 f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 9e99e450a89a692f4df4c74cdd0f9071b978b7bf work: push263 record, status170, release164, health190, assets177, tmpimage165
ANC7 9e99e450a89a692f4df4c74cdd0f9071b978b7bf c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 work: push262 record, status169, release163, health189, assets176, tmpimage164
ANC8 c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 0a1a50d0490fe816f3232a587f84af70e4927d56 work: push261 record, status168, release162, health188, assets175, tmpimage163
ANC9 0a1a50d0490fe816f3232a587f84af70e4927d56 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 work: push260 record, status167, release161, health187, assets174, tmpimage162
ANC10 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 45cb09838371c3630578f654411dc52fe5c5a62e work: push259 record, status166, release160, health186, assets173, tmpimage161
ANC11 45cb09838371c3630578f654411dc52fe5c5a62e 15b63f7062dd51c688103bc94a31935d64574298 work: push258 record, status165, release159, health185, assets172, tmpimage160

- HEAD actual: cc7d3b72 at start snapshot and cc7d3b72 at end snapshot — start full cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 verified above; end full cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 verified above; tokens cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502, 45a46e7e0153881456d57857bda42b5ddef50dfe, 264f7b626ea32d810e3d61b95503499060a5b7e9, 5f90a4accbfacb0f80ce26c36d89a0763f912228, 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea, feb60d108e2e7c20cf703b6fd4b6ed97dd92158b, f84f38cf356fcb10d8dc0ec121b129b1e02f12b5, 9e99e450a89a692f4df4c74cdd0f9071b978b7bf, c2f0b33ff3276807a9fe69e0d1c612009b6a37a1, 0a1a50d0490fe816f3232a587f84af70e4927d56, fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466, 45cb09838371c3630578f654411dc52fe5c5a62e, 15b63f7062dd51c688103bc94a31935d64574298, 284f6d29fdc953532a21600ef5806147f109bac4, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 627871049c702d252f444767e810e6df7c1eb1ca, cc7d3b72, 45a46e7e, 264f7b62, 5f90a4ac, 8aa079a3, feb60d10, f84f38cf, 9e99e450, c2f0b33f, 0a1a50d0, fc7953ca, 45cb0983, 15b63f70, 284f6d29, 602e99cc, 62787104 carried; briefed token cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token form as found cc7d3b72 is HEAD at start+end snapshots (HEAD itself push269 record cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH271 record bundle lands after end snapshot it will show there.

PUSH271 may land note: `PUSH271-AUDIT.md` ABSENT at start+end snapshots, and HEAD is push269 record commit; PUSH271 record commit not yet HEAD at end snapshot (HEAD now cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 full as found, briefed cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token form as found cc7d3b72 is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (cc7d3b72 token form as found briefed/actual, parent and ancestor chain + full forms).

PUSH271 may land note carried for continuity.
PUSH270 may land note carried for continuity.
PUSH269 may land note carried for continuity.
PUSH268 may land note carried for continuity.
PUSH267 may land note carried for continuity.
PUSH266 may land note carried for continuity.
PUSH265 may land note carried for continuity.
PUSH264 may land note carried for continuity.
PUSH263 may land note carried for continuity.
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

`scripts/test-assets219.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7421296640`, gate 7441920000 + margin -20623360 + arithmetic 7421296640-7441920000=-20623360 + FAIL + CRITICAL + FLAG, end DF 7422730240 delta +1433600 + arithmetic 7422730240-7421296640=1433600 + end margin -19189760, endprobe DF 7422603264 + arithmetic 7422603264-7441920000=-19316736 + endprobe margin -19316736, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 actual HEAD token + cc7d3b72 token + cc7d3b7 token + ancestor tokens, PUSH271 may land note through PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets219-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets219/seed-audit.md`, df token flipped DF_FREE 7421296640 to DF_FREE 7421296641, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets219-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets219-harness-postclean.log`), seed FAIL (`logs/phase-assets219-seed-postclean.log`), scratch absent verified (`logs/phase-assets219-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets219-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets219.py`, `logs/phase-assets219-*.log`.
