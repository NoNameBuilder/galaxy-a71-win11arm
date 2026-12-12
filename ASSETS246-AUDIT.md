# ASSETS246 audit — disk + out/ assets snapshot #246 (report only)
Lane ASSETS246. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets246/` (removed at end, verified absent).
Logs: `logs/phase-assets246-*.log`. Harness: `scripts/test-assets246.py`.
**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin negative. Start margin -187113472 B, end margin -184119296 B, endprobe margin -184164352 B. DO NOT build/clone. Re-measure live before any build.**
Sources read: `ASSETS245-AUDIT.md` (DF 7256563712->7257931776, HEAD 02b8b911b30f575552769d24127ce2cc0b00c618, gate FAIL margin ~-184MB CRITICAL),
`TMPIMAGE256-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE256-AUDIT.md` PRESENT at start+end+endprobe snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS190-AUDIT.md` sibling snapshot-or-absent (`STATUS190-AUDIT.md` PRESENT at start+end+endprobe snapshots).
Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets246-snapshot.log`, rc0, scratch `tmp/phase-assets246/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets246-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets246-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets246-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.
Snapshot time: 2026-12-12T10:34:06.068844+02:00 start, 2026-12-12T10:34:08.492096+02:00 end, 2026-12-12T10:34:08.557214+02:00 endprobe (snapshot logs).
Sibling churn note: vs ASSETS245: TMPIMAGE256-AUDIT.md PRESENT at start+end+endprobe snapshots (was ABSENT at ASSETS245 snapshots); TMPIMAGE257-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); STATUS190-AUDIT.md PRESENT at start+end+endprobe snapshots (unchanged); STATUS191-AUDIT.md ABSENT at start+end+endprobe snapshots; ASSETS246-AUDIT.md ABSENT at start+end+endprobe snapshots (self); ASSETS245-AUDIT.md PRESENT at start+end+endprobe snapshots (was ABSENT at ASSETS245 snapshots as self); PUSH288-AUDIT.md PRESENT at start+end+endprobe snapshots (was ABSENT at ASSETS245 snapshots); PUSH294-AUDIT.md ABSENT at start+end+endprobe snapshots (new sibling slot); HEAD brief-expected 02b8b911b30f575552769d24127ce2cc0b00c618 per ASSETS245 end snapshot (token form as found 02b8b911, short 02b8b91) — actual HEAD at start+end+endprobe 90108f5aabf8acbd276bb27956e3c9510a58f085 (token form as found 90108f5a, short 90108f5) (PUSH288 record may land — PUSH288 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_CMD/DF_FREE 7254806528->7257800704; RECLAIM remaining_s/remaining_h only; HEAD unchanged 90108f5aabf8acbd276bb27956e3c9510a58f085; all sibling presence/sizes identical start vs end. Endprobe-vs-end diff: DF_FREE 7257800704->7257755648; RECLAIM remaining only; HEAD unchanged 90108f5aabf8acbd276bb27956e3c9510a58f085 end and endprobe; all sibling presence/sizes identical end vs endprobe.
## 1. Disk free — now vs ASSETS245/ASSETS244; build gate
**FLAG: CRITICAL margin negative — gate ≥7441920000 FAIL. Start margin -187113472 B, end margin -184119296 B, endprobe margin -184164352 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**
Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets246-snapshot.log`):
DF_FREE 7254806528
DF_FREE_END 7257800704
DF_FREE_ENDPROBE 7257755648
Arithmetic: 7254806528-7441920000=-187113472
Arithmetic: 7257800704-7254806528=2994176
Arithmetic: 7257800704-7441920000=-184119296
Arithmetic: 7257755648-7441920000=-184164352
Arithmetic: 7257755648-7254806528=2949120
Arithmetic: 7257755648-7257800704=-45056
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648
Arithmetic: 7254806528-7254806528=0
Arithmetic: 7254806528+1366644356=8621450884
Arithmetic: 8621450884-7441920000=1179530884
Arithmetic: 7254806528-7256563712=-1757184
Arithmetic: 7254806528-7257931776=-3125248
Arithmetic: 7254806528-7258640384=-3833856
Arithmetic: 7254806528-7260241920=-5435392
Arithmetic: 7254806528-7263457280=-8650752
Arithmetic: 7254806528-7263440896=-8634368
Arithmetic: 7254806528-7265644544=-10838016
Arithmetic: 7254806528-7265271808=-10465280
Arithmetic: 7254806528-7265251328=-10444800
Arithmetic: 7254806528-7280148480=-25341952
Arithmetic: 7254806528-7279865856=-25059328
Arithmetic: 7254806528-7279849472=-25042944
Arithmetic: 7254806528-7286865920=-32059392
Arithmetic: 7254806528-7286730752=-31924224
Arithmetic: 7254806528-7286706176=-31899648
Arithmetic: 7254806528-7300116480=-45309952
Arithmetic: 7254806528-7298015232=-43208704
Arithmetic: 7254806528-7302082560=-47276032
Arithmetic: 7254806528-7301922816=-47116288
Arithmetic: 7254806528-7301283840=-46477312
Arithmetic: 7254806528-7301259264=-46452736
Arithmetic: 7254806528-7317512192=-62705664
Arithmetic: 7254806528-7313952768=-59146240
Arithmetic: 7254806528-7313932288=-59125760
Arithmetic: 7254806528-7317450752=-62644224
Arithmetic: 7254806528-7317426176=-62619648
Arithmetic: 7254806528-7317405696=-62599168
Arithmetic: 7254806528-7447707648=-192901120
DF_CMD start cross-check: DF_CMD-line /dev/nvme0n1p2 502393774080 469543657472 7254806528  99% /. End snapshot statvfs 7257800704. Endprobe statvfs 7257755648 (`logs/phase-assets246-endprobe.log`). DF_CMD start Used vs statvfs 7254806528 delta crossing read, arithmetic 7254806528-7254806528=0.
| ASSETS246 now (start snapshot) | 7254806528 | — |
| ASSETS246 end snapshot | 7257800704 | 2994176 |
| ASSETS246 endprobe | 7257755648 | 2949120 |
| ASSETS246 vs ASSETS245 start baseline | 7256563712 | -1757184 |
| ASSETS246 vs ASSETS245 end baseline | 7257931776 | -3125248 |
| ASSETS246 vs ASSETS245 endprobe baseline | 7258640384 | -3833856 |
| ASSETS246 vs ASSETS244 start baseline | 7260241920 | -5435392 |
| ASSETS246 vs ASSETS244 end baseline | 7263457280 | -8650752 |
| ASSETS246 vs ASSETS244 endprobe baseline | 7263440896 | -8634368 |
| Build gate | 7441920000 | -187113472 margin now |
Gate verdict: **FAIL** — live free 7254806528 B < 7441920000 B build gate — FAIL, margin -187113472 B (CRITICAL FLAG, negative). FLAG CRITICAL: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag (start -187113472 B, end -184119296 B, endprobe -184164352 B, all below gate). Vs ASSETS245 start 7256563712: -1757184 B (margin -185356288); vs ASSETS245 endprobe 7258640384: -3833856 B (margin -183279616); vs ASSETS216 live postclean briefed 7447707648: -192901120 B (margin 5787648). STATUS190 ``STATUS190-AUDIT.md` PRESENT at start+end+endprobe snapshots``; TMPIMAGE256 ``TMPIMAGE256-AUDIT.md` PRESENT at start+end+endprobe snapshots``; ASSETS245 sibling present at snapshots.
All baselines margins: ASSETS245 start baseline -185356288, ASSETS245 end baseline -183988224, ASSETS245 endprobe baseline -183279616, ASSETS244 start baseline -181678080, ASSETS244 end baseline -178462720, ASSETS244 endprobe baseline -178479104, ASSETS243 start baseline -176275456, ASSETS243 end baseline -176648192, ASSETS243 endprobe baseline -176668672, ASSETS242 start baseline -161771520, ASSETS242 end baseline -162054144, ASSETS242 endprobe baseline -162070528, ASSETS241 start baseline -155054080, ASSETS241 end baseline -155189248, ASSETS241 endprobe baseline -155213824, ASSETS240 start baseline -141803520, ASSETS240 end baseline -143904768, ASSETS240 endprobe baseline -139837440, ASSETS239 start baseline -139997184, ASSETS239 end baseline -140636160, ASSETS239 endprobe baseline -140660736, ASSETS238 start baseline -124407808, ASSETS238 end baseline -127967232, ASSETS238 endprobe baseline -127987712, ASSETS237 start baseline -124469248, ASSETS237 end baseline -124493824, ASSETS237 endprobe baseline -124514304, ASSETS216 live postclean briefed baseline 5787648, this lane start -187113472, this lane end -184119296, this lane endprobe -184164352 B B
Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence
Start→end within lane: 7254806528 -> 7257800704 2994176 B, still FAIL margin -184119296 B end (CRITICAL FLAG, negative — watch gate, DO NOT build/clone). Endprobe 7257755648 margin -184164352 B. DF volatile, re-measure live before any build.
Margin watch: CRITICAL margin negative FAIL gate — DO NOT build/clone; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; margin ~43MB declining series — watch gate; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate (carried in watch string above); this lane 7254806528 B start / 7257800704 B end / 7257755648 B endprobe, watch gate. Note start point comparisons: vs 245 start -1757184 B, vs postclean briefed -192901120 B; within-lane delta 2994176 B, endprobe delta 2949120 B, volatility dominates single points — watch gate.
## 2. Img census — `out/*.img` names+stat (start+end+endprobe listdir)
Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets246-snapshot.log`: `IMG_COUNT 15`).
Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): ['Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img'].
- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end+endprobe snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).
- Full start sizes: Mu-a71-boot-bisect.img 1517568; Mu-a71-boot-memmaprev.img 1564672; Mu-a71-boot-pristine.img 1488896; Mu-a71-boot-r08rev.img 1564672; Mu-a71-boot-r09rev.img 1564672; Mu-a71-boot-r11rev.img 1564672; Mu-a71-boot-seclog.img 1542144; Mu-a71-boot.img 1519616; Mu-a71-boot10.img 1533952; Mu-a71-boot11.img 1564672; Mu-a71-boot12-fd12.img 1564672; Mu-a71-boot12.img 1564672; Mu-a71-boot9.img 1533952; SILICIUM_UEFI-windows.fd 3145728; SILICIUM_UEFI-windows10.fd 3145728; SILICIUM_UEFI-windows11.fd 3145728; SILICIUM_UEFI-windows2.fd 3145728; SILICIUM_UEFI-windows3.fd 3145728; SILICIUM_UEFI-windows4.fd 3145728; SILICIUM_UEFI-windows5.fd 3145728; SILICIUM_UEFI-windows6.fd 3145728; SILICIUM_UEFI-windows7.fd 3145728; SILICIUM_UEFI-windows8.fd 3145728; SILICIUM_UEFI-windows9.fd 3145728; a71-esp-rehearsal.img 805340672; a71-winpe.img 1677721600; driver-manifest.json 122097.
- End+endprobe snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.
Census verdict: 15 names at start, end and endprobe, unchanged vs ASSETS245 15, as expected (15).
## 3. Feeds live + reclaim dirs + TMPIMAGE256/STATUS190/ASSETS245 siblings
Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).
Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.
- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End+endprobe snapshot feeds identical (FEEDS_COUNT 2, same readlink).
mu du (ONE run only, `logs/phase-assets246-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS245 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.
Reclaim dirs (stat only listdir, depth1, no walk; start+end+endprobe identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured; post-crossing frees 1366644356B conditional).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |
Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
Carried hours tokens (continuity): 9.899/11.403/9.902; 9.897/11.402/9.901; 9.929/11.433/9.933; 9.930/11.434/9.934; 9.960/11.464/9.964; 9.962/11.466/9.965; ASSETS245 start 9.899/11.403/9.902 (35634.706/41049.706/35648.706s); ASSETS245 end 9.897/11.402/9.901 (35630.475/41045.475/35644.475s); ASSETS245 endprobe 9.897/11.401/9.901 (35630.325/41045.325/35644.325s);
at this lane start 9.875/11.379/9.879h remaining (35550.931/40965.931/35564.931s);
at this lane end 9.875/11.379/9.878h remaining (35548.508/40963.508/35562.508s);
at this lane endprobe 9.875/11.379/9.878h remaining (35548.443/40963.443/35562.443s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane. Post-crossing (after TODAY 2026-12-12 20:26/21:56 +02:00 crossings) reclaim trio frees 1366644356B conditional — not now, HOLD. Post-crossing arithmetic: 7254806528+1366644356=8621450884, 8621450884-7441920000=1179530884 (would PASS gate post-crossing, conditional only).
TMPIMAGE256 sibling (this lane — ``TMPIMAGE256-AUDIT.md` PRESENT at start+end+endprobe snapshots``, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE256-AUDIT.md` PRESENT at start+end+endprobe snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00 sibling lines follow in section 3 lists below.
`STATUS190-AUDIT.md` sibling ``STATUS190-AUDIT.md` PRESENT at start+end+endprobe snapshots``.
`ASSETS245-AUDIT.md` sibling present at start+end+endprobe snapshots (see list below).
`TMPIMAGE257-AUDIT.md` ABSENT at start+end+endprobe snapshots
`TMPIMAGE256-AUDIT.md` PRESENT at start+end+endprobe snapshots (20888 B)
`TMPIMAGE255-AUDIT.md` PRESENT at start+end+endprobe snapshots (20737 B)
`TMPIMAGE254-AUDIT.md` PRESENT at start+end+endprobe snapshots (20554 B)
`TMPIMAGE253-AUDIT.md` PRESENT at start+end+endprobe snapshots (20496 B)
`TMPIMAGE252-AUDIT.md` PRESENT at start+end+endprobe snapshots (20801 B)
`TMPIMAGE251-AUDIT.md` PRESENT at start+end+endprobe snapshots (20718 B)
`TMPIMAGE250-AUDIT.md` PRESENT at start+end+endprobe snapshots (20811 B)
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
`STATUS196-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS195-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS194-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS193-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS192-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS191-AUDIT.md` ABSENT at start+end+endprobe snapshots
`STATUS190-AUDIT.md` PRESENT at start+end+endprobe snapshots (53133 B)
`STATUS189-AUDIT.md` PRESENT at start+end+endprobe snapshots (53534 B)
`STATUS188-AUDIT.md` PRESENT at start+end+endprobe snapshots (54442 B)
`STATUS187-AUDIT.md` PRESENT at start+end+endprobe snapshots (55583 B)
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
`ASSETS246-AUDIT.md` ABSENT at start+end+endprobe snapshots
`ASSETS245-AUDIT.md` PRESENT at start+end+endprobe snapshots (39765 B)
`ASSETS244-AUDIT.md` PRESENT at start+end+endprobe snapshots (39689 B)
`ASSETS243-AUDIT.md` PRESENT at start+end+endprobe snapshots (38974 B)
`ASSETS242-AUDIT.md` PRESENT at start+end+endprobe snapshots (38183 B)
`ASSETS241-AUDIT.md` PRESENT at start+end+endprobe snapshots (37721 B)
`ASSETS240-AUDIT.md` PRESENT at start+end+endprobe snapshots (37850 B)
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
`PUSH294-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH293-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH292-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH291-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH290-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH289-AUDIT.md` ABSENT at start+end+endprobe snapshots
`PUSH288-AUDIT.md` PRESENT at start+end+endprobe snapshots (4435 B)
`PUSH287-AUDIT.md` PRESENT at start+end+endprobe snapshots (4596 B)
`PUSH286-AUDIT.md` PRESENT at start+end+endprobe snapshots (5091 B)
`PUSH285-AUDIT.md` PRESENT at start+end+endprobe snapshots (4605 B)
`PUSH284-AUDIT.md` PRESENT at start+end+endprobe snapshots (5023 B)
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
- Lane-start briefed token: HEAD actual 02b8b911 per ASSETS245 end snapshot (PUSH288 may land note; token form as found 02b8b911, short 02b8b91, parent token form as found 16845090; ASSETS245 snapshot HEAD end 02b8b911b30f575552769d24127ce2cc0b00c618 — actual HEAD at start+end+endprobe 90108f5aabf8acbd276bb27956e3c9510a58f085 (token form as found 90108f5a, short 90108f5) (PUSH288 record may land — PUSH288 may land note).:
  briefed token 02b8b911 token form as found 02b8b911 was ASSETS246 brief expectation (PUSH288 may land); actual HEAD at start 90108f5aabf8acbd276bb27956e3c9510a58f085 token form as found 90108f5a; actual HEAD at end 90108f5aabf8acbd276bb27956e3c9510a58f085 token form as found 90108f5a; actual HEAD at end/endprobe 90108f5aabf8acbd276bb27956e3c9510a58f085 token form as found 90108f5a; actual HEAD full governs: start+end+endprobe 90108f5aabf8acbd276bb27956e3c9510a58f085.
  PUSH288 may land note: HEAD at start+end+endprobe 90108f5aabf8acbd276bb27956e3c9510a58f085 subject 02b8b911b30f575552769d24127ce2cc0b00c618 work: push287 record, status190, release188, health214, assets201, tmpimage189; PUSH288 audit PRESENT but record commit not HEAD at snapshots (PUSH288-AUDIT.md PRESENT at start+end+endprobe snapshots per section 3, HEAD still push287 record). PUSH288 may land note: record commit may land after push288 record audit — audit snapshot-or-absent, record not HEAD at this lane snapshots.
  Actual HEAD full stated (start and end govern, see below).
- Recorded start snapshot (`logs/phase-assets246-snapshot.log`): HEAD_SHORT 90108f5, token 90108f5a, token 90108f5a, HEAD_FULL `90108f5aabf8acbd276bb27956e3c9510a58f085`, parent `02b8b911b30f575552769d24127ce2cc0b00c618` (token 02b8b911, short 02b8b91), subject `02b8b911b30f575552769d24127ce2cc0b00c618 work: push287 record, status190, release188, health214, assets201, tmpimage189`.
- Recorded end snapshot (`logs/phase-assets246-snapshot-end.log`): HEAD_SHORT 90108f5, token 90108f5a, HEAD_FULL `90108f5aabf8acbd276bb27956e3c9510a58f085`, parent `02b8b911b30f575552769d24127ce2cc0b00c618` (token 02b8b911), subject `02b8b911b30f575552769d24127ce2cc0b00c618 work: push287 record, status190, release188, health214, assets201, tmpimage189`. HEAD UNCHANGED between formal start and end snapshots (90108f5a at start and end; PUSH288 may land):
ANC0 90108f5aabf8acbd276bb27956e3c9510a58f085 02b8b911b30f575552769d24127ce2cc0b00c618 work: push287 record, status190, release188, health214, assets201, tmpimage189
ANC1 02b8b911b30f575552769d24127ce2cc0b00c618 168450908fcc009dd38e9354535186e448ae90c5 work: push286 record, status189, release187, health213, assets200, tmpimage188
ANC2 168450908fcc009dd38e9354535186e448ae90c5 cf409d2e149c0891a872f258aa3ba640863dab27 work: push285 record, status188, release186, health212, assets199, tmpimage187
ANC3 cf409d2e149c0891a872f258aa3ba640863dab27 a054e7cbd894af1e6326720647ec171a6dc00c55 work: push284 record, status187, release185, health211, assets198, tmpimage186
ANC4 a054e7cbd894af1e6326720647ec171a6dc00c55 e49d1e39c00f724de7ab3d487144a3ec11a6e409 work: push283 record, status186, release184, health210, assets197, tmpimage185
ANC5 e49d1e39c00f724de7ab3d487144a3ec11a6e409 5052183091236757247c70d546acdd4816f83e7a work: push282 record, status185, release183, health209, assets196, tmpimage184
ANC6 5052183091236757247c70d546acdd4816f83e7a b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a work: push281 record, status184, release182, health208, assets195, tmpimage183
ANC7 b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a 48c0dff12bbf47398384741b8a6b48fd0dbf271b work: push280 record, status183, release181, health207, assets194, tmpimage182
ANC8 48c0dff12bbf47398384741b8a6b48fd0dbf271b b8c0526d6b57ea861315a1d973c8a16d2bd278f4 work: push279 record, status182, release180, health206, assets193, tmpimage181
ANC9 b8c0526d6b57ea861315a1d973c8a16d2bd278f4 8b5323cad066a27b19a7bdfde76b8de566e48cd6 work: push278 record, status181, release179, health205, assets192, tmpimage180
ANC10 8b5323cad066a27b19a7bdfde76b8de566e48cd6 812d238c0b2a8b1291003bcd96236df9684fac51 work: push277 record, status181, release178, health204, assets191, tmpimage179
ANC11 812d238c0b2a8b1291003bcd96236df9684fac51 a46b3071d168a57264537c157d3ee805ef354f69 work: push276 record, status181, release177, health203, assets190, tmpimage178
- HEAD actual: 90108f5a at start+end+endprobe snapshots — full 90108f5aabf8acbd276bb27956e3c9510a58f085 verified above; tokens 90108f5aabf8acbd276bb27956e3c9510a58f085, 90108f5a, 90108f5, 02b8b911b30f575552769d24127ce2cc0b00c618, 02b8b911, 02b8b91, 168450908fcc009dd38e9354535186e448ae90c5, 16845090, 1684509, cf409d2e149c0891a872f258aa3ba640863dab27, cf409d2e, cf409d2, a054e7cbd894af1e6326720647ec171a6dc00c55, a054e7cb, a054e7c, e49d1e39c00f724de7ab3d487144a3ec11a6e409, e49d1e39, e49d1e3, 5052183091236757247c70d546acdd4816f83e7a, 50521830, 5052183, b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a, b8ef0e6e, b8ef0e6, 48c0dff12bbf47398384741b8a6b48fd0dbf271b, 48c0dff1, 48c0dff, b8c0526d6b57ea861315a1d973c8a16d2bd278f4, b8c0526d, b8c0526, 8b5323cad066a27b19a7bdfde76b8de566e48cd6, 8b5323ca, 8b5323c, 812d238c0b2a8b1291003bcd96236df9684fac51, 812d238c, 812d238, a46b3071d168a57264537c157d3ee805ef354f69, a46b3071, a46b307 carried; briefed token 02b8b911 token form as found 02b8b911 was ASSETS246 brief (HEAD itself now push287 record 90108f5aabf8acbd276bb27956e3c9510a58f085 at start+end+endprobe).
- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH288 record bundle lands after end snapshot it will show there.
PUSH294 may land note carried for continuity.
PUSH293 may land note carried for continuity.
PUSH292 may land note carried for continuity.
PUSH291 may land note carried for continuity.
PUSH290 may land note carried for continuity.
PUSH289 may land note carried for continuity.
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
`scripts/test-assets246.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7254806528`, gate 7441920000 + margin -187113472 + arithmetic 7254806528-7441920000=-187113472 + FAIL + CRITICAL + FLAG, end DF 7257800704 delta 2994176 + arithmetic 7257800704-7254806528=2994176 + end margin -184119296, endprobe DF 7257755648 + arithmetic 7257755648-7441920000=-184164352 + endprobe margin -184164352, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 90108f5aabf8acbd276bb27956e3c9510a58f085 actual HEAD token + 90108f5a token + 90108f5 token + 02b8b911b30f575552769d24127ce2cc0b00c618 parent token + 02b8b911 token + 02b8b91 token + cross ancestor tokens, PUSH294 may land note through PUSH245 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).
- Normal: PASS rc0 (`logs/phase-assets246-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets246/seed-audit.md`, df token flipped 7254806528 to 7254806529, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets246-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets246-harness-postclean.log`), seed FAIL (`logs/phase-assets246-seed-postclean.log`), scratch absent verified (`logs/phase-assets246-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets246-cleanup-final.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: this audit, `scripts/test-assets246.py`, `logs/phase-assets246-*.log`.
