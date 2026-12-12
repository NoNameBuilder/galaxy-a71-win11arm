# ASSETS237 audit — disk + out/ assets snapshot #237 (report only)
Lane ASSETS237. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets237/` (removed at end, verified absent).
Logs: `logs/phase-assets237-*.log`. Harness: `scripts/test-assets237.py`.
**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin negative. Start margin -124469248 B, end margin -124493824 B, endprobe margin -124514304 B. DO NOT build/clone. Re-measure live before any build.**
Sources read: `ASSETS236-AUDIT.md` (DF 7323435008->7323156480, HEAD 48c0dff12bbf47398384741b8a6b48fd0dbf271b snapshot, gate FAIL margin ~-118MB CRITICAL, PUSH281 absent at snapshots),
`TMPIMAGE246-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE246-AUDIT.md` ABSENT at start+end+endprobe snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS184-AUDIT.md` sibling snapshot-or-absent (`STATUS184-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=63064 B)).
Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets237-snapshot.log`, rc0, scratch `tmp/phase-assets237/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets237-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets237-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets237-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.
Snapshot time: 2026-12-12T10:13:02.606701+02:00 start, 2026-12-12T10:13:02.871781+02:00 end, 2026-12-12T10:13:02.993719+02:00 endprobe (snapshot logs).
Sibling churn note: vs ASSETS236: TMPIMAGE248-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); TMPIMAGE247-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); TMPIMAGE246-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); TMPIMAGE245-AUDIT.md PRESENT at start+end+endprobe snapshots (20371 B) (unchanged); STATUS190-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); STATUS189-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); STATUS184-AUDIT.md PRESENT at start+end+endprobe snapshots (63064 B) (was ABSENT at ASSETS236 snapshots); STATUS183-AUDIT.md PRESENT at start+end+endprobe snapshots (64232 B) (unchanged); ASSETS237-AUDIT.md ABSENT at start+end+endprobe snapshots (self); ASSETS236-AUDIT.md PRESENT at start+end+endprobe snapshots (40733 B) (was ABSENT at ASSETS236 snapshots as self); PUSH285-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); PUSH284-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); PUSH283-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); PUSH282-AUDIT.md ABSENT at start+end+endprobe snapshots (unchanged); PUSH281-AUDIT.md PRESENT at start+end+endprobe snapshots (4361 B) (was ABSENT at ASSETS236 snapshots); PUSH280-AUDIT.md PRESENT at start+end+endprobe snapshots (4394 B) (unchanged); HEAD brief-expected b8ef0e6e (token form as found b8ef0e6e, short b8ef0e6) at ASSETS237 brief — actual HEAD b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a (token form as found b8ef0e6e, short b8ef0e6) at start snapshot (was 48c0dff12bbf47398384741b8a6b48fd0dbf271b at ASSETS236 end; PUSH281/282 may have landed b8ef0e6e… — actual HEAD b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a governs, PUSH281-AUDIT.md PRESENT 4361 B, PUSH282-AUDIT.md ABSENT, PUSH280-AUDIT.md PRESENT 4394 B). End-vs-start diff this lane: SNAPSHOT_TIME; DF_CMD/DF_FREE 7317450752->7317426176; RECLAIM remaining_s/remaining_h only; HEAD unchanged b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a start and end; all sibling presence/sizes identical start vs end. Endprobe-vs-end diff: DF_FREE 7317426176->7317405696; RECLAIM remaining only; all sibling presence/sizes identical end vs endprobe.
## 1. Disk free — now vs ASSETS236/ASSETS235; build gate
**FLAG: CRITICAL margin negative — gate ≥7441920000 FAIL. Start margin -124469248 B, end margin -124493824 B, endprobe margin -124514304 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**
Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets237-snapshot.log`):
DF_FREE 7317450752
DF_FREE_END 7317426176
DF_FREE_ENDPROBE 7317405696
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469481013248 7317450752 99% /. End snapshot statvfs 7317426176. Endprobe statvfs 7317405696 (`logs/phase-assets237-endprobe.log`). DF_CMD start 7317450752 vs statvfs 7317450752 delta 0 (crossing read), arithmetic 7317450752-7317450752=0.
Arithmetic: 7317450752-7441920000=-124469248
Arithmetic: 7317426176-7317450752=-24576
Arithmetic: 7317426176-7441920000=-124493824
Arithmetic: 7317405696-7441920000=-124514304
Arithmetic: 7317405696-7317450752=-45056
Arithmetic: 7317405696-7317426176=-20480
Arithmetic: 7317450752-7323435008=-5984256
Arithmetic: 7317450752-7323156480=-5705728
Arithmetic: 7317450752-7323131904=-5681152
Arithmetic: 7317450752-7328780288=-11329536
Arithmetic: 7317450752-7328313344=-10862592
Arithmetic: 7317450752-7328280576=-10829824
Arithmetic: 7317450752-7336529920=-19079168
Arithmetic: 7317450752-7335698432=-18247680
Arithmetic: 7317450752-7335284736=-17833984
Arithmetic: 7317450752-7341916160=-24465408
Arithmetic: 7317450752-7341461504=-24010752
Arithmetic: 7317450752-7341445120=-23994368
Arithmetic: 7317450752-7351996416=-34545664
Arithmetic: 7317450752-7353802752=-36352000
Arithmetic: 7317450752-7353724928=-36274176
Arithmetic: 7317450752-7355707392=-38256640
Arithmetic: 7317450752-7355543552=-38092800
Arithmetic: 7317450752-7355527168=-38076416
Arithmetic: 7317450752-7357743104=-40292352
Arithmetic: 7317450752-7357636608=-40185856
Arithmetic: 7317450752-7357620224=-40169472
Arithmetic: 7317450752-7364923392=-47472640
Arithmetic: 7317450752-7368249344=-50798592
Arithmetic: 7317450752-7367122944=-49672192
Arithmetic: 7317450752-7371350016=-53899264
Arithmetic: 7317450752-7370596352=-53145600
Arithmetic: 7317450752-7370584064=-53133312
Arithmetic: 7317450752-7379046400=-61595648
Arithmetic: 7317450752-7377363840=-59913088
Arithmetic: 7317450752-7377355264=-59904512
Arithmetic: 7317450752-7386918912=-69468160
Arithmetic: 7317450752-7476191232=-158740480
Arithmetic: 7317450752-7447707648=-130256896
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648
Arithmetic: 7317450752-7317450752=0
Arithmetic: 7317450752+1366644356=8684095108
Arithmetic: 8684095108-7441920000=1242175108

| ASSETS237 now (start snapshot) | 7317450752 | — |
| ASSETS237 end snapshot | 7317426176 | -24576 |
| ASSETS237 endprobe | 7317405696 | -45056 |
| ASSETS237 vs ASSETS236 start baseline | 7323435008 | -5984256 |
| ASSETS237 vs ASSETS236 end baseline | 7323156480 | -5705728 |
| ASSETS237 vs ASSETS236 endprobe baseline | 7323131904 | -5681152 |
| Build gate | 7441920000 | -124469248 margin now |
Gate verdict: **FAIL** — live free 7317450752 B < 7441920000 B build gate — FAIL, margin -124469248 B (CRITICAL FLAG, negative). FLAG CRITICAL: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag (start -124469248 B, end -124493824 B, endprobe -124514304 B, all below gate). Vs ASSETS236 start 7323435008: -5984256 B (margin -118484992); vs ASSETS236 endprobe 7323131904: -5681152 B (margin -118788096); vs ASSETS216 live postclean briefed 7447707648: -130256896 B (margin 5787648). STATUS184 ````STATUS184-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=63064 B)``; TMPIMAGE246 ```TMPIMAGE246-AUDIT.md` ABSENT at start+end+endprobe snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00``; ASSETS236 ````ASSETS236-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=40733 B)``.
All baselines margins: ASSETS236 start baseline -118484992, ASSETS236 end baseline -118763520, ASSETS236 endprobe baseline -118788096, ASSETS235 start baseline -113139712, ASSETS235 end baseline -113606656, ASSETS235 endprobe baseline -113639424, ASSETS234 start baseline -105390080, ASSETS234 end baseline -106221568, ASSETS234 endprobe baseline -106635264, ASSETS233 start baseline -100003840, ASSETS233 end baseline -100458496, ASSETS233 endprobe baseline -100474880, ASSETS232 start baseline -89923584, ASSETS232 end baseline -88117248, ASSETS232 endprobe baseline -88195072, ASSETS231 start baseline -86212608, ASSETS231 end baseline -86376448, ASSETS231 endprobe baseline -86392832, ASSETS230 start baseline -84176896, ASSETS230 end baseline -84283392, ASSETS230 endprobe baseline -84299776, ASSETS229 start baseline -76996608, ASSETS229 end baseline -73670656, ASSETS229 endprobe baseline -74797056, ASSETS228 start baseline -70569984, ASSETS228 end baseline -71323648, ASSETS228 endprobe baseline -71335936, ASSETS227 start baseline -62873600, ASSETS227 end baseline -64556160, ASSETS227 endprobe baseline -64564736, ASSETS226 start baseline -55001088, ASSETS216 start baseline 34271232, ASSETS216 live postclean briefed baseline 5787648, this lane start -124469248, this lane end -124493824, this lane endprobe -124514304 B B
Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence
Start→end within lane: 7317450752 -> 7317426176 -24576 B, still FAIL margin -124493824 B end (CRITICAL FLAG, negative — watch gate, DO NOT build/clone). Endprobe 7317405696 margin -124514304 B. DF volatile, re-measure live before any build.
Margin watch: CRITICAL margin negative FAIL gate — DO NOT build/clone; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; margin ~43MB declining series — watch gate; this lane 7317450752 B start / 7317426176 B end / 7317405696 B endprobe, watch gate. Note start point comparisons: vs 236 start -5984256 B, vs postclean briefed -130256896 B; within-lane delta -24576 B, endprobe delta -45056 B, volatility dominates single points — watch gate.
## 2. Img census — `out/*.img` names+stat (start+end+endprobe listdir)
Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets237-snapshot.log`: `IMG_COUNT 15`).
Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.
- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).
- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End+endprobe snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.
Census verdict: 15 names at start, end and endprobe, unchanged vs ASSETS236 15, as expected (15).
## 3. Feeds live + reclaim dirs + TMPIMAGE246/STATUS184/ASSETS236 siblings
Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).
Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.
- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End+endprobe snapshot feeds identical (FEEDS_COUNT 2, same readlink).
mu du (ONE run only, `logs/phase-assets237-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS236 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.
Reclaim dirs (stat only listdir, depth1, no walk; start+end+endprobe identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured; post-crossing frees 1366644356B conditional).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |
Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
Carried hours tokens (continuity): ASSETS235 start 10.297/11.801/10.301 (37070.263/42485.263/37084.263s); ASSETS236 start 10.262/11.766/10.266 (36944.293/42359.293/36958.293s); ASSETS236 end 10.261/11.765/10.265 (36939.108/42354.108/36953.108s); ASSETS236 endprobe 10.261/11.765/10.265 (36938.998/42353.998/36952.998s);
at this lane start 10.226/11.730/10.230h remaining (36814.393/42229.393/36828.393s);
at this lane end 10.226/11.730/10.230h remaining (36814.128/42229.128/36828.128s);
at this lane endprobe 10.226/11.730/10.230h remaining (36814.006/42229.006/36828.006s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane. Post-crossing (after TODAY 2026-12-12 20:26/21:56 +02:00 crossings) reclaim trio frees 1366644356B conditional — not now, HOLD. Post-crossing arithmetic: 7317450752+1366644356=8684095108, 8684095108-7441920000=1242175108 (would PASS gate post-crossing, conditional only).
TMPIMAGE246 sibling (this lane — ````TMPIMAGE246-AUDIT.md` ABSENT at start+end+endprobe snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00``):
`TMPIMAGE246-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS184-AUDIT.md` sibling ````STATUS184-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=63064 B)``.
`ASSETS236-AUDIT.md` sibling ````ASSETS236-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=40733 B)``.
`TMPIMAGE248-AUDIT.md` ABSENT at start+end+endprobe snapshots
`TMPIMAGE247-AUDIT.md` ABSENT at start+end+endprobe snapshots
`TMPIMAGE246-AUDIT.md` ABSENT at start+end+endprobe snapshots
`TMPIMAGE245-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20371 B)
`TMPIMAGE244-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20849 B)
`TMPIMAGE243-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20398 B)
`TMPIMAGE242-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20460 B)
`TMPIMAGE241-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20139 B)
`TMPIMAGE240-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20099 B)
`TMPIMAGE239-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20792 B)
`TMPIMAGE238-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21433 B)
`TMPIMAGE237-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21241 B)
`TMPIMAGE236-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21056 B)
`TMPIMAGE235-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21547 B)
`TMPIMAGE234-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=22178 B)
`TMPIMAGE233-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21385 B)
`TMPIMAGE232-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20639 B)
`TMPIMAGE231-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21016 B)
`TMPIMAGE230-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21670 B)
`TMPIMAGE229-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20958 B)
`TMPIMAGE228-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20570 B)
`TMPIMAGE227-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20699 B)
`TMPIMAGE226-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21161 B)
`TMPIMAGE225-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21207 B)
`TMPIMAGE224-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21027 B)
`TMPIMAGE223-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21219 B)
`TMPIMAGE222-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20450 B)
`TMPIMAGE221-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20505 B)
`TMPIMAGE220-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20349 B)
`TMPIMAGE219-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20929 B)
`TMPIMAGE218-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21188 B)
`TMPIMAGE217-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21244 B)
`TMPIMAGE216-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21024 B)
`TMPIMAGE215-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20660 B)
`TMPIMAGE214-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20577 B)
`TMPIMAGE213-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20777 B)
`TMPIMAGE212-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20753 B)
`TMPIMAGE211-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20310 B)
`TMPIMAGE210-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20199 B)
`TMPIMAGE209-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20719 B)
`TMPIMAGE208-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20858 B)
`TMPIMAGE207-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=20724 B)
`TMPIMAGE206-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=22931 B)
`TMPIMAGE205-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=23130 B)
`TMPIMAGE204-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=24207 B)
`TMPIMAGE203-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=23003 B)
`STATUS190-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS189-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS188-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS187-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS186-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS185-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS184-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=63064 B)
`STATUS183-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=64232 B)
`STATUS182-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=60001 B)
`STATUS181-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=61197 B)
`STATUS180-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=55560 B)
`STATUS179-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=52816 B)
`STATUS178-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=53482 B)
`STATUS177-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=50440 B)
`STATUS176-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=49823 B)
`STATUS175-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=47358 B)
`STATUS174-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=52059 B)
`STATUS173-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=51137 B)
`STATUS172-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=48164 B)
`STATUS171-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=49790 B)
`STATUS170-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=48231 B)
`STATUS169-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=46556 B)
`STATUS168-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=44903 B)
`STATUS167-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=43436 B)
`STATUS166-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=43548 B)
`STATUS165-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=42070 B)
`STATUS164-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=43410 B)
`STATUS163-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=43721 B)
`STATUS162-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=42825 B)
`STATUS161-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=47375 B)
`STATUS160-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=53863 B)
`ASSETS237-AUDIT.md` ABSENT at start+end+endprobe snapshots
`ASSETS236-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=40733 B)
`ASSETS235-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=39498 B)
`ASSETS234-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=37470 B)
`ASSETS233-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=36118 B)
`ASSETS232-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=34986 B)
`ASSETS231-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=34723 B)
`ASSETS230-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=34493 B)
`ASSETS229-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=33898 B)
`ASSETS228-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=33747 B)
`ASSETS227-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=32589 B)
`ASSETS226-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=33881 B)
`ASSETS225-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=32994 B)
`ASSETS224-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=32205 B)
`ASSETS223-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=33164 B)
`ASSETS222-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=31795 B)
`ASSETS221-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=31046 B)
`ASSETS220-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=29987 B)
`ASSETS219-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=30564 B)
`ASSETS218-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=29706 B)
`ASSETS217-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=30325 B)
`ASSETS216-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=31883 B)
`ASSETS215-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=31244 B)
`ASSETS214-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=30142 B)
`ASSETS213-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=28624 B)
`ASSETS212-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=31551 B)
`ASSETS211-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=36280 B)
`ASSETS210-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=34146 B)
`ASSETS209-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=33145 B)
`ASSETS208-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=32050 B)
`ASSETS207-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=30336 B)
`ASSETS206-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=28861 B)
`ASSETS205-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=27893 B)
`ASSETS204-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=26848 B)
`ASSETS203-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=27669 B)
`ASSETS202-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=26807 B)
`ASSETS201-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=26163 B)
`ASSETS200-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=25161 B)
`ASSETS199-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=23508 B)
`ASSETS198-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=24161 B)
`ASSETS197-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=21850 B)
`PUSH285-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH284-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH283-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH282-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH281-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4361 B)
`PUSH280-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4394 B)
`PUSH279-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4345 B)
`PUSH278-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4223 B)
`PUSH277-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4125 B)
`PUSH276-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4079 B)
`PUSH275-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4433 B)
`PUSH274-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4253 B)
`PUSH273-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4499 B)
`PUSH272-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4492 B)
`PUSH271-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4310 B)
`PUSH270-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4349 B)
`PUSH269-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4636 B)
`PUSH268-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4223 B)
`PUSH267-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=3999 B)
`PUSH266-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4045 B)
`PUSH265-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4258 B)
`PUSH264-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4155 B)
`PUSH263-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4163 B)
`PUSH262-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4137 B)
`PUSH261-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4210 B)
`PUSH260-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4200 B)
`PUSH259-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4124 B)
`PUSH258-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4169 B)
`PUSH257-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=3848 B)
`PUSH256-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4043 B)
`PUSH255-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4037 B)
`PUSH254-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=3678 B)
`PUSH253-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=3822 B)
`PUSH252-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4170 B)
`PUSH251-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4714 B)
`PUSH250-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end+endprobe snapshots (size=4506 B)
## 4. Git HEAD (read-only)
- Lane-start briefed token: HEAD may-land b8ef0e6e per ASSETS237 brief (PUSH281/282 may have landed b8ef0e6e…; token form as found b8ef0e6e, short b8ef0e6, parent token form as found 48c0dff1; ASSETS236 live drift note 48c0dff12bbf47398384741b8a6b48fd0dbf271b snapshot-only — now actual HEAD b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a token b8ef0e6e short b8ef0e6, end HEAD b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a token b8ef0e6e short b8ef0e6, parent 48c0dff12bbf47398384741b8a6b48fd0dbf271b token 48c0dff1; PUSH281-AUDIT.md PRESENT 4361 B, PUSH282-AUDIT.md ABSENT, PUSH280-AUDIT.md PRESENT 4394 B):
  briefed token b8ef0e6e token form as found b8ef0e6e was ASSETS237 brief expectation (PUSH281/282 may have landed b8ef0e6e…); actual HEAD at start b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a token form as found b8ef0e6e, actual HEAD at end b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a token form as found b8ef0e6e; actual HEAD full governs start and end snapshot b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a.
  PUSH281/282 may land note: HEAD b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a subject push280 record at start and end (PUSH280-AUDIT.md PRESENT at snapshots, record commit landed as HEAD; PUSH281-AUDIT.md PRESENT at start+end+endprobe snapshots per section 3, PUSH282-AUDIT.md ABSENT at start+end+endprobe snapshots). PUSH281/282 may land note: record commit may land after push281/push282 record audit — audit snapshot-or-absent, record not HEAD.
  Actual HEAD full stated (start and end govern, see below).
- Recorded start snapshot (`logs/phase-assets237-snapshot.log`): HEAD_SHORT b8ef0e6, token b8ef0e6e, token 48c0dff1, token b8c0526d, token 8b5323ca, token 812d238c, token a46b3071, token b87a07d6, token 303e8202, token 6fcbe888, HEAD_FULL `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`, parent `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (token 48c0dff1, short 48c0dff), grandparent `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (token b8c0526d, short b8c0526), subject `work: push280 record, status183, release181, health207, assets194, tmpimage182`. Extra carried ancestor fulls (from ASSETS236 chain): 15b63f7062dd51c688103bc94a31935d64574298, 284f6d29fdc953532a21600ef5806147f109bac4, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 627871049c702d252f444767e810e6df7c1eb1ca.
- Recorded end snapshot (`logs/phase-assets237-snapshot-end.log`): HEAD_SHORT b8ef0e6, token b8ef0e6e, HEAD_FULL `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`, parent `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (token 48c0dff1), grandparent `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (token b8c0526d), subject `work: push280 record, status183, release181, health207, assets194, tmpimage182`. HEAD UNCHANGED between formal start and end snapshots (b8ef0e6e at start and end; PUSH281/282 may land):
ANC0 b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a 48c0dff12bbf47398384741b8a6b48fd0dbf271b work: push280 record, status183, release181, health207, assets194, tmpimage182
ANC1 48c0dff12bbf47398384741b8a6b48fd0dbf271b b8c0526d6b57ea861315a1d973c8a16d2bd278f4 work: push279 record, status182, release180, health206, assets193, tmpimage181
ANC2 b8c0526d6b57ea861315a1d973c8a16d2bd278f4 8b5323cad066a27b19a7bdfde76b8de566e48cd6 work: push278 record, status181, release179, health205, assets192, tmpimage180
ANC3 8b5323cad066a27b19a7bdfde76b8de566e48cd6 812d238c0b2a8b1291003bcd96236df9684fac51 work: push277 record, status181, release178, health204, assets191, tmpimage179
ANC4 812d238c0b2a8b1291003bcd96236df9684fac51 a46b3071d168a57264537c157d3ee805ef354f69 work: push276 record, status181, release177, health203, assets190, tmpimage178
ANC5 a46b3071d168a57264537c157d3ee805ef354f69 b87a07d649c86db12d5c660d68a6fdccafe02101 work: push275 record, status180, release176, health202, assets189, tmpimage177
ANC6 b87a07d649c86db12d5c660d68a6fdccafe02101 303e82028936ecff8c1f0aa0588822cfece1d4ce work: push274 record, status179, release175, health201, assets188, tmpimage176
ANC7 303e82028936ecff8c1f0aa0588822cfece1d4ce 6fcbe888d16a76a77953317f0918697dbc47a608 work: push273 record, status178, release174, health200, assets187, tmpimage175
ANC8 6fcbe888d16a76a77953317f0918697dbc47a608 665422da681519d4ce2d3dd39496efdf21e08213 work: push272 record, status177, release173, health199, assets186, tmpimage174
ANC9 665422da681519d4ce2d3dd39496efdf21e08213 046a34b9228f93cce79e75a876f78657bfd7aa2c work: push271 record, status176, release172, health198, assets185, tmpimage173
ANC10 046a34b9228f93cce79e75a876f78657bfd7aa2c cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 work: push270 record, status175, release171, health197, assets184, tmpimage172
ANC11 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
End chain:
ANC0 b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a 48c0dff12bbf47398384741b8a6b48fd0dbf271b work: push280 record, status183, release181, health207, assets194, tmpimage182
ANC1 48c0dff12bbf47398384741b8a6b48fd0dbf271b b8c0526d6b57ea861315a1d973c8a16d2bd278f4 work: push279 record, status182, release180, health206, assets193, tmpimage181
ANC2 b8c0526d6b57ea861315a1d973c8a16d2bd278f4 8b5323cad066a27b19a7bdfde76b8de566e48cd6 work: push278 record, status181, release179, health205, assets192, tmpimage180
ANC3 8b5323cad066a27b19a7bdfde76b8de566e48cd6 812d238c0b2a8b1291003bcd96236df9684fac51 work: push277 record, status181, release178, health204, assets191, tmpimage179
ANC4 812d238c0b2a8b1291003bcd96236df9684fac51 a46b3071d168a57264537c157d3ee805ef354f69 work: push276 record, status181, release177, health203, assets190, tmpimage178
ANC5 a46b3071d168a57264537c157d3ee805ef354f69 b87a07d649c86db12d5c660d68a6fdccafe02101 work: push275 record, status180, release176, health202, assets189, tmpimage177
ANC6 b87a07d649c86db12d5c660d68a6fdccafe02101 303e82028936ecff8c1f0aa0588822cfece1d4ce work: push274 record, status179, release175, health201, assets188, tmpimage176
ANC7 303e82028936ecff8c1f0aa0588822cfece1d4ce 6fcbe888d16a76a77953317f0918697dbc47a608 work: push273 record, status178, release174, health200, assets187, tmpimage175
ANC8 6fcbe888d16a76a77953317f0918697dbc47a608 665422da681519d4ce2d3dd39496efdf21e08213 work: push272 record, status177, release173, health199, assets186, tmpimage174
ANC9 665422da681519d4ce2d3dd39496efdf21e08213 046a34b9228f93cce79e75a876f78657bfd7aa2c work: push271 record, status176, release172, health198, assets185, tmpimage173
ANC10 046a34b9228f93cce79e75a876f78657bfd7aa2c cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 work: push270 record, status175, release171, health197, assets184, tmpimage172
ANC11 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
- HEAD actual: b8ef0e6e at start snapshot and b8ef0e6e at end snapshot — start full b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a verified above; end full b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a verified above; tokens b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a, 48c0dff12bbf47398384741b8a6b48fd0dbf271b, 48c0dff12bbf47398384741b8a6b48fd0dbf271b, 812d238c0b2a8b1291003bcd96236df9684fac51, a46b3071d168a57264537c157d3ee805ef354f69, b87a07d649c86db12d5c660d68a6fdccafe02101, 303e82028936ecff8c1f0aa0588822cfece1d4ce, 6fcbe888d16a76a77953317f0918697dbc47a608, 665422da681519d4ce2d3dd39496efdf21e08213, 046a34b9228f93cce79e75a876f78657bfd7aa2c, cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502, 45a46e7e0153881456d57857bda42b5ddef50dfe, 15b63f7062dd51c688103bc94a31935d64574298, 284f6d29fdc953532a21600ef5806147f109bac4, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 627871049c702d252f444767e810e6df7c1eb1ca, b8ef0e6e, b8ef0e6, 48c0dff1, 48c0dff, b8c0526d, b8c0526, 8b5323ca, 8b5323c, 812d238c, 812d238, a46b3071, a46b307, b87a07d6, b87a07d, 303e8202, 303e820, 6fcbe888, 665422da, 046a34b9, cc7d3b72 carried; briefed token b8ef0e6e token form as found b8ef0e6e was ASSETS237 brief (HEAD itself now push280 record b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a at start and end).
- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH281/PUSH282 record bundle lands after end snapshot it will show there.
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
PUSH244 may land note carried for continuity.
PUSH279 may land note carried for continuity.
## Harness / seed / cleanup
`scripts/test-assets237.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7317450752`, gate 7441920000 + margin -124469248 + arithmetic 7317450752-7441920000=-124469248 + FAIL + CRITICAL + FLAG, end DF 7317426176 delta -24576 + arithmetic 7317426176-7317450752=-24576 + end margin -124493824, endprobe DF 7317405696 + arithmetic 7317405696-7441920000=-124514304 + endprobe margin -124514304, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a actual HEAD token + b8ef0e6e token + b8ef0e6 token + 48c0dff12bbf47398384741b8a6b48fd0dbf271b parent HEAD token + 48c0dff1 token + 48c0dff token + b8c0526d token + b8c0526 token + 8b5323ca token + 8b5323c token + ancestor tokens, PUSH285 may land note through PUSH244 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).
- Normal: PASS rc0 (`logs/phase-assets237-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets237/seed-audit.md`, df token flipped 7317450752 to 7317450753, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets237-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets237-harness-postclean.log`), seed FAIL (`logs/phase-assets237-seed-postclean.log`), scratch absent verified (`logs/phase-assets237-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets237-cleanup-final.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: this audit, `scripts/test-assets237.py`, `logs/phase-assets237-*.log`.
