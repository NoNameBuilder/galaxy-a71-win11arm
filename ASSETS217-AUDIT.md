# ASSETS217 audit — disk + out/ assets snapshot #217 (report only)

Lane ASSETS217. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets217/` (removed at end, verified absent).
Logs: `logs/phase-assets217-*.log`. Harness: `scripts/test-assets217.py`.

**GATE ≥7441920000: FAIL (start and end) — CRITICAL FLAG margin <20MB (negative). Start margin -2236416 B, end margin -3534848 B. DO NOT build/clone. Re-measure live before any build.**

Sources read: `ASSETS216-AUDIT.md` (DF 7476191232->7476125696, HEAD snapshot feb60d108e2e7c20cf703b6fd4b6ed97dd92158b / live 5f90a4accbfacb0f80ce26c36d89a0763f912228 PUSH267, margin ~34MB snapshot / live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG),
`TMPIMAGE228-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE228-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS173-AUDIT.md` sibling snapshot-or-absent (`STATUS173-AUDIT.md` PRESENT at start+end snapshots (51137 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets217-snapshot.log`, rc0, scratch `tmp/phase-assets217/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets217-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets217-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T09:27:17.520108+02:00 start, 2026-12-12T09:27:29.514013+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS216: TMPIMAGE228-AUDIT.md ABSENT at start+end snapshots (new sibling slot); TMPIMAGE227-AUDIT.md PRESENT (20699 B); TMPIMAGE226-AUDIT.md PRESENT (21161 B); TMPIMAGE225-AUDIT.md PRESENT at start+end snapshots (21207 B) (was ABSENT at ASSETS216 snapshots); STATUS173-AUDIT.md PRESENT at start+end snapshots (51137 B) (was ABSENT at ASSETS216 snapshots); ASSETS217-AUDIT.md ABSENT at start+end snapshots (self); ASSETS216-AUDIT.md PRESENT at start+end snapshots (31883 B) (was ABSENT at ASSETS216 snapshots as self); PUSH268-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH268 may land note); PUSH267-AUDIT.md PRESENT at start+end snapshots (3999 B); PUSH266-AUDIT.md PRESENT (4045 B); PUSH265-AUDIT.md PRESENT (4258 B) (was ABSENT at ASSETS216 snapshots); HEAD brief-expected token feb60d108e2e7c20cf703b6fd4b6ed97dd92158b (token form as found feb60d10, short feb60d1) / live 5f90a4accbfacb0f80ce26c36d89a0763f912228 -> start snapshot actual full 5f90a4accbfacb0f80ce26c36d89a0763f912228 (token 5f90a4ac, short 5f90a4a; parent 8aa079a3, HEAD push266 record commit at snapshots, PUSH268 may land note, PUSH267 audit PRESENT but HEAD is push266 record); end snapshot actual same 5f90a4accbfacb0f80ce26c36d89a0763f912228 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s only (remaining_h same rounding except drivers2/pack10 rounding); all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS216/STATUS173/TMPIMAGE228; build gate

**FLAG: CRITICAL margin <20MB — gate ≥7441920000 FAIL. Start margin -2236416 B, end margin -3534848 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets217-snapshot.log`):
DF_FREE 7439683584
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469358780416 7439683584 99% / (matches statvfs token this lane). End snapshot statvfs and df both 7438385152.

Arithmetic: 7439683584-7441920000=-2236416
Arithmetic: 7438385152-7439683584=-1298432
Arithmetic: 7438385152-7441920000=-3534848
Arithmetic: 7439683584-7476191232=-36507648
Arithmetic: 7439683584-7476125696=-36442112
Arithmetic: 7439683584-7487270912=-47587328
Arithmetic: 7439683584-7486353408=-46669824
Arithmetic: 7439683584-7447707648=-8024064
Arithmetic: 7439683584-7489908736=-50225152
Arithmetic: 7439683584-7489884160=-50200576
Arithmetic: 7439683584-7494074368=-54390784
Arithmetic: 7439683584-7492972544=-53288960
Arithmetic: 7439683584-7502110720=-62427136
Arithmetic: 7439683584-7493537792=-53854208
Arithmetic: 7439683584-7490752512=-51068928
Arithmetic: 7439683584-7488983040=-49299456
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648

| ASSETS217 now (start snapshot) | 7439683584 | — |
| ASSETS217 end snapshot | 7438385152 | -1298432 |
| ASSETS217 vs ASSETS216 start baseline | 7476191232 | -36507648 |
| ASSETS217 vs ASSETS216 end baseline | 7476125696 | -36442112 |
| ASSETS217 vs ASSETS215 start baseline | 7487270912 | -47587328 |
| ASSETS217 vs ASSETS215 end baseline | 7486353408 | -46669824 |
| ASSETS217 vs ASSETS216 live postclean briefed baseline | 7447707648 | -8024064 |
| ASSETS217 vs ASSETS214 start baseline | 7489908736 | -50225152 |
| ASSETS217 vs ASSETS214 end baseline | 7489884160 | -50200576 |
| ASSETS217 vs ASSETS213 start baseline | 7494074368 | -54390784 |
| ASSETS217 vs ASSETS213 end baseline | 7492972544 | -53288960 |
| ASSETS217 vs ASSETS212 start baseline | 7502110720 | -62427136 |
| ASSETS217 vs STATUS171 start baseline | 7493537792 | -53854208 |
| ASSETS217 vs TMPIMAGE224 probe baseline | 7490752512 | -51068928 |
| ASSETS217 vs TMPIMAGE223 probe baseline | 7488983040 | -49299456 |
| Build gate | 7441920000 | -2236416 margin now |

Gate verdict: **FAIL** — live free 7439683584 B < 7441920000 B build gate — FAIL, margin -2236416 B (CRITICAL <20MB flag, negative). FLAG CRITICAL <20MB: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag <20MB (start -2236416 B, end -3534848 B, both <20000000 and below gate). Vs ASSETS216 start 7476191232: -36507648 B (margin +34271232); vs ASSETS216 end 7476125696: -36442112 B (margin +34205696); vs ASSETS216 live postclean briefed 7447707648: -8024064 B (margin +5787648); vs ASSETS215 start 7487270912: -47587328 B (margin +45350912); vs ASSETS215 end 7486353408: -46669824 B (margin +44433408). STATUS173 `STATUS173-AUDIT.md` PRESENT at start+end snapshots (51137 B); TMPIMAGE228 `TMPIMAGE228-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE227 `TMPIMAGE227-AUDIT.md` PRESENT at start+end snapshots (20699 B); ASSETS216 `ASSETS216-AUDIT.md` PRESENT at start+end snapshots (31883 B).

All baselines margins: ASSETS216 start baseline +34271232, ASSETS216 end baseline +34205696, ASSETS216 live postclean briefed baseline +5787648, ASSETS215 start baseline +45350912, ASSETS215 end baseline +44433408, ASSETS214 start baseline +47988736, ASSETS214 end baseline +47964160, ASSETS213 start baseline +52154368, ASSETS213 end baseline +51052544, ASSETS212 start baseline +60190720, STATUS171 start baseline +51617792, TMPIMAGE224 probe baseline +48832512, TMPIMAGE223 probe baseline +47063040; this lane start -2236416; this lane end -3534848 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7439683584 -> 7438385152 -1298432 B, still FAIL margin -3534848 B end (CRITICAL <20MB, negative — watch gate, DO NOT build/clone). DF volatile, re-measure live before any build.

Margin watch: CRITICAL margin <20MB FAIL gate — DO NOT build/clone; CRITICAL margin <20MB FAIL gate end snapshot — DO NOT build/clone; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; this lane 7439683584 B start / 7438385152 B end, watch gate. Note start point 7439683584 comparisons: vs 216 start -36507648 B, vs 216 end -36442112 B, vs postclean briefed -8024064 B, vs 215 start -47587328 B, vs 215 end -46669824 B; within-lane delta -1298432 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets217-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS216 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE228/STATUS173/ASSETS216 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets217-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS216 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS216 start 11.349/12.853/11.353 (40857.404/46272.404/40871.404s); ASSETS216 end 11.348/12.853/11.352 (40854.509/46269.509/40868.509s);
at this lane start 10.989/12.493/10.993h remaining (39559.480/44974.480/39573.480s);
at this lane end 10.985/12.490/10.989h remaining (39547.486/44962.486/39561.486s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE228 sibling (this lane — `TMPIMAGE228-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE228-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS173-AUDIT.md` sibling `STATUS173-AUDIT.md` PRESENT at start+end snapshots (51137 B).
`ASSETS216-AUDIT.md` sibling `ASSETS216-AUDIT.md` PRESENT at start+end snapshots (31883 B).

`TMPIMAGE228-AUDIT.md` ABSENT at start+end snapshots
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
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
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
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS217-AUDIT.md` ABSENT at start+end snapshots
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
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH268-AUDIT.md` ABSENT at start+end snapshots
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
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD feb60d108e2e7c20cf703b6fd4b6ed97dd92158b / live 5f90a4accbfacb0f80ce26c36d89a0763f912228 PUSH267 per brief/ASSETS216 (token form as found feb60d10, short feb60d1; live token form as found 5f90a4ac, short 5f90a4a, PUSH268 may land) — start snapshot HEAD 5f90a4accbfacb0f80ce26c36d89a0763f912228 (token 5f90a4ac, short 5f90a4a, parent 8aa079a3; HEAD push266 record commit at snapshots, PUSH268 may land), unchanged at end snapshot 5f90a4accbfacb0f80ce26c36d89a0763f912228:
  briefed token feb60d108e2e7c20cf703b6fd4b6ed97dd92158b token form as found feb60d10 is grandparent of HEAD at start and end snapshots (feb60d108e2e7c20cf703b6fd4b6ed97dd92158b); actual HEAD 5f90a4accbfacb0f80ce26c36d89a0763f912228 token 5f90a4ac is HEAD, actual start/end HEAD 5f90a4accbfacb0f80ce26c36d89a0763f912228 token 5f90a4ac, short 5f90a4a, parent  8aa079a3f3e44afeeba4351f2322b1c39e68e6ea token 8aa079a3, grandparent  feb60d108e2e7c20cf703b6fd4b6ed97dd92158b token feb60d10.
  PUSH268 audit ABSENT at start+end snapshots and HEAD is push266 record commit; PUSH267 audit PRESENT at start+end snapshots (3999 B); PUSH266 audit PRESENT at start+end snapshots (4045 B); PUSH265 audit PRESENT at start+end snapshots (4258 B); PUSH264 audit PRESENT at start+end snapshots (4155 B); PUSH268 may land (record commit may land after push268 record audit).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets217-snapshot.log`): HEAD_SHORT 5f90a4a, token 5f90a4ac, token 5f90a4a, token 8aa079a3, token 8aa079a, token feb60d10, token feb60d1, token f84f38cf, token f84f38c, token 9e99e450, token 9e99e45, token c2f0b33f, token c2f0b33, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, HEAD_FULL `5f90a4accbfacb0f80ce26c36d89a0763f912228`, parent `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (token 8aa079a3, short 8aa079a), grandparent `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (token feb60d10, short feb60d1), subject `work: push266 record, status173, release167, health193, assets180, tmpimage168`.

- Recorded end snapshot (`logs/phase-assets217-snapshot-end.log`): HEAD_SHORT 5f90a4a, token 5f90a4ac, token 5f90a4a, token 8aa079a3, token 8aa079a, token feb60d10, token feb60d1, token f84f38cf, token f84f38c, token 9e99e450, token 9e99e45, token c2f0b33f, token c2f0b33, token 0a1a50d0, token 0a1a50d, token fc7953ca, token fc7953c, token 45cb0983, token 45cb098, token 15b63f70, token 15b63f7, token 284f6d29, token 284f6d2, token 602e99cc, token 602e99c, token 62787104, token 6278710, HEAD_FULL `5f90a4accbfacb0f80ce26c36d89a0763f912228`, parent `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (token 8aa079a3), grandparent `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (token feb60d10), subject `work: push266 record, status173, release167, health193, assets180, tmpimage168`. HEAD UNCHANGED between formal start and end snapshots (5f90a4ac at start and end; PUSH268 may land):

ANC0 5f90a4accbfacb0f80ce26c36d89a0763f912228 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea work: push266 record, status173, release167, health193, assets180, tmpimage168
ANC1 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea feb60d108e2e7c20cf703b6fd4b6ed97dd92158b work: push265 record, status172, release166, health192, assets179, tmpimage167
ANC2 feb60d108e2e7c20cf703b6fd4b6ed97dd92158b f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 work: push264 record, status171, release165, health191, assets178, tmpimage166
ANC3 f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 9e99e450a89a692f4df4c74cdd0f9071b978b7bf work: push263 record, status170, release164, health190, assets177, tmpimage165
ANC4 9e99e450a89a692f4df4c74cdd0f9071b978b7bf c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 work: push262 record, status169, release163, health189, assets176, tmpimage164
ANC5 c2f0b33ff3276807a9fe69e0d1c612009b6a37a1 0a1a50d0490fe816f3232a587f84af70e4927d56 work: push261 record, status168, release162, health188, assets175, tmpimage163
ANC6 0a1a50d0490fe816f3232a587f84af70e4927d56 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 work: push260 record, status167, release161, health187, assets174, tmpimage162
ANC7 fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466 45cb09838371c3630578f654411dc52fe5c5a62e work: push259 record, status166, release160, health186, assets173, tmpimage161
ANC8 45cb09838371c3630578f654411dc52fe5c5a62e 15b63f7062dd51c688103bc94a31935d64574298 work: push258 record, status165, release159, health185, assets172, tmpimage160
ANC9 15b63f7062dd51c688103bc94a31935d64574298 284f6d29fdc953532a21600ef5806147f109bac4 work: push257 record, status164, release158, health184, assets171, tmpimage159
ANC10 284f6d29fdc953532a21600ef5806147f109bac4 602e99cc7348bc19f929ecffda51e51e50c3ee0b work: push256 record, status163, release157, health183, assets170, tmpimage158
ANC11 602e99cc7348bc19f929ecffda51e51e50c3ee0b 627871049c702d252f444767e810e6df7c1eb1ca work: push255 record, status162, release156, health182, assets169, tmpimage157

- HEAD actual: 5f90a4ac at start snapshot and 5f90a4ac at end snapshot — start full 5f90a4accbfacb0f80ce26c36d89a0763f912228 verified above; end full 5f90a4accbfacb0f80ce26c36d89a0763f912228 verified above; tokens 5f90a4accbfacb0f80ce26c36d89a0763f912228, 5f90a4ac, 5f90a4a, 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea, 8aa079a3, 8aa079a, feb60d108e2e7c20cf703b6fd4b6ed97dd92158b, feb60d10, feb60d1, f84f38cf356fcb10d8dc0ec121b129b1e02f12b5, f84f38cf, f84f38c, 9e99e450a89a692f4df4c74cdd0f9071b978b7bf, 9e99e450, 9e99e45, c2f0b33ff3276807a9fe69e0d1c612009b6a37a1, c2f0b33f, c2f0b33, 0a1a50d0490fe816f3232a587f84af70e4927d56, 0a1a50d0, 0a1a50d, fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466, fc7953ca, fc7953c, 45cb09838371c3630578f654411dc52fe5c5a62e, 45cb0983, 45cb098, 15b63f7062dd51c688103bc94a31935d64574298, 15b63f70, 15b63f7, 284f6d29fdc953532a21600ef5806147f109bac4, 284f6d29, 284f6d2, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 602e99cc, 602e99c, 627871049c702d252f444767e810e6df7c1eb1ca, 62787104, 6278710 carried; briefed token feb60d108e2e7c20cf703b6fd4b6ed97dd92158b token form as found feb60d10 is grandparent of HEAD at start+end snapshots (HEAD itself push266 record 5f90a4accbfacb0f80ce26c36d89a0763f912228).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH268 record bundle lands after end snapshot it will show there.

PUSH268 may land note: `PUSH268-AUDIT.md` ABSENT at start+end snapshots, and HEAD is push266 record commit; PUSH268 record commit not yet HEAD at end snapshot (HEAD now 5f90a4accbfacb0f80ce26c36d89a0763f912228 full as found, briefed feb60d108e2e7c20cf703b6fd4b6ed97dd92158b token form as found feb60d10 is grandparent of HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (feb60d10 token form as found briefed, 5f90a4ac actual HEAD start/end, parent and ancestor chain + full forms).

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

`scripts/test-assets217.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7439683584`, gate 7441920000 + margin -2236416 + arithmetic 7439683584-7441920000=-2236416 + FAIL + CRITICAL + FLAG, end DF 7438385152 delta -1298432 + arithmetic 7438385152-7439683584=-1298432 + end margin -3534848, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 5f90a4accbfacb0f80ce26c36d89a0763f912228 actual HEAD token + 5f90a4ac token + 5f90a4a token + feb60d108e2e7c20cf703b6fd4b6ed97dd92158b briefed-grandparent token + feb60d10 token form as found + feb60d1 token + 8aa079a3 token + ancestor tokens, PUSH268 may land note through PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets217-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets217/seed-audit.md`, df token flipped DF_FREE 7439683584 to DF_FREE 7439683585, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets217-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets217-harness-postclean.log`), seed FAIL (`logs/phase-assets217-seed-postclean.log`), scratch absent verified (`logs/phase-assets217-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets217-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets217.py`, `logs/phase-assets217-*.log`.
