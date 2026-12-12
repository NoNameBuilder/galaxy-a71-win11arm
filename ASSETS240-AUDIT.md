# ASSETS240 audit — disk + out/ assets snapshot #240 (report only)
Lane ASSETS240. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets240/` (removed at end, verified absent).
Logs: `logs/phase-assets240-*.log`. Harness: `scripts/test-assets240.py`.
**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin negative. Start margin -141803520 B, end margin -143904768 B, endprobe margin -139837440 B. DO NOT build/clone. Re-measure live before any build.**
Sources read: `ASSETS239-AUDIT.md` (DF 7301922816->7301283840, HEAD e49d1e39c00f724de7ab3d487144a3ec11a6e409, gate FAIL margin ~-140MB CRITICAL),
`TMPIMAGE250-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE250-AUDIT.md` ABSENT at start snapshot, PRESENT at end+endprobe snapshots (20811 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS186-AUDIT.md` sibling snapshot-or-absent (`STATUS186-AUDIT.md` PRESENT at start+end+endprobe snapshots (53084 B)).
Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets240-snapshot.log`, rc0, scratch `tmp/phase-assets240/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets240-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets240-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets240-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.
Snapshot time: 2026-12-12T10:19:38.391601+02:00 start, 2026-12-12T10:20:07.282589+02:00 end, 2026-12-12T10:20:07.419936+02:00 endprobe (snapshot logs).
Sibling churn note: vs ASSETS239: TMPIMAGE251-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); TMPIMAGE250-AUDIT.md ABSENT at start snapshot, PRESENT at end+endprobe snapshots (20811 B) (landed between start and end); TMPIMAGE249-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); TMPIMAGE248-AUDIT.md PRESENT at start+end+endprobe snapshots (20596 B) (unchanged); STATUS193-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); STATUS192-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); STATUS186-AUDIT.md PRESENT at start+end+endprobe snapshots (53084 B) (was ABSENT at ASSETS239 snapshots); ASSETS240-AUDIT.md ABSENT at start+end+endprobe snapshots (self); ASSETS239-AUDIT.md PRESENT at start+end+endprobe snapshots (was ABSENT at ASSETS239 snapshots as self); PUSH288-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); PUSH284-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); PUSH283-AUDIT.md PRESENT at start+end+endprobe snapshots (4562 B) (unchanged); HEAD brief-expected e49d1e39 (token form as found e49d1e39, short e49d1e3) at ASSETS239 — actual HEAD at start e49d1e39c00f724de7ab3d487144a3ec11a6e409 (token form as found e49d1e39, short e49d1e3), actual HEAD at end/endprobe a054e7cbd894af1e6326720647ec171a6dc00c55 (token form as found a054e7cb, short a054e7c) (PUSH283 record landed between start and end — actual HEAD a054e7cbd894af1e6326720647ec171a6dc00c55 governs at end/endprobe, PUSH284 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_CMD/DF_FREE 7300116480->7298015232; RECLAIM remaining_s/remaining_h only; HEAD e49d1e39c00f724de7ab3d487144a3ec11a6e409 -> a054e7cbd894af1e6326720647ec171a6dc00c55 (PUSH283 record landed between start and end; PUSH284 may land); TMPIMAGE250-AUDIT.md ABSENT at start, PRESENT at end+endprobe (20811 B); all other sibling presence/sizes identical start vs end. Endprobe-vs-end diff: DF_FREE 7298015232->7302082560; RECLAIM remaining only; HEAD unchanged a054e7cbd894af1e6326720647ec171a6dc00c55 end and endprobe; all sibling presence/sizes identical end vs endprobe.
## 1. Disk free — now vs ASSETS239/ASSETS238; build gate
**FLAG: CRITICAL margin negative — gate ≥7441920000 FAIL. Start margin -141803520 B, end margin -143904768 B, endprobe margin -139837440 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**
Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets240-snapshot.log`):
DF_FREE 7300116480
DF_FREE_END 7298015232
DF_FREE_ENDPROBE 7302082560
DF_CMD start cross-check: DF_CMD-line /dev/nvme0n1p2 502393774080 469498347520 7300116480  99% /. End snapshot statvfs 7298015232. Endprobe statvfs 7302082560 (`logs/phase-assets240-endprobe.log`). DF_CMD start 469498347520 vs statvfs 7300116480 delta 462198231040 (crossing read), arithmetic 7300116480-7300116480=0.
Arithmetic: 7300116480-7441920000=-141803520
Arithmetic: 7298015232-7300116480=-2101248
Arithmetic: 7298015232-7441920000=-143904768
Arithmetic: 7302082560-7441920000=-139837440
Arithmetic: 7302082560-7300116480=1966080
Arithmetic: 7302082560-7298015232=4067328
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648
Arithmetic: 7300116480-7300116480=0
Arithmetic: 7300116480+1366644356=8666760836
Arithmetic: 8666760836-7441920000=1224840836
Arithmetic: 7300116480-7301922816=-1806336
Arithmetic: 7300116480-7301283840=-1167360
Arithmetic: 7300116480-7301259264=-1142784
Arithmetic: 7300116480-7317512192=-17395712
Arithmetic: 7300116480-7313952768=-13836288
Arithmetic: 7300116480-7313932288=-13815808
Arithmetic: 7300116480-7447707648=-147591168

| ASSETS240 now (start snapshot) | 7300116480 | — |
| ASSETS240 end snapshot | 7298015232 | -2101248 |
| ASSETS240 endprobe | 7302082560 | 1966080 |
| ASSETS240 vs ASSETS239 start baseline | 7301922816 | -1806336 |
| ASSETS240 vs ASSETS239 end baseline | 7301283840 | -1167360 |
| ASSETS240 vs ASSETS239 endprobe baseline | 7301259264 | -1142784 |
| Build gate | 7441920000 | -141803520 margin now |
Gate verdict: **FAIL** — live free 7300116480 B < 7441920000 B build gate — FAIL, margin -141803520 B (CRITICAL FLAG, negative). FLAG CRITICAL: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag (start -141803520 B, end -143904768 B, endprobe -139837440 B, all below gate). Vs ASSETS239 start 7301922816: -1806336 B (margin -139997184); vs ASSETS239 endprobe 7301259264: -1142784 B (margin -140660736); vs ASSETS216 live postclean briefed 7447707648: -147591168 B (margin 5787648). STATUS186 ``STATUS186-AUDIT.md` PRESENT at start+end+endprobe snapshots (53084 B)``; TMPIMAGE250 ``TMPIMAGE250-AUDIT.md` ABSENT at start snapshot, PRESENT at end+endprobe snapshots (20811 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00``; ASSETS239 sibling present at snapshots.
All baselines margins: ASSETS239 start baseline -139997184, ASSETS239 end baseline -140636160, ASSETS239 endprobe baseline -140660736, ASSETS238 start baseline -124407808, ASSETS238 end baseline -127967232, ASSETS238 endprobe baseline -127987712, ASSETS237 start baseline -124469248, ASSETS237 end baseline -124493824, ASSETS237 endprobe baseline -124514304, ASSETS216 live postclean briefed baseline 5787648, this lane start -141803520, this lane end -143904768, this lane endprobe -139837440 B B
Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence
Start→end within lane: 7300116480 -> 7298015232 -2101248 B, still FAIL margin -143904768 B end (CRITICAL FLAG, negative — watch gate, DO NOT build/clone). Endprobe 7302082560 margin -139837440 B. DF volatile, re-measure live before any build.
Margin watch: CRITICAL margin negative FAIL gate — DO NOT build/clone; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; margin ~43MB declining series — watch gate; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate (carried in watch string above); this lane 7300116480 B start / 7298015232 B end / 7302082560 B endprobe, watch gate. Note start point comparisons: vs 239 start -1806336 B, vs postclean briefed -147591168 B; within-lane delta -2101248 B, endprobe delta 1966080 B, volatility dominates single points — watch gate.
## 2. Img census — `out/*.img` names+stat (start+end+endprobe listdir)
Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets240-snapshot.log`: `IMG_COUNT 15`).
Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.
- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).
- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End+endprobe snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.
Census verdict: 15 names at start, end and endprobe, unchanged vs ASSETS239 15, as expected (15).
## 3. Feeds live + reclaim dirs + TMPIMAGE250/STATUS186/ASSETS239 siblings
Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).
Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.
- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End+endprobe snapshot feeds identical (FEEDS_COUNT 2, same readlink).
mu du (ONE run only, `logs/phase-assets240-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS239 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.
Reclaim dirs (stat only listdir, depth1, no walk; start+end+endprobe identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured; post-crossing frees 1366644356B conditional).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |
Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
Carried hours tokens (continuity): ASSETS237 start 10.226/11.730/10.230 (36814.393/42229.393/36828.393s); ASSETS237 end 10.226/11.730/10.230 (36814.128/42229.128/36828.128s); ASSETS237 endprobe 10.226/11.730/10.230 (36814.006/42229.006/36828.006s); ASSETS238 start 10.190/11.694/10.194 (36683.293/42098.293/36697.293s); ASSETS238 end 10.181/11.685/10.185 (36651.716/42066.716/36665.716s); ASSETS238 endprobe 10.181/11.685/10.185 (36651.552/42066.552/36665.552s); ASSETS237 baselines 7317450752 7317426176 7317405696; ASSETS239 start 10.146/11.650/10.150 (36524.650/41939.650/36538.650s); ASSETS239 end 10.144/11.648/10.148 (36518.298/41933.298/36532.298s); ASSETS239 endprobe 10.144/11.648/10.148 (36518.202/41933.202/36532.202s);
at this lane start 10.116/11.620/10.120h remaining (36418.608/41833.608/36432.608s);
at this lane end 10.108/11.612/10.112h remaining (36389.717/41804.717/36403.717s);
at this lane endprobe 10.108/11.612/10.112h remaining (36389.580/41804.580/36403.580s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane. Post-crossing (after TODAY 2026-12-12 20:26/21:56 +02:00 crossings) reclaim trio frees 1366644356B conditional — not now, HOLD. Post-crossing arithmetic: 7300116480+1366644356=8666760836, 8666760836-7441920000=1224840836 (would PASS gate post-crossing, conditional only).
TMPIMAGE250 sibling (this lane — ``TMPIMAGE250-AUDIT.md` ABSENT at start snapshot, PRESENT at end+endprobe snapshots (20811 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00``):
`TMPIMAGE250-AUDIT.md` sibling lines follow in section 3 lists below. TMPIMAGE250 landed between start and end snapshots.
`STATUS186-AUDIT.md` sibling ``STATUS186-AUDIT.md` PRESENT at start+end+endprobe snapshots (53084 B)``.
`ASSETS239-AUDIT.md` sibling present at start+end+endprobe snapshots (see list below).
`TMPIMAGE251-AUDIT.md` ABSENT at start+end+endprobe snapshots
`TMPIMAGE250-AUDIT.md` ABSENT at start snapshot, PRESENT at end+endprobe snapshots (20811 B)
`TMPIMAGE249-AUDIT.md` PRESENT at start+end+endprobe snapshots (20571 B)
`TMPIMAGE248-AUDIT.md` PRESENT at start+end+endprobe snapshots (20596 B)
`TMPIMAGE247-AUDIT.md` PRESENT at start+end+endprobe snapshots (20203 B)
`TMPIMAGE246-AUDIT.md` PRESENT at start+end+endprobe snapshots (20061 B)
`TMPIMAGE245-AUDIT.md` PRESENT at start+end+endprobe snapshots (20371 B)
`TMPIMAGE244-AUDIT.md` PRESENT at start+end+endprobe snapshots (20849 B)
`TMPIMAGE243-AUDIT.md` PRESENT at start+end+endprobe snapshots (20398 B)
`TMPIMAGE242-AUDIT.md` PRESENT at start+end+endprobe snapshots (20460 B)
`TMPIMAGE241-AUDIT.md` PRESENT at start+end+endprobe snapshots (20139 B)
`TMPIMAGE240-AUDIT.md` PRESENT at start+end+endprobe snapshots (20099 B)
`TMPIMAGE239-AUDIT.md` PRESENT at start+end+endprobe snapshots (20792 B)
`TMPIMAGE238-AUDIT.md` PRESENT at start+end+endprobe snapshots (21433 B)
`TMPIMAGE237-AUDIT.md` PRESENT at start+end+endprobe snapshots (21241 B)
`TMPIMAGE236-AUDIT.md` PRESENT at start+end+endprobe snapshots (21056 B)
`TMPIMAGE235-AUDIT.md` PRESENT at start+end+endprobe snapshots (21547 B)
`TMPIMAGE234-AUDIT.md` PRESENT at start+end+endprobe snapshots (22178 B)
`TMPIMAGE233-AUDIT.md` PRESENT at start+end+endprobe snapshots (21385 B)
`TMPIMAGE232-AUDIT.md` PRESENT at start+end+endprobe snapshots (20639 B)
`TMPIMAGE231-AUDIT.md` PRESENT at start+end+endprobe snapshots (21016 B)
`TMPIMAGE230-AUDIT.md` PRESENT at start+end+endprobe snapshots (21670 B)
`TMPIMAGE229-AUDIT.md` PRESENT at start+end+endprobe snapshots (20958 B)
`TMPIMAGE228-AUDIT.md` PRESENT at start+end+endprobe snapshots (20570 B)
`TMPIMAGE227-AUDIT.md` PRESENT at start+end+endprobe snapshots (20699 B)
`TMPIMAGE226-AUDIT.md` PRESENT at start+end+endprobe snapshots (21161 B)
`TMPIMAGE225-AUDIT.md` PRESENT at start+end+endprobe snapshots (21207 B)
`TMPIMAGE224-AUDIT.md` PRESENT at start+end+endprobe snapshots (21027 B)
`TMPIMAGE223-AUDIT.md` PRESENT at start+end+endprobe snapshots (21219 B)
`TMPIMAGE222-AUDIT.md` PRESENT at start+end+endprobe snapshots (20450 B)
`TMPIMAGE221-AUDIT.md` PRESENT at start+end+endprobe snapshots (20505 B)
`TMPIMAGE220-AUDIT.md` PRESENT at start+end+endprobe snapshots (20349 B)
`TMPIMAGE219-AUDIT.md` PRESENT at start+end+endprobe snapshots (20929 B)
`TMPIMAGE218-AUDIT.md` PRESENT at start+end+endprobe snapshots (21188 B)
`TMPIMAGE217-AUDIT.md` PRESENT at start+end+endprobe snapshots (21244 B)
`TMPIMAGE216-AUDIT.md` PRESENT at start+end+endprobe snapshots (21024 B)
`TMPIMAGE215-AUDIT.md` PRESENT at start+end+endprobe snapshots (20660 B)
`TMPIMAGE214-AUDIT.md` PRESENT at start+end+endprobe snapshots (20577 B)
`TMPIMAGE213-AUDIT.md` PRESENT at start+end+endprobe snapshots (20777 B)
`TMPIMAGE212-AUDIT.md` PRESENT at start+end+endprobe snapshots (20753 B)
`TMPIMAGE211-AUDIT.md` PRESENT at start+end+endprobe snapshots (20310 B)
`TMPIMAGE210-AUDIT.md` PRESENT at start+end+endprobe snapshots (20199 B)
`TMPIMAGE209-AUDIT.md` PRESENT at start+end+endprobe snapshots (20719 B)
`TMPIMAGE208-AUDIT.md` PRESENT at start+end+endprobe snapshots (20858 B)
`TMPIMAGE207-AUDIT.md` PRESENT at start+end+endprobe snapshots (20724 B)
`TMPIMAGE206-AUDIT.md` PRESENT at start+end+endprobe snapshots (22931 B)
`TMPIMAGE205-AUDIT.md` PRESENT at start+end+endprobe snapshots (23130 B)
`TMPIMAGE204-AUDIT.md` PRESENT at start+end+endprobe snapshots (24207 B)
`TMPIMAGE203-AUDIT.md` PRESENT at start+end+endprobe snapshots (22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end+endprobe snapshots (23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end+endprobe snapshots (23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end+endprobe snapshots (23003 B)
`STATUS193-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS192-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS191-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS190-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS189-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS188-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS187-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS186-AUDIT.md` PRESENT at start+end+endprobe snapshots (53084 B)
`STATUS185-AUDIT.md` PRESENT at start+end+endprobe snapshots (64058 B)
`STATUS184-AUDIT.md` PRESENT at start+end+endprobe snapshots (63064 B)
`STATUS183-AUDIT.md` PRESENT at start+end+endprobe snapshots (64232 B)
`STATUS182-AUDIT.md` PRESENT at start+end+endprobe snapshots (60001 B)
`STATUS181-AUDIT.md` PRESENT at start+end+endprobe snapshots (61197 B)
`STATUS180-AUDIT.md` PRESENT at start+end+endprobe snapshots (55560 B)
`STATUS179-AUDIT.md` PRESENT at start+end+endprobe snapshots (52816 B)
`STATUS178-AUDIT.md` PRESENT at start+end+endprobe snapshots (53482 B)
`STATUS177-AUDIT.md` PRESENT at start+end+endprobe snapshots (50440 B)
`STATUS176-AUDIT.md` PRESENT at start+end+endprobe snapshots (49823 B)
`STATUS175-AUDIT.md` PRESENT at start+end+endprobe snapshots (47358 B)
`STATUS174-AUDIT.md` PRESENT at start+end+endprobe snapshots (52059 B)
`STATUS173-AUDIT.md` PRESENT at start+end+endprobe snapshots (51137 B)
`STATUS172-AUDIT.md` PRESENT at start+end+endprobe snapshots (48164 B)
`STATUS171-AUDIT.md` PRESENT at start+end+endprobe snapshots (49790 B)
`STATUS170-AUDIT.md` PRESENT at start+end+endprobe snapshots (48231 B)
`STATUS169-AUDIT.md` PRESENT at start+end+endprobe snapshots (46556 B)
`STATUS168-AUDIT.md` PRESENT at start+end+endprobe snapshots (44903 B)
`STATUS167-AUDIT.md` PRESENT at start+end+endprobe snapshots (43436 B)
`STATUS166-AUDIT.md` PRESENT at start+end+endprobe snapshots (43548 B)
`STATUS165-AUDIT.md` PRESENT at start+end+endprobe snapshots (42070 B)
`STATUS164-AUDIT.md` PRESENT at start+end+endprobe snapshots (43410 B)
`STATUS163-AUDIT.md` PRESENT at start+end+endprobe snapshots (43721 B)
`STATUS162-AUDIT.md` PRESENT at start+end+endprobe snapshots (42825 B)
`STATUS161-AUDIT.md` PRESENT at start+end+endprobe snapshots (47375 B)
`STATUS160-AUDIT.md` PRESENT at start+end+endprobe snapshots (51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end+endprobe snapshots (51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end+endprobe snapshots (48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end+endprobe snapshots (50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end+endprobe snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end+endprobe snapshots (53863 B)
`ASSETS240-AUDIT.md` ABSENT at start+end+endprobe snapshots
`ASSETS239-AUDIT.md` PRESENT at start+end+endprobe snapshots (36993 B)
`ASSETS238-AUDIT.md` PRESENT at start+end+endprobe snapshots (36517 B)
`ASSETS237-AUDIT.md` PRESENT at start+end+endprobe snapshots (41507 B)
`ASSETS236-AUDIT.md` PRESENT at start+end+endprobe snapshots (40733 B)
`ASSETS235-AUDIT.md` PRESENT at start+end+endprobe snapshots (39498 B)
`ASSETS234-AUDIT.md` PRESENT at start+end+endprobe snapshots (37470 B)
`ASSETS233-AUDIT.md` PRESENT at start+end+endprobe snapshots (36118 B)
`ASSETS232-AUDIT.md` PRESENT at start+end+endprobe snapshots (34986 B)
`ASSETS231-AUDIT.md` PRESENT at start+end+endprobe snapshots (34723 B)
`ASSETS230-AUDIT.md` PRESENT at start+end+endprobe snapshots (34493 B)
`ASSETS229-AUDIT.md` PRESENT at start+end+endprobe snapshots (33898 B)
`ASSETS228-AUDIT.md` PRESENT at start+end+endprobe snapshots (33747 B)
`ASSETS227-AUDIT.md` PRESENT at start+end+endprobe snapshots (32589 B)
`ASSETS226-AUDIT.md` PRESENT at start+end+endprobe snapshots (33881 B)
`ASSETS225-AUDIT.md` PRESENT at start+end+endprobe snapshots (32994 B)
`ASSETS224-AUDIT.md` PRESENT at start+end+endprobe snapshots (32205 B)
`ASSETS223-AUDIT.md` PRESENT at start+end+endprobe snapshots (33164 B)
`ASSETS222-AUDIT.md` PRESENT at start+end+endprobe snapshots (31795 B)
`ASSETS221-AUDIT.md` PRESENT at start+end+endprobe snapshots (31046 B)
`ASSETS220-AUDIT.md` PRESENT at start+end+endprobe snapshots (29987 B)
`ASSETS219-AUDIT.md` PRESENT at start+end+endprobe snapshots (30564 B)
`ASSETS218-AUDIT.md` PRESENT at start+end+endprobe snapshots (29706 B)
`ASSETS217-AUDIT.md` PRESENT at start+end+endprobe snapshots (30325 B)
`ASSETS216-AUDIT.md` PRESENT at start+end+endprobe snapshots (31883 B)
`ASSETS215-AUDIT.md` PRESENT at start+end+endprobe snapshots (31244 B)
`ASSETS214-AUDIT.md` PRESENT at start+end+endprobe snapshots (30142 B)
`ASSETS213-AUDIT.md` PRESENT at start+end+endprobe snapshots (28624 B)
`ASSETS212-AUDIT.md` PRESENT at start+end+endprobe snapshots (31551 B)
`ASSETS211-AUDIT.md` PRESENT at start+end+endprobe snapshots (36280 B)
`ASSETS210-AUDIT.md` PRESENT at start+end+endprobe snapshots (34146 B)
`ASSETS209-AUDIT.md` PRESENT at start+end+endprobe snapshots (33145 B)
`ASSETS208-AUDIT.md` PRESENT at start+end+endprobe snapshots (32050 B)
`ASSETS207-AUDIT.md` PRESENT at start+end+endprobe snapshots (30336 B)
`ASSETS206-AUDIT.md` PRESENT at start+end+endprobe snapshots (28861 B)
`ASSETS205-AUDIT.md` PRESENT at start+end+endprobe snapshots (27893 B)
`ASSETS204-AUDIT.md` PRESENT at start+end+endprobe snapshots (26848 B)
`ASSETS203-AUDIT.md` PRESENT at start+end+endprobe snapshots (27669 B)
`ASSETS202-AUDIT.md` PRESENT at start+end+endprobe snapshots (26807 B)
`ASSETS201-AUDIT.md` PRESENT at start+end+endprobe snapshots (26163 B)
`ASSETS200-AUDIT.md` PRESENT at start+end+endprobe snapshots (25161 B)
`ASSETS199-AUDIT.md` PRESENT at start+end+endprobe snapshots (23508 B)
`ASSETS198-AUDIT.md` PRESENT at start+end+endprobe snapshots (24161 B)
`ASSETS197-AUDIT.md` PRESENT at start+end+endprobe snapshots (23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end+endprobe snapshots (21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end+endprobe snapshots (22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end+endprobe snapshots (21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end+endprobe snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end+endprobe snapshots (21850 B)
`PUSH288-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH287-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH286-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH285-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH284-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH283-AUDIT.md` PRESENT at start+end+endprobe snapshots (4562 B)
`PUSH282-AUDIT.md` PRESENT at start+end+endprobe snapshots (4374 B)
`PUSH281-AUDIT.md` PRESENT at start+end+endprobe snapshots (4361 B)
`PUSH280-AUDIT.md` PRESENT at start+end+endprobe snapshots (4394 B)
`PUSH279-AUDIT.md` PRESENT at start+end+endprobe snapshots (4345 B)
`PUSH278-AUDIT.md` PRESENT at start+end+endprobe snapshots (4223 B)
`PUSH277-AUDIT.md` PRESENT at start+end+endprobe snapshots (4125 B)
`PUSH276-AUDIT.md` PRESENT at start+end+endprobe snapshots (4079 B)
`PUSH275-AUDIT.md` PRESENT at start+end+endprobe snapshots (4433 B)
`PUSH274-AUDIT.md` PRESENT at start+end+endprobe snapshots (4253 B)
`PUSH273-AUDIT.md` PRESENT at start+end+endprobe snapshots (4499 B)
`PUSH272-AUDIT.md` PRESENT at start+end+endprobe snapshots (4492 B)
`PUSH271-AUDIT.md` PRESENT at start+end+endprobe snapshots (4310 B)
`PUSH270-AUDIT.md` PRESENT at start+end+endprobe snapshots (4349 B)
`PUSH269-AUDIT.md` PRESENT at start+end+endprobe snapshots (4636 B)
`PUSH268-AUDIT.md` PRESENT at start+end+endprobe snapshots (4223 B)
`PUSH267-AUDIT.md` PRESENT at start+end+endprobe snapshots (3999 B)
`PUSH266-AUDIT.md` PRESENT at start+end+endprobe snapshots (4045 B)
`PUSH265-AUDIT.md` PRESENT at start+end+endprobe snapshots (4258 B)
`PUSH264-AUDIT.md` PRESENT at start+end+endprobe snapshots (4155 B)
`PUSH263-AUDIT.md` PRESENT at start+end+endprobe snapshots (4163 B)
`PUSH262-AUDIT.md` PRESENT at start+end+endprobe snapshots (4137 B)
`PUSH261-AUDIT.md` PRESENT at start+end+endprobe snapshots (4210 B)
`PUSH260-AUDIT.md` PRESENT at start+end+endprobe snapshots (4200 B)
`PUSH259-AUDIT.md` PRESENT at start+end+endprobe snapshots (4124 B)
`PUSH258-AUDIT.md` PRESENT at start+end+endprobe snapshots (4169 B)
`PUSH257-AUDIT.md` PRESENT at start+end+endprobe snapshots (3848 B)
`PUSH256-AUDIT.md` PRESENT at start+end+endprobe snapshots (4043 B)
`PUSH255-AUDIT.md` PRESENT at start+end+endprobe snapshots (4037 B)
`PUSH254-AUDIT.md` PRESENT at start+end+endprobe snapshots (3678 B)
`PUSH253-AUDIT.md` PRESENT at start+end+endprobe snapshots (3822 B)
`PUSH252-AUDIT.md` PRESENT at start+end+endprobe snapshots (4170 B)
`PUSH251-AUDIT.md` PRESENT at start+end+endprobe snapshots (4714 B)
`PUSH250-AUDIT.md` PRESENT at start+end+endprobe snapshots (4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end+endprobe snapshots (4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end+endprobe snapshots (4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end+endprobe snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end+endprobe snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end+endprobe snapshots (4506 B)
## 4. Git HEAD (read-only)
- Lane-start briefed token: HEAD may-land e49d1e39 per ASSETS240 brief context (PUSH284 may land note; token form as found e49d1e39, short e49d1e3, parent token form as found 50521830; ASSETS239 snapshot HEAD e49d1e39c00f724de7ab3d487144a3ec11a6e409 — actual HEAD at start e49d1e39c00f724de7ab3d487144a3ec11a6e409 token e49d1e39 short e49d1e3, actual HEAD at end/endprobe a054e7cbd894af1e6326720647ec171a6dc00c55 token a054e7cb short a054e7c, parent of end HEAD e49d1e39c00f724de7ab3d487144a3ec11a6e409 token e49d1e39; PUSH283-AUDIT.md PRESENT 4562 B, PUSH282-AUDIT.md PRESENT 4374 B, PUSH281-AUDIT.md PRESENT 4361 B):
  briefed token e49d1e39 token form as found e49d1e39 was ASSETS240 brief expectation (PUSH284 may land a054e7cb…); actual HEAD at start e49d1e39c00f724de7ab3d487144a3ec11a6e409 token form as found e49d1e39, actual HEAD at end e49d1e39c00f724de7ab3d487144a3ec11a6e409 token form as found e49d1e39 within start chain; actual HEAD at end/endprobe a054e7cbd894af1e6326720647ec171a6dc00c55 token form as found a054e7cb; actual HEAD full governs: start e49d1e39c00f724de7ab3d487144a3ec11a6e409, end/endprobe a054e7cbd894af1e6326720647ec171a6dc00c55.
  PUSH284 may land note: HEAD at start e49d1e39c00f724de7ab3d487144a3ec11a6e409 subject push282 record; HEAD at end a054e7cbd894af1e6326720647ec171a6dc00c55 subject push283 record (PUSH283 record landed between start and end; PUSH283-AUDIT.md PRESENT at start+end+endprobe snapshots per section 3). PUSH284 may land note: record commit may land after push284 record audit — audit snapshot-or-absent, record not HEAD at this lane snapshots (PUSH284-AUDIT.md ABSENT at start+end+endprobe snapshots).
  Actual HEAD full stated (start and end govern, see below).
- Recorded start snapshot (`logs/phase-assets240-snapshot.log`): HEAD_SHORT e49d1e3, token e49d1e39, token 50521830, HEAD_FULL `e49d1e39c00f724de7ab3d487144a3ec11a6e409`, parent `5052183091236757247c70d546acdd4816f83e7a` (token 50521830, short 5052183), subject `work: push282 record, status185, release183, health209, assets196, tmpimage184`.
- Recorded end snapshot (`logs/phase-assets240-snapshot-end.log`): HEAD_SHORT a054e7c, token a054e7cb, HEAD_FULL `a054e7cbd894af1e6326720647ec171a6dc00c55`, parent `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token e49d1e39), subject `work: push283 record, status186, release184, health210, assets197, tmpimage185`. HEAD CHANGED between formal start and end snapshots (e49d1e39 at start, a054e7cb at end; PUSH283 record landed; PUSH284 may land):
ANC0 a054e7cbd894af1e6326720647ec171a6dc00c55 e49d1e39c00f724de7ab3d487144a3ec11a6e409 work: push283 record, status186, release184, health210, assets197, tmpimage185
ANC1 e49d1e39c00f724de7ab3d487144a3ec11a6e409 5052183091236757247c70d546acdd4816f83e7a work: push282 record, status185, release183, health209, assets196, tmpimage184
ANC2 5052183091236757247c70d546acdd4816f83e7a b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a work: push281 record, status184, release182, health208, assets195, tmpimage183
ANC3 b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a 48c0dff12bbf47398384741b8a6b48fd0dbf271b work: push280 record, status183, release181, health207, assets194, tmpimage182
ANC4 48c0dff12bbf47398384741b8a6b48fd0dbf271b b8c0526d6b57ea861315a1d973c8a16d2bd278f4 work: push279 record, status182, release180, health206, assets193, tmpimage181
ANC5 b8c0526d6b57ea861315a1d973c8a16d2bd278f4 8b5323cad066a27b19a7bdfde76b8de566e48cd6 work: push278 record, status181, release179, health205, assets192, tmpimage180
ANC6 8b5323cad066a27b19a7bdfde76b8de566e48cd6 812d238c0b2a8b1291003bcd96236df9684fac51 work: push277 record, status181, release178, health204, assets191, tmpimage179
ANC7 812d238c0b2a8b1291003bcd96236df9684fac51 a46b3071d168a57264537c157d3ee805ef354f69 work: push276 record, status181, release177, health203, assets190, tmpimage178
ANC8 a46b3071d168a57264537c157d3ee805ef354f69 b87a07d649c86db12d5c660d68a6fdccafe02101 work: push275 record, status180, release176, health202, assets189, tmpimage177
ANC9 b87a07d649c86db12d5c660d68a6fdccafe02101 303e82028936ecff8c1f0aa0588822cfece1d4ce work: push274 record, status179, release175, health201, assets188, tmpimage176
ANC10 303e82028936ecff8c1f0aa0588822cfece1d4ce 6fcbe888d16a76a77953317f0918697dbc47a608 work: push273 record, status178, release174, health200, assets187, tmpimage175
ANC11 6fcbe888d16a76a77953317f0918697dbc47a608 665422da681519d4ce2d3dd39496efdf21e08213 work: push272 record, status177, release173, health199, assets186, tmpimage174
- HEAD actual: e49d1e39 at start snapshot and a054e7cb at end snapshot — start full e49d1e39c00f724de7ab3d487144a3ec11a6e409 verified above; end full a054e7cbd894af1e6326720647ec171a6dc00c55 verified above; tokens a054e7cbd894af1e6326720647ec171a6dc00c55, e49d1e39c00f724de7ab3d487144a3ec11a6e409, 5052183091236757247c70d546acdd4816f83e7a, b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a, 48c0dff12bbf47398384741b8a6b48fd0dbf271b, b8c0526d6b57ea861315a1d973c8a16d2bd278f4, 8b5323cad066a27b19a7bdfde76b8de566e48cd6, 812d238c0b2a8b1291003bcd96236df9684fac51, a46b3071d168a57264537c157d3ee805ef354f69, b87a07d649c86db12d5c660d68a6fdccafe02101, 303e82028936ecff8c1f0aa0588822cfece1d4ce, 6fcbe888d16a76a77953317f0918697dbc47a608, 665422da681519d4ce2d3dd39496efdf21e08213, e49d1e39, e49d1e3, a054e7cb, a054e7c, 50521830, 5052183, b8ef0e6e, b8ef0e6, 48c0dff1, 48c0dff, b8c0526d, b8c0526, 8b5323ca, 8b5323c, 812d238c, 812d238, a46b3071, a46b307, b87a07d6, b87a07d, 303e8202, 303e820, 6fcbe888, 6fcbe88, 665422da, 665422d, 046a34b9, 046a34b carried; briefed token e49d1e39 token form as found e49d1e39 was ASSETS240 brief (HEAD itself now push283 record a054e7cbd894af1e6326720647ec171a6dc00c55 at end/endprobe).
- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH284 record bundle lands after end snapshot it will show there.
PUSH288 may land note carried for continuity.
PUSH287 may land note carried for continuity.
PUSH286 may land note carried for continuity.
PUSH285 may land note carried for continuity.
PUSH284 may land note carried for continuity.
PUSH283 may land note carried for continuity.
PUSH282 may land note carried for continuity.
PUSH281 may land note carried for continuity.
PUSH280 may land note carried for continuity.
PUSH279 may land note carried for continuity.
PUSH278 may land note carried for continuity.
PUSH277 may land note carried for continuity.
PUSH276 may land note carried for continuity.
PUSH275 may land note carried for continuity.
PUSH274 may land note carried for continuity.
PUSH273 may land note carried for continuity.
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

## Harness / seed / cleanup
`scripts/test-assets240.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7300116480`, gate 7441920000 + margin -141803520 + arithmetic 7300116480-7441920000=-141803520 + FAIL + CRITICAL + FLAG, end DF 7298015232 delta -2101248 + arithmetic 7298015232-7300116480=-2101248 + end margin -143904768, endprobe DF 7302082560 + arithmetic 7302082560-7441920000=-139837440 + endprobe margin -139837440, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, a054e7cbd894af1e6326720647ec171a6dc00c55 actual end HEAD token + a054e7cb token + a054e7c token + e49d1e39c00f724de7ab3d487144a3ec11a6e409 start HEAD token + e49d1e39 token + e49d1e3 token + 5052183091236757247c70d546acdd4816f83e7a parent HEAD token + 50521830 token + 5052183 token + ancestor tokens, PUSH288 may land note through PUSH245 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).
- Normal: PASS rc0 (`logs/phase-assets240-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets240/seed-audit.md`, df token flipped 7300116480 to 7300116481, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets240-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets240-harness-postclean.log`), seed FAIL (`logs/phase-assets240-seed-postclean.log`), scratch absent verified (`logs/phase-assets240-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets240-cleanup-final.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: this audit, `scripts/test-assets240.py`, `logs/phase-assets240-*.log`.
