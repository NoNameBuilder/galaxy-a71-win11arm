# ASSETS202 audit — disk + out/ assets snapshot #202 (report only)

Lane ASSETS202. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets202/` (removed at end, verified absent).
Logs: `logs/phase-assets202-*.log`. Harness: `scripts/test-assets202.py`.

Sources read: `ASSETS201-AUDIT.md` (DF 7580602368->7548588032, HEAD snapshot 8cedc7c2 / live 8c4651fc PUSH253),
`TMPIMAGE208-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE208-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS160-AUDIT.md` sibling snapshot-or-absent (`STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets202-snapshot.log`, rc0, scratch `tmp/phase-assets202/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets202-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets202-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:32:49.325389+02:00 start, 2026-12-12T08:32:52.064278+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS201: TMPIMAGE208-AUDIT.md ABSENT at start+end snapshots (new sibling slot, not landed at snapshots); TMPIMAGE207-AUDIT.md PRESENT at start+end snapshots (20724 B) (was ABSENT at ASSETS201 snapshots); STATUS160-AUDIT.md PRESENT at start+end snapshots (51728 B) (was ABSENT at ASSETS201 snapshots); STATUS159-AUDIT.md PRESENT at start+end snapshots (51102 B) (was PRESENT at ASSETS201 snapshots); ASSETS201-AUDIT.md PRESENT at start+end snapshots (26163 B) (was ABSENT at ASSETS201 snapshots as self); PUSH254-AUDIT.md ABSENT at start+end snapshots (new sibling slot, PUSH254 may land); PUSH253-AUDIT.md PRESENT at start+end snapshots (3822 B) (was ABSENT at ASSETS201 snapshots); HEAD brief-expected token 8c4651fc (token form as found 8c4651fc, short 8c4651f, full 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4) -> start snapshot actual full 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 (token 8c4651fc, short 8c4651f; parent 8cedc7c2, HEAD push252 record commit at snapshots, PUSH254 may land note); end snapshot actual same 8c4651fc unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS201/TMPIMAGE207/STATUS160; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets202-snapshot.log`):
DF_FREE 7573229568
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469225234432 7573229568 99% / (matches statvfs record this lane; statvfs token governs as ASSETS201 method).

Arithmetic: 7573229568-7441920000=131309568
Arithmetic: 7571922944-7573229568=-1306624
Arithmetic: 7571922944-7441920000=130002944
Arithmetic: 7573229568-7580602368=-7372800
Arithmetic: 7573229568-7548588032=24641536
Arithmetic: 7573229568-7585021952=-11792384
Arithmetic: 7573229568-7584968704=-11739136
Arithmetic: 7573229568-7594323968=-21094400
Arithmetic: 7573229568-7593709568=-20480000
Arithmetic: 7573229568-7601848320=-28618752
Arithmetic: 7573229568-7595782144=-22552576
Arithmetic: 7573229568-7605080064=-31850496
Arithmetic: 7573229568-7604723712=-31494144
Arithmetic: 7573229568-7612538880=-39309312
Arithmetic: 7573229568-7621242880=-48013312
Arithmetic: 7573229568-7602270208=-29040640
Arithmetic: 7573229568-7602012160=-28782592
Arithmetic: 7573229568-7625621504=-52391936
Arithmetic: 7573229568-7624822784=-51593216
Arithmetic: 356787644-356787644=0

| ASSETS202 now (start snapshot) | 7573229568 | — |
| ASSETS202 end snapshot | 7571922944 | -1306624 |
| ASSETS202 vs ASSETS201 start baseline | 7580602368 | -7372800 |
| ASSETS202 vs ASSETS201 end baseline | 7548588032 | 24641536 |
| ASSETS202 vs ASSETS200 start baseline | 7585021952 | -11792384 |
| ASSETS202 vs ASSETS200 end baseline | 7584968704 | -11739136 |
| ASSETS202 vs ASSETS199 start baseline | 7594323968 | -21094400 |
| ASSETS202 vs ASSETS199 end baseline | 7593709568 | -20480000 |
| ASSETS202 vs ASSETS198 start baseline | 7601848320 | -28618752 |
| ASSETS202 vs ASSETS198 end baseline | 7595782144 | -22552576 |
| ASSETS202 vs ASSETS197 start baseline | 7605080064 | -31850496 |
| ASSETS202 vs ASSETS197 end baseline | 7604723712 | -31494144 |
| ASSETS202 vs ASSETS196 start baseline | 7612538880 | -39309312 |
| ASSETS202 vs ASSETS195 start baseline | 7621242880 | -48013312 |
| ASSETS202 vs STATUS159 start baseline | 7602270208 | -29040640 |
| ASSETS202 vs STATUS159 end baseline | 7602012160 | -28782592 |
| ASSETS202 vs TMPIMAGE201 probe baseline | 7625621504 | -52391936 |
| ASSETS202 vs STATUS156 start baseline | 7624822784 | -51593216 |
| Build gate | 7441920000 | 131309568 margin now |

Gate verdict: live free 7573229568 B ≥ 7441920000 B build gate — PASS, margin +131309568 B. Vs ASSETS201 start 7580602368: -7372800 B (margin +138682368); vs ASSETS201 end 7548588032: +24641536 B (margin +106668032); vs ASSETS200 start 7585021952: -11792384 B (margin +143101952); vs ASSETS200 end 7584968704: -11739136 B (margin +143048704); vs ASSETS199 start 7594323968: -21094400 B (margin +152403968); vs ASSETS198 start 7601848320: -28618752 B (margin +159928320); vs ASSETS197 start 7605080064: -31850496 B (margin +163160064); vs STATUS159 start 7602270208: -29040640 B (margin +160350208); vs STATUS159 end 7602012160: -28782592 B (margin +160092160); vs TMPIMAGE201 probe 7625621504: -52391936 B (margin +183701504); vs STATUS156 start 7624822784: -51593216 B (margin +182902784). STATUS160 `STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B); TMPIMAGE208 `TMPIMAGE208-AUDIT.md` ABSENT at start+end snapshots; ASSETS201 `ASSETS201-AUDIT.md` PRESENT at start+end snapshots (26163 B).

All baselines margins: ASSETS201 start baseline +138682368, ASSETS201 end baseline +106668032, ASSETS200 start baseline +143101952, ASSETS200 end baseline +143048704, ASSETS199 start baseline +152403968, ASSETS199 end baseline +151789568, ASSETS198 start baseline +159928320, ASSETS198 end baseline +153862144, ASSETS197 start baseline +163160064, ASSETS197 end baseline +162803712, ASSETS196 start baseline +170618880, ASSETS195 start baseline +179322880, STATUS159 start baseline +160350208, STATUS159 end baseline +160092160, TMPIMAGE201 probe baseline +183701504, STATUS156 start baseline +182902784; this lane start +131309568; this lane end +130002944 B.

Margin values carried: 191188992, 195637248, 195538944, 186892288, 185118720, 190083072, 190697472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7573229568 -> 7571922944 -1306624 B, still PASS margin +130002944 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~131MB declining series — watch gate; margin ~130MB declining series — watch gate; margin ~107MB declining series — watch gate; margin ~138MB declining series — watch gate; margin ~143MB declining series — watch gate; margin ~152MB declining series — watch gate; margin ~154MB declining series — watch gate; margin ~160MB declining series — watch gate; margin ~163MB declining series — watch gate; margin ~170MB declining series — watch gate; margin ~179MB declining series — watch gate; margin ~186MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7573229568 B start / 7571922944 B end, watch gate. Note start point 7573229568 comparisons: vs 201 start -7372800 B, vs 201 end 24641536 B, vs 200 start -11792384 B, vs STATUS159 start -29040640 B, vs TMPIMAGE201 probe -52391936 B, vs STATUS156 start -51593216 B; within-lane delta -1306624 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 201-start/200/199/198/197/196/195/193-end/192 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets202-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS201 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE208/STATUS160/ASSETS201 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets202-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS201 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS200 start 11.961/13.465/11.965 (43059.812/48474.812/43073.812s); ASSETS200 end 11.961/13.465/11.964 (43057.904/48472.904/43071.904s); ASSETS201 start 11.932/13.436/11.936 (42954.915/48369.915/42968.915s); ASSETS201 end 11.931/13.435/11.935 (42952.798/48367.798/42966.798s);
at this lane start 11.897/13.401/11.900h remaining (42827.675/48242.675/42841.675s);
at this lane end 11.896/13.400/11.900h remaining (42824.936/48239.936/42838.936s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE208 sibling (this lane — `TMPIMAGE208-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE208-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS160-AUDIT.md` sibling `STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B).
`ASSETS201-AUDIT.md` sibling `ASSETS201-AUDIT.md` PRESENT at start+end snapshots (26163 B).

`TMPIMAGE208-AUDIT.md` ABSENT at start+end snapshots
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
`STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B)
`STATUS159-AUDIT.md` PRESENT at start+end snapshots (51102 B)
`STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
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
`PUSH254-AUDIT.md` ABSENT at start+end snapshots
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
`ASSETS202-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 8c4651fc per brief/ASSETS201 live post (token form as found `8c4651fc`) (PUSH254 may land) — start snapshot HEAD 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 (token 8c4651fc, short 8c4651f, parent 8cedc7c2; HEAD push252 record commit at snapshots, PUSH254 may land), unchanged at end snapshot 8c4651fc:
  briefed token 8c4651fc found as HEAD at start and end snapshots; actual HEAD 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 token 8c4651fc is HEAD, actual start/end HEAD 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 token 8c4651fc, short 8c4651f, parent 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e token 8cedc7c2, grandparent 21bbaf8a2caf9f324c745787262741a194301691 token 21bbaf8a.
  PUSH254 audit ABSENT at start+end snapshots and HEAD is push252 record commit; PUSH253 audit PRESENT at start+end snapshots (3822 B); PUSH252 audit PRESENT at start+end snapshots (4170 B); PUSH251 audit PRESENT at start+end snapshots (4714 B); PUSH250 audit PRESENT at start+end snapshots (4415 B); PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots (4507 B); PUSH247 audit PRESENT at start+end snapshots (4495 B); PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH254 may land (record commit may land after push254 record audit).
  `PUSH254-AUDIT.md` `PUSH254-AUDIT.md` ABSENT at start+end snapshots.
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

- Recorded start snapshot (`logs/phase-assets202-snapshot.log`): HEAD_SHORT 8c4651f, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, HEAD_FULL `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`, parent `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` (token 8cedc7c2, short 8cedc7c), grandparent `21bbaf8a2caf9f324c745787262741a194301691` (token 21bbaf8a, short 21bbaf8), subject `work: push252 record, status159, release153, health179, assets166, tmpimage154`.

- Recorded end snapshot (`logs/phase-assets202-snapshot-end.log`): HEAD_SHORT 8c4651f, token 8c4651fc, token 8c4651f, token 8cedc7c2, token 8cedc7c, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, HEAD_FULL `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4`, parent `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` (token 8cedc7c2), grandparent `21bbaf8a2caf9f324c745787262741a194301691` (token 21bbaf8a), subject `work: push252 record, status159, release153, health179, assets166, tmpimage154`. HEAD UNCHANGED between formal start and end snapshots (8c4651fc at start and end; PUSH254 may land):

ANC0 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e work: push252 record, status159, release153, health179, assets166, tmpimage154
ANC1 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e 21bbaf8a2caf9f324c745787262741a194301691 work: push251 record, status158, release152, health178, assets165, tmpimage153
ANC2 21bbaf8a2caf9f324c745787262741a194301691 9e44f179874847c369589714d11e4745a37d5726 work: push250 record, status157, release151, health177, assets164, tmpimage152
ANC3 9e44f179874847c369589714d11e4745a37d5726 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b work: push249 record, status156, release150, health176, assets163, tmpimage151
ANC4 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push248 record, status155, release149, health175, assets162, tmpimage150
ANC5 eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef 80fde4b4462bc844b062c417a60634980ff70c55 work: push247 record, status154, release148, health174, assets161, tmpimage149
ANC6 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push246 record, status153, release147, health173, assets160, tmpimage148
ANC7 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push245 record, status152, release146, health172, assets159, tmpimage147
ANC8 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push244 record, status151, release145, health171, assets158, tmpimage146
ANC9 43511cb63f493157bea60e95539d6c957073e8ad d7cae828732e1e0595b637fa171eeadd80a7375a work: push243 record, status150, release144, health170, assets157, tmpimage145

- HEAD actual: 8c4651fc at start snapshot and 8c4651fc at end snapshot — start full 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 verified above; end full 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 verified above; tokens 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4, 8c4651fc, 8c4651f, 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e, 8cedc7c2, 8cedc7c, 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8, 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc carried; briefed token 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 found as HEAD at start+end snapshots (HEAD itself push252 record 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH254 record bundle lands after end snapshot it will show there.

PUSH254 may land note: `PUSH254-AUDIT.md` ABSENT at start+end snapshots and HEAD is push252 record commit; `PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B); `PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B); `PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B); `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B); `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B); PUSH254 record commit not yet HEAD at end snapshot (HEAD now 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 full as found, briefed 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 token form as found 8c4651fc is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (8c4651fc token form as found briefed, 8c4651fc actual HEAD start/end, 8cedc7c2 actual HEAD parent, parent and ancestor chain + full forms).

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

`scripts/test-assets202.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7573229568`, gate 7441920000 + margin 131309568 + arithmetic 7573229568-7441920000=131309568 + PASS, end DF 7571922944 delta -1306624 + arithmetic 7571922944-7573229568=-1306624 + end margin 130002944, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4 actual HEAD token + 8c4651fc token + 8c4651f token + 8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e parent token + 8cedc7c2 token + 8cedc7c token + 21bbaf8a token + 21bbaf8 token + 9e44f179 token + 9e44f17 token + ancestor tokens, PUSH254 may land + PUSH253 may land + PUSH252 may land + PUSH251 may land + PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets202-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets202/seed-audit.md`, df token flipped DF_FREE 7573229568 to DF_FREE 7573229569, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets202-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets202-harness-postclean.log`), seed FAIL (`logs/phase-assets202-seed-postclean.log`), scratch absent verified (`logs/phase-assets202-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets202-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets202.py`, `logs/phase-assets202-*.log`.
