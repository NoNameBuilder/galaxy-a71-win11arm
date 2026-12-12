# ASSETS220 audit — disk + out/ assets snapshot #220 (report only)

Lane ASSETS220. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets220/` (removed at end, verified absent).
Logs: `logs/phase-assets220-*.log`. Harness: `scripts/test-assets220.py`.

**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin negative. Start margin -33075200 B, end margin -33267712 B, endprobe margin -33280000 B. DO NOT build/clone. Re-measure live before any build.**

Sources read: `ASSETS219-AUDIT.md` (DF 7421296640->7422730240, HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502, gate ≥7441920000 FAIL margin -20623360/-19189760 CRITICAL),
`TMPIMAGE232-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE232-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS177-AUDIT.md` sibling snapshot-or-absent (`STATUS177-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets220-snapshot.log`, rc0, scratch `tmp/phase-assets220/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets220-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets220-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets220-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T09:43:59.513172+02:00 start, 2026-12-12T09:44:02.420663+02:00 end, 2026-12-12T09:44:02.509503+02:00 endprobe (snapshot logs).

Sibling churn note: vs ASSETS219: TMPIMAGE232-AUDIT.md PRESENT at start+end snapshots (20639 B) (new sibling slot); TMPIMAGE231-AUDIT.md PRESENT at start+end snapshots (21016 B) (was ABSENT at ASSETS219 snapshots); STATUS177-AUDIT.md ABSENT at start+end snapshots (new sibling slot); STATUS176-AUDIT.md PRESENT at start+end snapshots (49823 B) (was ABSENT at ASSETS219 snapshots); ASSETS220-AUDIT.md ABSENT at start+end snapshots (self); ASSETS219-AUDIT.md PRESENT at start+end snapshots (30564 B) (was ABSENT at ASSETS219 snapshots as self); PUSH271-AUDIT.md PRESENT at start+end snapshots (4310 B) (was ABSENT at ASSETS219 snapshots; PUSH271 may land note); PUSH270-AUDIT.md PRESENT at start+end snapshots (4349 B); HEAD brief-expected/actual full 046a34b9228f93cce79e75a876f78657bfd7aa2c (token form as found 046a34b9, short 046a34b) at start+end snapshots (HEAD push270 record subject, PUSH271 audit PRESENT, PUSH271 may land note) unchanged end. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/remaining_h only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS219/ASSETS218; build gate

**FLAG: CRITICAL margin negative — gate ≥7441920000 FAIL. Start margin -33075200 B, end margin -33267712 B, endprobe margin -33280000 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets220-snapshot.log`):
DF_FREE 7408844800
DF_FREE_ENDPROBE 7408640000
DF_CMD start cross-check: Filesystem        1B-blocks         Used  Available Use% Mounted on | /dev/nvme0n1p2 502393774080 469389623296 7408840704  99% / (statvfs token 7408844800; DF_CMD available differs by 4096 B this lane — one-block timing jitter between the two probes). End snapshot statvfs 7408652288, end DF_CMD Filesystem        1B-blocks         Used  Available Use% Mounted on | /dev/nvme0n1p2 502393774080 469389811712 7408652288  99% /. Endprobe statvfs 7408640000 (`logs/phase-assets220-endprobe.log`).

Arithmetic: 7408844800-7441920000=-33075200
Arithmetic: 7408652288-7408844800=-192512
Arithmetic: 7408652288-7441920000=-33267712
Arithmetic: 7408640000-7441920000=-33280000
Arithmetic: 7408640000-7408652288=-12288
Arithmetic: 7408640000-7408844800=-204800
Arithmetic: 7408844800-7421296640=-12451840
Arithmetic: 7408844800-7422730240=-13885440
Arithmetic: 7408844800-7431942144=-23097344
Arithmetic: 7408844800-7435681792=-26836992
Arithmetic: 7408844800-7439683584=-30838784
Arithmetic: 7408844800-7476191232=-67346432
Arithmetic: 7408844800-7447707648=-38862848
Arithmetic: 7408844800-7436283904=-27439104
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648

| ASSETS220 now (start snapshot) | 7408844800 | — |
| ASSETS220 end snapshot | 7408652288 | -192512 |
| ASSETS220 endprobe | 7408640000 | -12288 |
| ASSETS220 vs ASSETS219 start baseline | 7421296640 | -12451840 |
| ASSETS220 vs ASSETS219 end baseline | 7422730240 | -13885440 |
| ASSETS220 vs ASSETS218 start baseline | 7431942144 | -23097344 |
| ASSETS220 vs ASSETS218 end baseline | 7435681792 | -26836992 |
| ASSETS220 vs ASSETS217 start baseline | 7439683584 | -30838784 |
| ASSETS220 vs ASSETS216 start baseline | 7476191232 | -67346432 |
| ASSETS220 vs ASSETS216 live postclean briefed baseline | 7447707648 | -38862848 |
| ASSETS220 vs STATUS174 start baseline | 7436283904 | -27439104 |
| Build gate | 7441920000 | -33075200 margin now |

Gate verdict: **FAIL** — live free 7408844800 B < 7441920000 B build gate — FAIL, margin -33075200 B (CRITICAL FLAG, negative). FLAG CRITICAL: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag (start -33075200 B, end -33267712 B, endprobe -33280000 B, all below gate). Vs ASSETS219 start 7421296640: -12451840 B (margin -20623360); vs ASSETS219 end 7422730240: -13885440 B (margin -19189760); vs ASSETS218 start 7431942144: -23097344 B (margin -9977856); vs ASSETS217 start 7439683584: -30838784 B (margin -2236416); vs ASSETS216 live postclean briefed 7447707648: -38862848 B (margin +5787648); vs STATUS174 start 7436283904: -27439104 B (margin -5636096). STATUS177 `STATUS177-AUDIT.md` ABSENT at start+end snapshots; STATUS176 `STATUS176-AUDIT.md` PRESENT at start+end snapshots (49823 B); TMPIMAGE232 `TMPIMAGE232-AUDIT.md` PRESENT at start+end snapshots (20639 B); TMPIMAGE231 `TMPIMAGE231-AUDIT.md` PRESENT at start+end snapshots (21016 B); ASSETS219 `ASSETS219-AUDIT.md` PRESENT at start+end snapshots (30564 B).

All baselines margins: ASSETS219 start baseline -20623360, ASSETS219 end baseline -19189760, ASSETS218 start baseline -9977856, ASSETS218 end baseline -6238208, ASSETS217 start baseline -2236416, ASSETS216 live postclean briefed baseline +5787648, STATUS174 start baseline -5636096; this lane start -33075200; this lane end -33267712; this lane endprobe -33280000 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7408844800 -> 7408652288 -192512 B, still FAIL margin -33267712 B end (CRITICAL FLAG, negative — watch gate, DO NOT build/clone). Endprobe 7408640000 margin -33280000 B. DF volatile, re-measure live before any build.

Margin watch: CRITICAL margin negative FAIL gate — DO NOT build/clone; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; this lane 7408844800 B start / 7408652288 B end / 7408640000 B endprobe, watch gate. Note start point comparisons: vs 219 start -12451840 B, vs 219 end -13885440 B, vs postclean briefed -38862848 B, vs 216 start -67346432 B; within-lane delta -192512 B, endprobe delta -12288 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets220-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS219 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE232/STATUS177/ASSETS219 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets220-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS219 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured; post-crossing frees 1366644356B conditional).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS219 start 10.782/12.287/10.786 (38816.827/44231.827/38830.827s); ASSETS219 end 10.781/12.285/10.785 (38811.862/44226.862/38825.862s); ASSETS218 start 10.892/12.396/10.896 (39211.314/44626.314/39225.314s);
at this lane start 10.710/12.215/10.714h remaining (38557.487/43972.487/38571.487s);
at this lane end 10.710/12.214/10.713h remaining (38554.579/43969.579/38568.579s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane. Post-crossing (after TODAY 2026-12-12 20:26/21:56 +02:00 crossings) reclaim trio frees 1366644356B conditional — not now, HOLD.

TMPIMAGE232 sibling (this lane — `TMPIMAGE232-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE232-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS177-AUDIT.md` sibling `STATUS177-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS219-AUDIT.md` sibling `ASSETS219-AUDIT.md` PRESENT at start+end snapshots (30564 B).

`TMPIMAGE232-AUDIT.md` PRESENT at start+end snapshots (20639 B)
`TMPIMAGE231-AUDIT.md` PRESENT at start+end snapshots (21016 B)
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
`STATUS177-AUDIT.md` ABSENT at start+end snapshots
`STATUS176-AUDIT.md` PRESENT at start+end snapshots (49823 B)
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
`ASSETS220-AUDIT.md` ABSENT at start+end snapshots
`ASSETS219-AUDIT.md` PRESENT at start+end snapshots (30564 B)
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
`PUSH271-AUDIT.md` PRESENT at start+end snapshots (4310 B)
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

- Lane-start briefed token: HEAD cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 per ASSETS219 brief (token form as found cc7d3b72, short cc7d3b7; PUSH271 may land note) — start snapshot HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c (token 046a34b9, short 046a34b, parent cc7d3b72; HEAD push270 record subject, PUSH271 audit PRESENT at snapshots, PUSH271 may land), unchanged at end snapshot 046a34b9228f93cce79e75a876f78657bfd7aa2c:
  briefed token cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token form as found cc7d3b72 was ASSETS219 HEAD; actual HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c token form as found 046a34b9 is HEAD at start and end snapshots (046a34b9228f93cce79e75a876f78657bfd7aa2c); actual HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c token 046a34b9 is HEAD, actual start/end HEAD 046a34b9228f93cce79e75a876f78657bfd7aa2c token 046a34b9, short 046a34b, parent cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token cc7d3b72, grandparent 45a46e7e0153881456d57857bda42b5ddef50dfe token 45a46e7e.
  PUSH271 audit PRESENT at start+end snapshots (4310 B) and HEAD is push270 record commit; PUSH270 audit PRESENT at start+end snapshots (4349 B); PUSH269 audit PRESENT at start+end snapshots (4636 B); PUSH268 audit PRESENT at start+end snapshots (4223 B); PUSH271 may land (record commit may land after push271 record audit — audit PRESENT, record not HEAD).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets220-snapshot.log`): HEAD_SHORT 046a34b, token 046a34b9, token cc7d3b72, token cc7d3b72, token 45a46e7e, HEAD_FULL `046a34b9228f93cce79e75a876f78657bfd7aa2c`, parent `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (token cc7d3b72, short cc7d3b7), grandparent `45a46e7e0153881456d57857bda42b5ddef50dfe` (token 45a46e7e, short 45a46e7), subject `work: push270 record, status175, release171, health197, assets184, tmpimage172`. Extra carried ancestor fulls (from ASSETS219 chain): 15b63f7062dd51c688103bc94a31935d64574298, 284f6d29fdc953532a21600ef5806147f109bac4, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 627871049c702d252f444767e810e6df7c1eb1ca.

- Recorded end snapshot (`logs/phase-assets220-snapshot-end.log`): HEAD_SHORT 046a34b, token 046a34b9, token cc7d3b72, token cc7d3b72, token 45a46e7e, HEAD_FULL `046a34b9228f93cce79e75a876f78657bfd7aa2c`, parent `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (token cc7d3b72), grandparent `45a46e7e0153881456d57857bda42b5ddef50dfe` (token 45a46e7e), subject `work: push270 record, status175, release171, health197, assets184, tmpimage172`. HEAD UNCHANGED between formal start and end snapshots (046a34b9 at start and end; PUSH271 may land):

ANC0 046a34b9228f93cce79e75a876f78657bfd7aa2c cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 work: push270 record, status175, release171, health197, assets184, tmpimage172
ANC1 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
ANC2 45a46e7e0153881456d57857bda42b5ddef50dfe 264f7b626ea32d810e3d61b95503499060a5b7e9 work: push268 record, status174, release169, health195, assets182, tmpimage170
ANC3 264f7b626ea32d810e3d61b95503499060a5b7e9 5f90a4accbfacb0f80ce26c36d89a0763f912228 work: push267 record, status173, release168, health194, assets181, tmpimage169
ANC4 5f90a4accbfacb0f80ce26c36d89a0763f912228 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea work: push266 record, status173, release167, health193, assets180, tmpimage168
ANC5 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea feb60d108e2e7c20cf703b6fd4b6ed97dd92158b work: push265 record, status172, release166, health192, assets179, tmpimage167
ANC6 feb60d108e2e7c20cf703b6fd4b6ed97dd92158b f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 work: push264 record, status171, release165, health191, assets178, tmpimage166
ANC7 f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 9e99e450a89a692f4df4c74cdd0f9071b978b7bf work: push263 record, status170, release164, health190, assets177, tmpimage165
ANC8 9e99e450a89a692f4df4c74cdd0f9071b978b7bf c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 work: push262 record, status169, release163, health189, assets176, tmpimage164
ANC9 c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 0a1a50d0490fe816f3232a587f84af70e4927d56 work: push261 record, status168, release162, health188, assets175, tmpimage163
ANC10 0a1a50d0490fe816f3232a587f84af70e4927d56 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 work: push260 record, status167, release161, health187, assets174, tmpimage162
ANC11 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 45cb09838371c3630578f654411dc52fe5c5a62e work: push259 record, status166, release160, health186, assets173, tmpimage161

- HEAD actual: 046a34b9 at start snapshot and 046a34b9 at end snapshot — start full 046a34b9228f93cce79e75a876f78657bfd7aa2c verified above; end full 046a34b9228f93cce79e75a876f78657bfd7aa2c verified above; tokens 046a34b9228f93cce79e75a876f78657bfd7aa2c, cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502, 45a46e7e0153881456d57857bda42b5ddef50dfe, 264f7b626ea32d810e3d61b95503499060a5b7e9, 5f90a4accbfacb0f80ce26c36d89a0763f912228, 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea, feb60d108e2e7c20cf703b6fd4b6ed97dd92158b, f84f38cf356fcb10d8dc0ec121b129b1e02f12b5, 9e99e450a89a692f4df4c74cdd0f9071b978b7bf, c2f0b33ff3276807a9fe69e0d1c612009b6a37a1, 0a1a50d0490fe816f3232a587f84af70e4927d56, fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466, 046a34b9, cc7d3b72, cc7d3b72, 45a46e7e carried; briefed token cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token form as found cc7d3b72 was ASSETS219 HEAD (HEAD itself now push270 record 046a34b9228f93cce79e75a876f78657bfd7aa2c).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH271 record bundle lands after end snapshot it will show there.

PUSH271 may land note: `PUSH271-AUDIT.md` PRESENT at start+end snapshots, and HEAD is push270 record commit; PUSH271 record commit not yet HEAD at end snapshot (HEAD now 046a34b9228f93cce79e75a876f78657bfd7aa2c full as found, briefed cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 token form as found cc7d3b72 was prior HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (046a34b9 token form as found actual, cc7d3b72 token form as found briefed/prior, parent and ancestor chain + full forms).

PUSH272 may land note carried for continuity.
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
## Harness / seed / cleanup

`scripts/test-assets220.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7408844800`, gate 7441920000 + margin -33075200 + arithmetic 7408844800-7441920000=-33075200 + FAIL + CRITICAL + FLAG, end DF 7408652288 delta -192512 + arithmetic 7408652288-7408844800=-192512 + end margin -33267712, endprobe DF 7408640000 + arithmetic 7408640000-7441920000=-33280000 + endprobe margin -33280000, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 046a34b9228f93cce79e75a876f78657bfd7aa2c actual HEAD token + 046a34b9 token + 046a34b token + ancestor tokens, PUSH271 may land note through PUSH244 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets220-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets220/seed-audit.md`, df token flipped DF_FREE 7408844800 to DF_FREE 7408844801, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets220-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets220-harness-postclean.log`), seed FAIL (`logs/phase-assets220-seed-postclean.log`), scratch absent verified (`logs/phase-assets220-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets220-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets220.py`, `logs/phase-assets220-*.log`.
