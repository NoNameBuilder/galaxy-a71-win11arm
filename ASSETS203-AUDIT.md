# ASSETS203 audit — disk + out/ assets snapshot #203 (report only)

Lane ASSETS203. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets203/` (removed at end, verified absent).
Logs: `logs/phase-assets203-*.log`. Harness: `scripts/test-assets203.py`.

Sources read: `ASSETS202-AUDIT.md` (DF 7573229568->7571922944, HEAD snapshot 8c4651fc / live f5e76ef2 PUSH254),
`TMPIMAGE209-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (20719 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS162-AUDIT.md` sibling snapshot-or-absent (`STATUS162-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets203-snapshot.log`, rc0, scratch `tmp/phase-assets203/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets203-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets203-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:36:55.344950+02:00 start, 2026-12-12T08:37:00.152825+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS202: TMPIMAGE209-AUDIT.md PRESENT at start+end snapshots (20719 B) (was ABSENT at ASSETS202 snapshots as TMPIMAGE208 slot; TMPIMAGE209 now landed); TMPIMAGE208-AUDIT.md PRESENT at start+end snapshots (20858 B) (was ABSENT at ASSETS202 snapshots); STATUS162-AUDIT.md ABSENT at start+end snapshots (new sibling slot, not landed at snapshots); STATUS161-AUDIT.md PRESENT at start+end snapshots (47375 B) (was ABSENT at ASSETS202 snapshots); STATUS160-AUDIT.md PRESENT at start+end snapshots (51728 B) (was PRESENT at ASSETS202 snapshots); ASSETS202-AUDIT.md PRESENT at start+end snapshots (26807 B) (was ABSENT at ASSETS202 snapshots as self); PUSH255-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH255 may land); PUSH254-AUDIT.md PRESENT at start+end snapshots (3678 B) (was ABSENT at ASSETS202 snapshots); HEAD brief-expected token f5e76ef2 (token form as found f5e76ef2, short f5e76ef, full f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2) -> start snapshot actual full 627871049c702d252f444767e810e6df7c1eb1ca (token 62787104, short 6278710; parent f5e76ef2, HEAD push254 record commit at snapshots, PUSH255 may land note); end snapshot actual same 627871049c702d252f444767e810e6df7c1eb1ca unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS202/TMPIMAGE209/STATUS162; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets203-snapshot.log`):
DF_FREE 7566012416
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469232451584 7566012416 99% / (matches statvfs record this lane; statvfs token governs as ASSETS202 method).

Arithmetic: 7566012416-7441920000=124092416
Arithmetic: 7568306176-7566012416=2293760
Arithmetic: 7568306176-7441920000=126386176
Arithmetic: 7566012416-7573229568=-7217152
Arithmetic: 7566012416-7571922944=-5910528
Arithmetic: 7566012416-7580602368=-14589952
Arithmetic: 7566012416-7548588032=17424384
Arithmetic: 7566012416-7585021952=-19009536
Arithmetic: 7566012416-7584968704=-18956288
Arithmetic: 7566012416-7594323968=-28311552
Arithmetic: 7566012416-7593709568=-27697152
Arithmetic: 7566012416-7601848320=-35835904
Arithmetic: 7566012416-7595782144=-29769728
Arithmetic: 7566012416-7605080064=-39067648
Arithmetic: 7566012416-7604723712=-38711296
Arithmetic: 7566012416-7612538880=-46526464
Arithmetic: 7566012416-7621242880=-55230464
Arithmetic: 7566012416-7602270208=-36257792
Arithmetic: 7566012416-7602012160=-35999744
Arithmetic: 7566012416-7625621504=-59609088
Arithmetic: 7566012416-7624822784=-58810368
Arithmetic: 7566012416-7570571264=-4558848
Arithmetic: 356787644-356787644=0

| ASSETS203 now (start snapshot) | 7566012416 | — |
| ASSETS203 end snapshot | 7568306176 | 2293760 |
| ASSETS203 vs ASSETS202 start baseline | 7573229568 | -7217152 |
| ASSETS203 vs ASSETS202 end baseline | 7571922944 | -5910528 |
| ASSETS203 vs ASSETS201 start baseline | 7580602368 | -14589952 |
| ASSETS203 vs ASSETS201 end baseline | 7548588032 | 17424384 |
| ASSETS203 vs ASSETS200 start baseline | 7585021952 | -19009536 |
| ASSETS203 vs ASSETS200 end baseline | 7584968704 | -18956288 |
| ASSETS203 vs ASSETS199 start baseline | 7594323968 | -28311552 |
| ASSETS203 vs ASSETS199 end baseline | 7593709568 | -27697152 |
| ASSETS203 vs ASSETS198 start baseline | 7601848320 | -35835904 |
| ASSETS203 vs ASSETS198 end baseline | 7595782144 | -29769728 |
| ASSETS203 vs ASSETS197 start baseline | 7605080064 | -39067648 |
| ASSETS203 vs ASSETS197 end baseline | 7604723712 | -38711296 |
| ASSETS203 vs ASSETS196 start baseline | 7612538880 | -46526464 |
| ASSETS203 vs ASSETS195 start baseline | 7621242880 | -55230464 |
| ASSETS203 vs STATUS159 start baseline | 7602270208 | -36257792 |
| ASSETS203 vs STATUS159 end baseline | 7602012160 | -35999744 |
| ASSETS203 vs TMPIMAGE201 probe baseline | 7625621504 | -59609088 |
| ASSETS203 vs STATUS156 start baseline | 7624822784 | -58810368 |
| ASSETS203 vs TMPIMAGE209 probe baseline | 7570571264 | -4558848 |
| Build gate | 7441920000 | 124092416 margin now |

Gate verdict: live free 7566012416 B ≥ 7441920000 B build gate — PASS, margin +124092416 B. Vs ASSETS202 start 7573229568: -7217152 B (margin +131309568); vs ASSETS202 end 7571922944: -5910528 B (margin +130002944); vs ASSETS201 start 7580602368: -14589952 B (margin +138682368); vs TMPIMAGE209 probe 7570571264: -4558848 B (margin +128651264). STATUS162 `STATUS162-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE209 `TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (20719 B); ASSETS202 `ASSETS202-AUDIT.md` PRESENT at start+end snapshots (26807 B).

All baselines margins: ASSETS202 start baseline +131309568, ASSETS202 end baseline +130002944, ASSETS201 start baseline +138682368, ASSETS201 end baseline +106668032, ASSETS200 start baseline +143101952, ASSETS200 end baseline +143048704, ASSETS199 start baseline +152403968, ASSETS199 end baseline +151789568, ASSETS198 start baseline +159928320, ASSETS198 end baseline +153862144, ASSETS197 start baseline +163160064, ASSETS197 end baseline +162803712, ASSETS196 start baseline +170618880, ASSETS195 start baseline +179322880, STATUS159 start baseline +160350208, STATUS159 end baseline +160092160, TMPIMAGE201 probe baseline +183701504, STATUS156 start baseline +182902784, TMPIMAGE209 probe baseline +128651264; this lane start +124092416; this lane end +126386176 B.

Margin values carried: 191188992, 195637248, 195538944, 186892288, 185118720, 190083072, 190697472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7566012416 -> 7568306176 2293760 B, still PASS margin +126386176 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~124MB declining series — watch gate; margin ~126MB declining series — watch gate; margin ~130MB declining series — watch gate; margin ~131MB declining series — watch gate; margin ~138MB declining series — watch gate; margin ~107MB declining series — watch gate; margin ~143MB declining series — watch gate; margin ~152MB declining series — watch gate; margin ~154MB declining series — watch gate; margin ~160MB declining series — watch gate; margin ~163MB declining series — watch gate; margin ~170MB declining series — watch gate; margin ~179MB declining series — watch gate; margin ~186MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); margin ~129MB declining series — watch gate (TMPIMAGE209 probe +128651264); this lane 7566012416 B start / 7568306176 B end, watch gate. Note start point 7566012416 comparisons: vs 202 start -7217152 B, vs 202 end -5910528 B, vs 201 start -14589952 B, vs 201 end 17424384 B, vs 200 start -19009536 B, vs STATUS159 start -36257792 B, vs TMPIMAGE201 probe -59609088 B, vs STATUS156 start -58810368 B, vs TMPIMAGE209 probe -4558848 B; within-lane delta 2293760 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 202-start/202-end/201-start/200/199/198/197/196/195/193-end/192/TMPIMAGE209 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets203-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS202 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE209/STATUS162/ASSETS202 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets203-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS202 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS201 start 11.932/13.436/11.936 (42954.915/48369.915/42968.915s); ASSETS201 end 11.931/13.435/11.935 (42952.798/48367.798/42966.798s); ASSETS202 start 11.897/13.401/11.900 (42827.675/48242.675/42841.675s); ASSETS202 end 11.896/13.400/11.900 (42824.936/48239.936/42838.936s); TMPIMAGE209 probe 11.855/13.359/11.859;
at this lane start 11.828/13.332/11.832h remaining (42581.655/47996.655/42595.655s);
at this lane end 11.827/13.331/11.831h remaining (42576.847/47991.847/42590.847s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE209 sibling (this lane — `TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (20719 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE209-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS162-AUDIT.md` sibling `STATUS162-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS202-AUDIT.md` sibling `ASSETS202-AUDIT.md` PRESENT at start+end snapshots (26807 B).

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
`STATUS162-AUDIT.md` ABSENT at start+end snapshots
`STATUS161-AUDIT.md` PRESENT at start+end snapshots (47375 B)
`STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end snapshots (51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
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
`PUSH255-AUDIT.md` ABSENT at start+end snapshots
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
`ASSETS203-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD f5e76ef2 per brief/ASSETS202 live post (token form as found `f5e76ef2`) (PUSH255 may land) — start snapshot HEAD 627871049c702d252f444767e810e6df7c1eb1ca (token 62787104, short 6278710, parent f5e76ef2; HEAD push254 record commit at snapshots, PUSH255 may land), unchanged at end snapshot 627871049c702d252f444767e810e6df7c1eb1ca:
  briefed token f5e76ef2 found as HEAD parent at start and end snapshots; actual HEAD 627871049c702d252f444767e810e6df7c1eb1ca token 62787104 is HEAD, actual start/end HEAD 627871049c702d252f444767e810e6df7c1eb1ca token 62787104, short 6278710, parent f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 token f5e76ef2, grandparent 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 token 8c4651fc.
  PUSH255 audit ABSENT at start+end snapshots and HEAD is push254 record commit; PUSH254 audit PRESENT at start+end snapshots (3678 B); PUSH253 audit PRESENT at start+end snapshots (3822 B); PUSH252 audit PRESENT at start+end snapshots (4170 B); PUSH251 audit PRESENT at start+end snapshots (4714 B); PUSH250 audit PRESENT at start+end snapshots (4415 B); PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots (4507 B); PUSH247 audit PRESENT at start+end snapshots (4495 B); PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH255 may land (record commit may land after push255 record audit).
  `PUSH255-AUDIT.md` `PUSH255-AUDIT.md` ABSENT at start+end snapshots.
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
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets203-snapshot.log`): HEAD_SHORT 6278710, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, HEAD_FULL `627871049c702d252f444767e810e6df7c1eb1ca`, parent `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` (token f5e76ef2, short f5e76ef), grandparent `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` (token 8c4651fc, short 8c4651f), subject `work: push254 record, status161, release155, health181, assets168, tmpimage156`.

- Recorded end snapshot (`logs/phase-assets203-snapshot-end.log`): HEAD_SHORT 6278710, token 62787104, token 6278710, token f5e76ef2, token f5e76ef, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, HEAD_FULL `627871049c702d252f444767e810e6df7c1eb1ca`, parent `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` (token f5e76ef2), grandparent `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` (token 8c4651fc), subject `work: push254 record, status161, release155, health181, assets168, tmpimage156`. HEAD UNCHANGED between formal start and end snapshots (62787104 at start and end; PUSH255 may land):

ANC0 627871049c702d252f444767e810e6df7c1eb1ca f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 work: push254 record, status161, release155, health181, assets168, tmpimage156
ANC1 f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 work: push253 record, status160, release154, health180, assets167, tmpimage155
ANC2 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e work: push252 record, status159, release153, health179, assets166, tmpimage154
ANC3 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e 21bbaf8a2caf9f324c745787262741a194301691 work: push251 record, status158, release152, health178, assets165, tmpimage153
ANC4 21bbaf8a2caf9f324c745787262741a194301691 9e44f179874847c369589714d11e4745a37d5726 work: push250 record, status157, release151, health177, assets164, tmpimage152
ANC5 9e44f179874847c369589714d11e4745a37d5726 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b work: push249 record, status156, release150, health176, assets163, tmpimage151
ANC6 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b 36925baae5644921d928475fb7de253ab37776fd work: push248 record, status155, release149, health175, assets162, tmpimage150
ANC7 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push247 record, status154, release148, health174, assets161, tmpimage149
ANC8 eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef 80fde4b4462bc844b062c417a60634980ff70c55 work: push246 record, status153, release147, health173, assets160, tmpimage148
ANC9 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push245 record, status152, release146, health172, assets159, tmpimage147

- HEAD actual: 62787104 at start snapshot and 62787104 at end snapshot — start full 627871049c702d252f444767e810e6df7c1eb1ca verified above; end full 627871049c702d252f444767e810e6df7c1eb1ca verified above; tokens 627871049c702d252f444767e810e6df7c1eb1ca, 62787104, 6278710, f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2, f5e76ef2, f5e76ef, 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4, 8c4651fc, 8c4651f, 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e, 8cedc7c2, 8cedc7c, 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8, 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 922e45fc carried; briefed token f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 found as HEAD parent at start+end snapshots (HEAD itself push254 record 627871049c702d252f444767e810e6df7c1eb1ca).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH255 record bundle lands after end snapshot it will show there.

PUSH255 may land note: `PUSH255-AUDIT.md` ABSENT at start+end snapshots and HEAD is push254 record commit; `PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B); `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B); `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B); `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B); `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B); `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); PUSH255 record commit not yet HEAD at end snapshot (HEAD now 627871049c702d252f444767e810e6df7c1eb1ca full as found, briefed f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 token form as found f5e76ef2 is HEAD parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (f5e76ef2 token form as found briefed, 62787104 actual HEAD start/end, f5e76ef2 actual HEAD parent, parent and ancestor chain + full forms).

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

`scripts/test-assets203.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7566012416`, gate 7441920000 + margin 124092416 + arithmetic 7566012416-7441920000=124092416 + PASS, end DF 7568306176 delta 2293760 + arithmetic 7568306176-7566012416=2293760 + end margin 126386176, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 627871049c702d252f444767e810e6df7c1eb1ca actual HEAD token + 62787104 token + 6278710 token + f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2 parent token + f5e76ef2 token + f5e76ef token + 8c4651fc token + 8c4651f token + ancestor tokens, PUSH255 may land + PUSH254 may land + PUSH253 may land + PUSH252 may land + PUSH251 may land + PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets203-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets203/seed-audit.md`, df token flipped DF_FREE 7566012416 to DF_FREE 7566012417, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets203-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets203-harness-postclean.log`), seed FAIL (`logs/phase-assets203-seed-postclean.log`), scratch absent verified (`logs/phase-assets203-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets203-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets203.py`, `logs/phase-assets203-*.log`.
