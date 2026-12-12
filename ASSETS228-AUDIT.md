# ASSETS228 audit — disk + out/ assets snapshot #228 (report only)
Lane ASSETS228. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets228/` (removed at end, verified absent).
Logs: `logs/phase-assets228-*.log`. Harness: `scripts/test-assets228.py`.
**GATE ≥7441920000: FAIL (start, end and endprobe) — CRITICAL FLAG margin negative. Start margin -70569984 B, end margin -71323648 B, endprobe margin -71335936 B. DO NOT build/clone. Re-measure live before any build.**
Sources read: `ASSETS227-AUDIT.md` (DF 7379046400->7377358848, HEAD b87a07d649c86db12d5c660d68a6fdccafe02101, gate FAIL margin ~-63MB CRITICAL),
`TMPIMAGE239-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE239-AUDIT.md` PRESENT at start+end snapshots (20792 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS180-AUDIT.md` sibling snapshot-or-absent (`STATUS180-AUDIT.md` PRESENT at start+end snapshots (55560 B)).
Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets228-snapshot.log`, rc0, scratch `tmp/phase-assets228/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets228-du.log`, rc0, timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets228-snapshot-end.log`, rc0), (4) endprobe df (`logs/phase-assets228-endprobe.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.
Snapshot time: 2026-12-12T09:56:20.088465+02:00 start, 2026-12-12T09:56:29.754288+02:00 end, 2026-12-12T09:56:29.858868+02:00 endprobe (snapshot logs).
Sibling churn note: vs ASSETS227: TMPIMAGE239-AUDIT.md PRESENT at start+end snapshots (20792 B) (new sibling slot); TMPIMAGE238-AUDIT.md PRESENT at start+end snapshots (21433 B) (was PRESENT at ASSETS227 snapshots); STATUS180-AUDIT.md PRESENT at start+end snapshots (55560 B) (was ABSENT at ASSETS227 snapshots); STATUS179-AUDIT.md PRESENT at start+end snapshots (52816 B) (was PRESENT at ASSETS227 snapshots); ASSETS228-AUDIT.md ABSENT at start+end snapshots (self); ASSETS227-AUDIT.md PRESENT at start+end snapshots (32589 B) (was ABSENT at ASSETS227 snapshots as self); PUSH277-AUDIT.md ABSENT at start+end snapshots (new sibling slot); PUSH276-AUDIT.md ABSENT at start+end snapshots (was ABSENT at ASSETS227 snapshots); PUSH275-AUDIT.md PRESENT at start+end snapshots (4433 B) (was PRESENT at ASSETS227 snapshots); HEAD brief-expected b87a07d649c86db12d5c660d68a6fdccafe02101 (token form as found b87a07d6, short b87a07d) at start snapshot (was b87a07d649c86db12d5c660d68a6fdccafe02101 at ASSETS227; PUSH275 landed between start and end this lane, end HEAD a46b3071d168a57264537c157d3ee805ef354f69 token a46b3071 short a46b307). End-vs-start diff this lane: SNAPSHOT_TIME; DF_CMD/DF_FREE 7371350016->7370596352; HEAD_FULL b87a07d649c86db12d5c660d68a6fdccafe02101->a46b3071d168a57264537c157d3ee805ef354f69; RECLAIM remaining_s/remaining_h only; all sibling presence/sizes identical start vs end. HEAD changed start vs end (PUSH275 landed).
## 1. Disk free — now vs ASSETS227/ASSETS226; build gate
**FLAG: CRITICAL margin negative — gate ≥7441920000 FAIL. Start margin -70569984 B, end margin -71323648 B, endprobe margin -71335936 B. Below gate, negative margin. DO NOT build/clone. Re-measure live before any build.**
Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets228-snapshot.log`):
DF_FREE 7371350016
DF_FREE_END 7370596352
DF_FREE_ENDPROBE 7370584064
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469427113984 7371350016 99% /. End snapshot statvfs 7370596352. Endprobe statvfs 7370584064 (`logs/phase-assets228-endprobe.log`). DF_CMD start 7371350016 vs statvfs 7371350016 delta 0 (crossing read), arithmetic 7371350016-7371350016=0.
Arithmetic: 7371350016-7441920000=-70569984
Arithmetic: 7370596352-7371350016=-753664
Arithmetic: 7370596352-7441920000=-71323648
Arithmetic: 7370584064-7441920000=-71335936
Arithmetic: 7370584064-7371350016=-765952
Arithmetic: 7371350016-7379046400=-7696384
Arithmetic: 7371350016-7377358848=-6008832
Arithmetic: 7371350016-7377346560=-5996544
Arithmetic: 7371350016-7386918912=-15568896
Arithmetic: 7371350016-7385026560=-13676544
Arithmetic: 7371350016-7447707648=-76357632
Arithmetic: 356787644-356787644=0
Arithmetic: 7447707648-7441920000=5787648
Arithmetic: 7371350016-7371350016=0
Arithmetic: 7371350016+1366644356=8737994372
Arithmetic: 8737994372-7441920000=1296074372

| ASSETS228 now (start snapshot) | 7371350016 | — |
| ASSETS228 end snapshot | 7370596352 | -753664 |
| ASSETS228 endprobe | 7370584064 | -765952 |
| ASSETS228 vs ASSETS227 start baseline | 7379046400 | -7696384 |
| ASSETS228 vs ASSETS227 end baseline | 7377358848 | -6008832 |
| ASSETS228 vs ASSETS227 endprobe baseline | 7377346560 | -5996544 |
| Build gate | 7441920000 | -70569984 margin now |
Gate verdict: **FAIL** — live free 7371350016 B < 7441920000 B build gate — FAIL, margin -70569984 B (CRITICAL FLAG, negative). FLAG CRITICAL: margin now negative, below gate. DO NOT build/clone. Re-measure live before any build; flag (start -70569984 B, end -71323648 B, endprobe -71335936 B, all below gate). Vs ASSETS227 start 7379046400: -7696384 B (margin -62873600); vs ASSETS227 endprobe 7377346560: -5996544 B (margin -64573440); vs ASSETS216 live postclean briefed 7447707648: -76357632 B (margin 5787648). STATUS180 ``STATUS180-AUDIT.md` PRESENT at start+end snapshots (size=55560 B)`; TMPIMAGE239 ``TMPIMAGE239-AUDIT.md` PRESENT at start+end snapshots (size=20792 B)`; STATUS179 ``STATUS179-AUDIT.md` PRESENT at start+end snapshots (size=52816 B)`; ASSETS227 ``ASSETS227-AUDIT.md` PRESENT at start+end snapshots (size=32589 B)`.
All baselines margins: ASSETS227 start baseline -62873600, ASSETS227 end baseline -64561152, ASSETS227 endprobe baseline -64573440, ASSETS226 start baseline -55001088, ASSETS216 start baseline 34271232, ASSETS216 live postclean briefed baseline 5787648, this lane start -70569984, this lane end -71323648, this lane endprobe -71335936 B.
Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence
Start→end within lane: 7371350016 -> 7370596352 -753664 B, still FAIL margin -71323648 B end (CRITICAL FLAG, negative — watch gate, DO NOT build/clone). Endprobe 7370584064 margin -71335936 B. DF volatile, re-measure live before any build.
Margin watch: CRITICAL margin negative FAIL gate — DO NOT build/clone; live postclean 7447707648 margin 5787648 <20MB CRITICAL FLAG; margin ~34MB declining series — watch gate; margin ~45MB declining series — watch gate; margin ~44MB declining series — watch gate; margin ~48MB declining series — watch gate; margin ~52MB declining series — watch gate; margin ~43MB declining series — watch gate; this lane 7371350016 B start / 7370596352 B end / 7370584064 B endprobe, watch gate. Note start point comparisons: vs 227 start -7696384 B, vs postclean briefed -76357632 B; within-lane delta -753664 B, endprobe delta -765952 B, volatility dominates single points — watch gate.
## 2. Img census — `out/*.img` names+stat (start+end listdir)
Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets228-snapshot.log`: `IMG_COUNT 15`).
Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.
- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).
- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.
- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.
Census verdict: 15 names at start and end, unchanged vs ASSETS227 15, as expected (15).
## 3. Feeds live + reclaim dirs + TMPIMAGE239/STATUS180/ASSETS227 siblings
Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).
Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.
- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).
mu du (ONE run only, `logs/phase-assets228-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS227 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.
Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured; post-crossing frees 1366644356B conditional).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |
Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
Carried hours tokens (continuity): ASSETS227 start 10.541/12.045/10.545 (37946.495/43361.495/37960.495s); ASSETS227 end 10.539/12.043/10.543 (37939.101/43354.101/37953.101s); ASSETS226 start 10.573/12.077/10.577 (38062.766/43477.766/38076.766s);
at this lane start 10.505/12.009/10.509h remaining (37816.912/43231.912/37830.912s);
at this lane end 10.502/12.006/10.506h remaining (37807.246/43222.246/37821.246s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane. Post-crossing (after TODAY 2026-12-12 20:26/21:56 +02:00 crossings) reclaim trio frees 1366644356B conditional — not now, HOLD. Post-crossing arithmetic: 7371350016+1366644356=8737994372, 8737994372-7441920000=1296074372 (would PASS gate post-crossing, conditional only).
TMPIMAGE239 sibling (this lane — `TMPIMAGE239-AUDIT.md` PRESENT at start+end snapshots (size=20792 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE239-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS180-AUDIT.md` sibling `STATUS180-AUDIT.md` PRESENT at start+end snapshots (size=55560 B).
`ASSETS227-AUDIT.md` sibling `ASSETS227-AUDIT.md` PRESENT at start+end snapshots (size=32589 B).
`TMPIMAGE239-AUDIT.md` PRESENT at start+end snapshots (size=20792 B)
`TMPIMAGE238-AUDIT.md` PRESENT at start+end snapshots (size=21433 B)
`TMPIMAGE237-AUDIT.md` PRESENT at start+end snapshots (size=21241 B)
`TMPIMAGE236-AUDIT.md` PRESENT at start+end snapshots (size=21056 B)
`TMPIMAGE235-AUDIT.md` PRESENT at start+end snapshots (size=21547 B)
`TMPIMAGE234-AUDIT.md` PRESENT at start+end snapshots (size=22178 B)
`TMPIMAGE233-AUDIT.md` PRESENT at start+end snapshots (size=21385 B)
`TMPIMAGE232-AUDIT.md` PRESENT at start+end snapshots (size=20639 B)
`TMPIMAGE231-AUDIT.md` PRESENT at start+end snapshots (size=21016 B)
`TMPIMAGE230-AUDIT.md` PRESENT at start+end snapshots (size=21670 B)
`TMPIMAGE229-AUDIT.md` PRESENT at start+end snapshots (size=20958 B)
`TMPIMAGE228-AUDIT.md` PRESENT at start+end snapshots (size=20570 B)
`TMPIMAGE227-AUDIT.md` PRESENT at start+end snapshots (size=20699 B)
`TMPIMAGE226-AUDIT.md` PRESENT at start+end snapshots (size=21161 B)
`TMPIMAGE225-AUDIT.md` PRESENT at start+end snapshots (size=21207 B)
`TMPIMAGE224-AUDIT.md` PRESENT at start+end snapshots (size=21027 B)
`TMPIMAGE223-AUDIT.md` PRESENT at start+end snapshots (size=21219 B)
`TMPIMAGE222-AUDIT.md` PRESENT at start+end snapshots (size=20450 B)
`TMPIMAGE221-AUDIT.md` PRESENT at start+end snapshots (size=20505 B)
`TMPIMAGE220-AUDIT.md` PRESENT at start+end snapshots (size=20349 B)
`TMPIMAGE219-AUDIT.md` PRESENT at start+end snapshots (size=20929 B)
`TMPIMAGE218-AUDIT.md` PRESENT at start+end snapshots (size=21188 B)
`TMPIMAGE217-AUDIT.md` PRESENT at start+end snapshots (size=21244 B)
`TMPIMAGE216-AUDIT.md` PRESENT at start+end snapshots (size=21024 B)
`TMPIMAGE215-AUDIT.md` PRESENT at start+end snapshots (size=20660 B)
`TMPIMAGE214-AUDIT.md` PRESENT at start+end snapshots (size=20577 B)
`TMPIMAGE213-AUDIT.md` PRESENT at start+end snapshots (size=20777 B)
`TMPIMAGE212-AUDIT.md` PRESENT at start+end snapshots (size=20753 B)
`TMPIMAGE211-AUDIT.md` PRESENT at start+end snapshots (size=20310 B)
`TMPIMAGE210-AUDIT.md` PRESENT at start+end snapshots (size=20199 B)
`TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (size=20719 B)
`TMPIMAGE208-AUDIT.md` PRESENT at start+end snapshots (size=20858 B)
`TMPIMAGE207-AUDIT.md` PRESENT at start+end snapshots (size=20724 B)
`TMPIMAGE206-AUDIT.md` PRESENT at start+end snapshots (size=22931 B)
`TMPIMAGE205-AUDIT.md` PRESENT at start+end snapshots (size=23130 B)
`TMPIMAGE204-AUDIT.md` PRESENT at start+end snapshots (size=24207 B)
`TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (size=22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (size=23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (size=23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (size=23003 B)
`STATUS180-AUDIT.md` PRESENT at start+end snapshots (size=55560 B)
`STATUS179-AUDIT.md` PRESENT at start+end snapshots (size=52816 B)
`STATUS178-AUDIT.md` PRESENT at start+end snapshots (size=53482 B)
`STATUS177-AUDIT.md` PRESENT at start+end snapshots (size=50440 B)
`STATUS176-AUDIT.md` PRESENT at start+end snapshots (size=49823 B)
`STATUS175-AUDIT.md` PRESENT at start+end snapshots (size=47358 B)
`STATUS174-AUDIT.md` PRESENT at start+end snapshots (size=52059 B)
`STATUS173-AUDIT.md` PRESENT at start+end snapshots (size=51137 B)
`STATUS172-AUDIT.md` PRESENT at start+end snapshots (size=48164 B)
`STATUS171-AUDIT.md` PRESENT at start+end snapshots (size=49790 B)
`STATUS170-AUDIT.md` PRESENT at start+end snapshots (size=48231 B)
`STATUS169-AUDIT.md` PRESENT at start+end snapshots (size=46556 B)
`STATUS168-AUDIT.md` PRESENT at start+end snapshots (size=44903 B)
`STATUS167-AUDIT.md` PRESENT at start+end snapshots (size=43436 B)
`STATUS166-AUDIT.md` PRESENT at start+end snapshots (size=43548 B)
`STATUS165-AUDIT.md` PRESENT at start+end snapshots (size=42070 B)
`STATUS164-AUDIT.md` PRESENT at start+end snapshots (size=43410 B)
`STATUS163-AUDIT.md` PRESENT at start+end snapshots (size=43721 B)
`STATUS162-AUDIT.md` PRESENT at start+end snapshots (size=42825 B)
`STATUS161-AUDIT.md` PRESENT at start+end snapshots (size=47375 B)
`STATUS160-AUDIT.md` PRESENT at start+end snapshots (size=51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end snapshots (size=51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end snapshots (size=48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (size=50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (size=60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (size=53863 B)
`ASSETS228-AUDIT.md` ABSENT at start+end snapshots
`ASSETS227-AUDIT.md` PRESENT at start+end snapshots (size=32589 B)
`ASSETS226-AUDIT.md` PRESENT at start+end snapshots (size=33881 B)
`ASSETS225-AUDIT.md` PRESENT at start+end snapshots (size=32994 B)
`ASSETS224-AUDIT.md` PRESENT at start+end snapshots (size=32205 B)
`ASSETS223-AUDIT.md` PRESENT at start+end snapshots (size=33164 B)
`ASSETS222-AUDIT.md` PRESENT at start+end snapshots (size=31795 B)
`ASSETS221-AUDIT.md` PRESENT at start+end snapshots (size=31046 B)
`ASSETS220-AUDIT.md` PRESENT at start+end snapshots (size=29987 B)
`ASSETS219-AUDIT.md` PRESENT at start+end snapshots (size=30564 B)
`ASSETS218-AUDIT.md` PRESENT at start+end snapshots (size=29706 B)
`ASSETS217-AUDIT.md` PRESENT at start+end snapshots (size=30325 B)
`ASSETS216-AUDIT.md` PRESENT at start+end snapshots (size=31883 B)
`ASSETS215-AUDIT.md` PRESENT at start+end snapshots (size=31244 B)
`ASSETS214-AUDIT.md` PRESENT at start+end snapshots (size=30142 B)
`ASSETS213-AUDIT.md` PRESENT at start+end snapshots (size=28624 B)
`ASSETS212-AUDIT.md` PRESENT at start+end snapshots (size=31551 B)
`ASSETS211-AUDIT.md` PRESENT at start+end snapshots (size=36280 B)
`ASSETS210-AUDIT.md` PRESENT at start+end snapshots (size=34146 B)
`ASSETS209-AUDIT.md` PRESENT at start+end snapshots (size=33145 B)
`ASSETS208-AUDIT.md` PRESENT at start+end snapshots (size=32050 B)
`ASSETS207-AUDIT.md` PRESENT at start+end snapshots (size=30336 B)
`ASSETS206-AUDIT.md` PRESENT at start+end snapshots (size=28861 B)
`ASSETS205-AUDIT.md` PRESENT at start+end snapshots (size=27893 B)
`ASSETS204-AUDIT.md` PRESENT at start+end snapshots (size=26848 B)
`ASSETS203-AUDIT.md` PRESENT at start+end snapshots (size=27669 B)
`ASSETS202-AUDIT.md` PRESENT at start+end snapshots (size=26807 B)
`ASSETS201-AUDIT.md` PRESENT at start+end snapshots (size=26163 B)
`ASSETS200-AUDIT.md` PRESENT at start+end snapshots (size=25161 B)
`ASSETS199-AUDIT.md` PRESENT at start+end snapshots (size=23508 B)
`ASSETS198-AUDIT.md` PRESENT at start+end snapshots (size=24161 B)
`ASSETS197-AUDIT.md` PRESENT at start+end snapshots (size=23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end snapshots (size=21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (size=22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (size=21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (size=23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (size=21850 B)
`PUSH277-AUDIT.md` ABSENT at start+end snapshots
`PUSH276-AUDIT.md` ABSENT at start+end snapshots
`PUSH275-AUDIT.md` PRESENT at start+end snapshots (size=4433 B)
`PUSH274-AUDIT.md` PRESENT at start+end snapshots (size=4253 B)
`PUSH273-AUDIT.md` PRESENT at start+end snapshots (size=4499 B)
`PUSH272-AUDIT.md` PRESENT at start+end snapshots (size=4492 B)
`PUSH271-AUDIT.md` PRESENT at start+end snapshots (size=4310 B)
`PUSH270-AUDIT.md` PRESENT at start+end snapshots (size=4349 B)
`PUSH269-AUDIT.md` PRESENT at start+end snapshots (size=4636 B)
`PUSH268-AUDIT.md` PRESENT at start+end snapshots (size=4223 B)
`PUSH267-AUDIT.md` PRESENT at start+end snapshots (size=3999 B)
`PUSH266-AUDIT.md` PRESENT at start+end snapshots (size=4045 B)
`PUSH265-AUDIT.md` PRESENT at start+end snapshots (size=4258 B)
`PUSH264-AUDIT.md` PRESENT at start+end snapshots (size=4155 B)
`PUSH263-AUDIT.md` PRESENT at start+end snapshots (size=4163 B)
`PUSH262-AUDIT.md` PRESENT at start+end snapshots (size=4137 B)
`PUSH261-AUDIT.md` PRESENT at start+end snapshots (size=4210 B)
`PUSH260-AUDIT.md` PRESENT at start+end snapshots (size=4200 B)
`PUSH259-AUDIT.md` PRESENT at start+end snapshots (size=4124 B)
`PUSH258-AUDIT.md` PRESENT at start+end snapshots (size=4169 B)
`PUSH257-AUDIT.md` PRESENT at start+end snapshots (size=3848 B)
`PUSH256-AUDIT.md` PRESENT at start+end snapshots (size=4043 B)
`PUSH255-AUDIT.md` PRESENT at start+end snapshots (size=4037 B)
`PUSH254-AUDIT.md` PRESENT at start+end snapshots (size=3678 B)
`PUSH253-AUDIT.md` PRESENT at start+end snapshots (size=3822 B)
`PUSH252-AUDIT.md` PRESENT at start+end snapshots (size=4170 B)
`PUSH251-AUDIT.md` PRESENT at start+end snapshots (size=4714 B)
`PUSH250-AUDIT.md` PRESENT at start+end snapshots (size=4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end snapshots (size=4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (size=4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (size=4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (size=4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (size=4506 B)
## 4. Git HEAD (read-only)
- Lane-start briefed token: HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 per ASSETS228 brief (token form as found b87a07d6, short b87a07d, parent 303e82028936ecff8c1f0aa0588822cfece1d4ce; PUSH275 landed between start and end — start HEAD b87a07d649c86db12d5c660d68a6fdccafe02101 token b87a07d6 short b87a07d, end HEAD a46b3071d168a57264537c157d3ee805ef354f69 token a46b3071 short a46b307, parent b87a07d649c86db12d5c660d68a6fdccafe02101; PUSH276 may land):
  briefed token b87a07d649c86db12d5c660d68a6fdccafe02101 token form as found b87a07d6 was ASSETS228 brief; actual HEAD at start b87a07d649c86db12d5c660d68a6fdccafe02101 token form as found b87a07d6, actual HEAD at end a46b3071d168a57264537c157d3ee805ef354f69 token form as found a46b3071; actual HEAD full governs end snapshot a46b3071d168a57264537c157d3ee805ef354f69.
  PUSH275 landed note: HEAD moved b87a07d649c86db12d5c660d68a6fdccafe02101 -> a46b3071d168a57264537c157d3ee805ef354f69 between snapshots (push275 record); PUSH275-AUDIT.md PRESENT snapshot per section 3. PUSH276 may land note: record commit may land after push276 record audit — audit snapshot-or-absent, record not HEAD.
  Actual HEAD full stated (end governs, see below).
- Recorded start snapshot (`logs/phase-assets228-snapshot.log`): HEAD_SHORT b87a07d, token b87a07d6, token 303e8202, token 6fcbe888, HEAD_FULL `b87a07d649c86db12d5c660d68a6fdccafe02101`, parent `303e82028936ecff8c1f0aa0588822cfece1d4ce` (token 303e8202, short 303e820), grandparent `6fcbe888d16a76a77953317f0918697dbc47a608` (token 6fcbe888, short 6fcbe88), subject `work: push274 record, status179, release175, health201, assets188, tmpimage176`. Extra carried ancestor fulls (from ASSETS227 chain): 15b63f7062dd51c688103bc94a31935d64574298, 284f6d29fdc953532a21600ef5806147f109bac4, 602e99cc7348bc19f929ecffda51e51e50c3ee0b, 627871049c702d252f444767e810e6df7c1eb1ca.
- Recorded end snapshot (`logs/phase-assets228-snapshot-end.log`): HEAD_SHORT a46b307, token a46b3071, token b87a07d6, token 303e8202, HEAD_FULL `a46b3071d168a57264537c157d3ee805ef354f69`, parent `b87a07d649c86db12d5c660d68a6fdccafe02101` (token b87a07d6), grandparent `303e82028936ecff8c1f0aa0588822cfece1d4ce` (token 303e8202), subject `work: push275 record, status180, release176, health202, assets189, tmpimage177`. HEAD CHANGED between formal start and end snapshots (b87a07d6 at start, a46b3071 at end; PUSH276 may land):
ANC0 b87a07d649c86db12d5c660d68a6fdccafe02101 303e82028936ecff8c1f0aa0588822cfece1d4ce work: push274 record, status179, release175, health201, assets188, tmpimage176
ANC1 303e82028936ecff8c1f0aa0588822cfece1d4ce 6fcbe888d16a76a77953317f0918697dbc47a608 work: push273 record, status178, release174, health200, assets187, tmpimage175
ANC2 6fcbe888d16a76a77953317f0918697dbc47a608 665422da681519d4ce2d3dd39496efdf21e08213 work: push272 record, status177, release173, health199, assets186, tmpimage174
ANC3 665422da681519d4ce2d3dd39496efdf21e08213 046a34b9228f93cce79e75a876f78657bfd7aa2c work: push271 record, status176, release172, health198, assets185, tmpimage173
ANC4 046a34b9228f93cce79e75a876f78657bfd7aa2c cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 work: push270 record, status175, release171, health197, assets184, tmpimage172
ANC5 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
ANC6 45a46e7e0153881456d57857bda42b5ddef50dfe 264f7b626ea32d810e3d61b95503499060a5b7e9 work: push268 record, status174, release169, health195, assets182, tmpimage170
ANC7 264f7b626ea32d810e3d61b95503499060a5b7e9 5f90a4accbfacb0f80ce26c36d89a0763f912228 work: push267 record, status173, release168, health194, assets181, tmpimage169
ANC8 5f90a4accbfacb0f80ce26c36d89a0763f912228 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea work: push266 record, status173, release167, health193, assets180, tmpimage168
ANC9 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea feb60d108e2e7c20cf703b6fd4b6ed97dd92158b work: push265 record, status172, release166, health192, assets179, tmpimage167
ANC10 feb60d108e2e7c20cf703b6fd4b6ed97dd92158b f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 work: push264 record, status171, release165, health191, assets178, tmpimage166
ANC11 f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 9e99e450a89a692f4df4c74cdd0f9071b978b7bf work: push263 record, status170, release164, health190, assets177, tmpimage165
End chain:
ANC0 a46b3071d168a57264537c157d3ee805ef354f69 b87a07d649c86db12d5c660d68a6fdccafe02101 work: push275 record, status180, release176, health202, assets189, tmpimage177
ANC1 b87a07d649c86db12d5c660d68a6fdccafe02101 303e82028936ecff8c1f0aa0588822cfece1d4ce work: push274 record, status179, release175, health201, assets188, tmpimage176
ANC2 303e82028936ecff8c1f0aa0588822cfece1d4ce 6fcbe888d16a76a77953317f0918697dbc47a608 work: push273 record, status178, release174, health200, assets187, tmpimage175
ANC3 6fcbe888d16a76a77953317f0918697dbc47a608 665422da681519d4ce2d3dd39496efdf21e08213 work: push272 record, status177, release173, health199, assets186, tmpimage174
ANC4 665422da681519d4ce2d3dd39496efdf21e08213 046a34b9228f93cce79e75a876f78657bfd7aa2c work: push271 record, status176, release172, health198, assets185, tmpimage173
ANC5 046a34b9228f93cce79e75a876f78657bfd7aa2c cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 work: push270 record, status175, release171, health197, assets184, tmpimage172
ANC6 cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 45a46e7e0153881456d57857bda42b5ddef50dfe work: push269 record, status174, release170, health196, assets183, tmpimage171
ANC7 45a46e7e0153881456d57857bda42b5ddef50dfe 264f7b626ea32d810e3d61b95503499060a5b7e9 work: push268 record, status174, release169, health195, assets182, tmpimage170
ANC8 264f7b626ea32d810e3d61b95503499060a5b7e9 5f90a4accbfacb0f80ce26c36d89a0763f912228 work: push267 record, status173, release168, health194, assets181, tmpimage169
ANC9 5f90a4accbfacb0f80ce26c36d89a0763f912228 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea work: push266 record, status173, release167, health193, assets180, tmpimage168
ANC10 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea feb60d108e2e7c20cf703b6fd4b6ed97dd92158b work: push265 record, status172, release166, health192, assets179, tmpimage167
ANC11 feb60d108e2e7c20cf703b6fd4b6ed97dd92158b f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 work: push264 record, status171, release165, health191, assets178, tmpimage166
- HEAD actual: b87a07d6 at start snapshot and a46b3071 at end snapshot — start full b87a07d649c86db12d5c660d68a6fdccafe02101 verified above; end full a46b3071d168a57264537c157d3ee805ef354f69 verified above; tokens a46b3071d168a57264537c157d3ee805ef354f69, b87a07d649c86db12d5c660d68a6fdccafe02101, 303e82028936ecff8c1f0aa0588822cfece1d4ce, 6fcbe888d16a76a77953317f0918697dbc47a608, 665422da681519d4ce2d3dd39496efdf21e08213, 046a34b9228f93cce79e75a876f78657bfd7aa2c, cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502, 45a46e7e0153881456d57857bda42b5ddef50dfe, 264f7b626ea32d810e3d61b95503499060a5b7e9, 5f90a4accbfacb0f80ce26c36d89a0763f912228, 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea, feb60d108e2e7c20cf703b6fd4b6ed97dd92158b, f84f38cf356fcb10d8dc0ec121b129b1e02f12b5, 9e99e450a89a692f4df4c74cdd0f9071b978b7bf, a46b3071, a46b307, b87a07d6, b87a07d, 303e8202, 303e820, 6fcbe888, 046a34b9, cc7d3b72 carried; briefed token b87a07d649c86db12d5c660d68a6fdccafe02101 token form as found b87a07d6 was ASSETS228 brief (HEAD itself now push275 record a46b3071d168a57264537c157d3ee805ef354f69 at end).
- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH276 record bundle lands after end snapshot it will show there.
PUSH277 may land note carried for continuity.
PUSH276 may land note: HEAD now a46b3071d168a57264537c157d3ee805ef354f69 full as found at end. Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (a46b3071 token form as found actual end, b87a07d6 token form as found briefed/start, parent and ancestor chain + full forms).
PUSH275 may have landed a46b307 note carried.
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
## Harness / seed / cleanup
`scripts/test-assets228.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7371350016`, gate 7441920000 + margin -70569984 + arithmetic 7371350016-7441920000=-70569984 + FAIL + CRITICAL + FLAG, end DF 7370596352 delta -753664 + arithmetic 7370596352-7371350016=-753664 + end margin -71323648, endprobe DF 7370584064 + arithmetic 7370584064-7441920000=-71335936 + endprobe margin -71335936, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, a46b3071d168a57264537c157d3ee805ef354f69 actual end HEAD token + a46b3071 token + a46b307 token + b87a07d649c86db12d5c660d68a6fdccafe02101 start HEAD token + b87a07d6 token + b87a07d token + ancestor tokens, PUSH277 may land note through PUSH244 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).
- Normal: PASS rc0 (`logs/phase-assets228-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets228/seed-audit.md`, df token flipped DF_FREE 7371350016 to DF_FREE 7371350017, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets228-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets228-harness-postclean.log`), seed FAIL (`logs/phase-assets228-seed-postclean.log`), scratch absent verified (`logs/phase-assets228-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets228-cleanup-final.log`, `SCRATCH_ABSENT_OK`).
Deliverables only: this audit, `scripts/test-assets228.py`, `logs/phase-assets228-*.log`.
