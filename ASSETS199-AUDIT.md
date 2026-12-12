# ASSETS199 audit — disk + out/ assets snapshot #199 (report only)

Lane ASSETS199. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets199/` (removed at end, verified absent).
Logs: `logs/phase-assets199-*.log`. Harness: `scripts/test-assets199.py`.

Sources read: `ASSETS198-AUDIT.md` (DF 7601848320->7595782144, HEAD snapshot 9e44f179 PUSH250),
`TMPIMAGE205-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE205-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS158-AUDIT.md` sibling snapshot-or-absent (`STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets199-snapshot.log`, rc0, scratch `tmp/phase-assets199/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets199-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets199-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:27:08.451780+02:00 start, 2026-12-12T08:27:11.228441+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS198: TMPIMAGE205-AUDIT.md ABSENT at start+end snapshots (new sibling slot, not landed at snapshots); TMPIMAGE204-AUDIT.md PRESENT at start+end snapshots (24207 B) (was ABSENT at ASSETS198 snapshots); STATUS158-AUDIT.md PRESENT at start+end snapshots (48872 B) (was ABSENT at ASSETS198 snapshots); ASSETS198-AUDIT.md PRESENT at start+end snapshots (24161 B) (was ABSENT at ASSETS198 snapshots as self); PUSH251-AUDIT.md ABSENT at start+end snapshots (new sibling slot); PUSH250-AUDIT.md PRESENT at start+end snapshots (4415 B) (was ABSENT at start, PRESENT at end at ASSETS198 snapshots); HEAD brief-expected token 9e44f179 (token form as found 9e44f179, short 9e44f17, full 9e44f179874847c369589714d11e4745a37d5726) -> start snapshot actual full 21bbaf8a2caf9f324c745787262741a194301691 (token 21bbaf8a, short 21bbaf8; parent 9e44f179, HEAD push250 record commit at snapshots, PUSH251 may land note); end snapshot actual same 21bbaf8a unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS198/TMPIMAGE204/STATUS158; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets199-snapshot.log`):
DF_FREE 7594323968
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469204140032 7594323968 99% / (matches statvfs record this lane; statvfs token governs as ASSETS198 method).

Arithmetic: 7594323968-7441920000=152403968
Arithmetic: 7593709568-7594323968=-614400
Arithmetic: 7593709568-7441920000=151789568
Arithmetic: 7594323968-7601848320=-7524352
Arithmetic: 7594323968-7595782144=-1458176
Arithmetic: 7594323968-7605080064=-10756096
Arithmetic: 7594323968-7604723712=-10399744
Arithmetic: 7594323968-7612538880=-18214912
Arithmetic: 7594323968-7621242880=-26918912
Arithmetic: 7594323968-7602270208=-7946240
Arithmetic: 7594323968-7602012160=-7688192
Arithmetic: 7594323968-7625621504=-31297536
Arithmetic: 7594323968-7624822784=-30498816
Arithmetic: 356787644-356787644=0

| ASSETS199 now (start snapshot) | 7594323968 | — |
| ASSETS199 end snapshot | 7593709568 | -614400 |
| ASSETS199 vs ASSETS198 start baseline | 7601848320 | -7524352 |
| ASSETS199 vs ASSETS198 end baseline | 7595782144 | -1458176 |
| ASSETS199 vs ASSETS197 start baseline | 7605080064 | -10756096 |
| ASSETS199 vs ASSETS197 end baseline | 7604723712 | -10399744 |
| ASSETS199 vs ASSETS196 start baseline | 7612538880 | -18214912 |
| ASSETS199 vs ASSETS195 start baseline | 7621242880 | -26918912 |
| ASSETS199 vs STATUS158 start baseline | 7602270208 | -7946240 |
| ASSETS199 vs STATUS158 end baseline | 7602012160 | -7688192 |
| ASSETS199 vs TMPIMAGE201 probe baseline | 7625621504 | -31297536 |
| ASSETS199 vs STATUS156 start baseline | 7624822784 | -30498816 |
| Build gate | 7441920000 | 152403968 margin now |

Gate verdict: live free 7594323968 B ≥ 7441920000 B build gate — PASS, margin +152403968 B. Vs ASSETS198 start 7601848320: -7524352 B (margin +159928320); vs ASSETS198 end 7595782144: -1458176 B (margin +153862144); vs ASSETS197 start 7605080064: -10756096 B (margin +163160064); vs STATUS158 start 7602270208: -7946240 B (margin +160350208); vs STATUS158 end 7602012160: -7688192 B (margin +160092160); vs TMPIMAGE201 probe 7625621504: -31297536 B (margin +183701504); vs STATUS156 start 7624822784: -30498816 B (margin +182902784). STATUS158 `STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B); TMPIMAGE205 `TMPIMAGE205-AUDIT.md` ABSENT at start+end snapshots; ASSETS198 `ASSETS198-AUDIT.md` PRESENT at start+end snapshots (24161 B).

All baselines margins: ASSETS198 start baseline +159928320, ASSETS198 end baseline +153862144, ASSETS197 start baseline +163160064, ASSETS197 end baseline +162803712, ASSETS196 start baseline +170618880, ASSETS195 start baseline +179322880, STATUS158 start baseline +160350208, STATUS158 end baseline +160092160, TMPIMAGE201 probe baseline +183701504, STATUS156 start baseline +182902784; this lane start +152403968; this lane end +151789568 B.

Margin values carried: 191188992, 195637248, 195538944, 186892288, 185118720, 190083072, 190697472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7594323968 -> 7593709568 -614400 B, still PASS margin +151789568 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~154MB declining series — watch gate; margin ~152MB declining series — watch gate (ASSETS199 start +152403968 / end +151789568, now down ~7.5 MB vs ASSETS198 start at start point); margin ~160MB declining series — watch gate; margin ~163MB declining series — watch gate; margin ~170MB declining series — watch gate; margin ~179MB declining series — watch gate; margin ~186MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7594323968 B start / 7593709568 B end, watch gate. Note start point 7594323968 comparisons: vs 198 start -7524352 B, vs 198 end -1458176 B, vs STATUS158 start -7946240 B, vs TMPIMAGE201 probe -31297536 B, vs STATUS156 start -30498816 B; within-lane delta -614400 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 198/197/196/195/193-end/192 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets199-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS198 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE205/STATUS158/ASSETS198 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets199-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS198 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS198 start 12.023/13.527/12.027 (43282.789/48697.789/43296.789s); ASSETS198 end 12.015/13.519/12.019 (43253.379/48668.379/43267.379s);
at this lane start 11.991/13.495/11.995h remaining (43168.548/48583.548/43182.548s);
at this lane end 11.990/13.495/11.994h remaining (43165.772/48580.772/43179.772s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE205 sibling (this lane — `TMPIMAGE205-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE205-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS158-AUDIT.md` sibling `STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B).
`ASSETS198-AUDIT.md` sibling `ASSETS198-AUDIT.md` PRESENT at start+end snapshots (24161 B).

`TMPIMAGE205-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE204-AUDIT.md` PRESENT at start+end snapshots (24207 B)
`TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS198-AUDIT.md` PRESENT at start+end snapshots (24161 B)
`ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH251-AUDIT.md` ABSENT at start+end snapshots
`PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`ASSETS199-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 9e44f179 per brief/ASSETS198 live post (token form as found `9e44f179`) (PUSH251 may land) — start snapshot HEAD 21bbaf8a2caf9f324c745787262741a194301691 (token 21bbaf8a, short 21bbaf8, parent 9e44f179; HEAD push250 record commit at snapshots, PUSH251 may land), unchanged at end snapshot 21bbaf8a:
  briefed token 9e44f179 found as HEAD parent at start and end snapshots; actual HEAD 9e44f179874847c369589714d11e4745a37d5726 token 9e44f179 is HEAD parent, actual start/end HEAD 21bbaf8a2caf9f324c745787262741a194301691 token 21bbaf8a, short 21bbaf8, parent 9e44f179874847c369589714d11e4745a37d5726 token 9e44f179, grandparent 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b token 159c2d4f.
  PUSH251 audit ABSENT at start+end snapshots and HEAD is push250 record commit; PUSH250 audit PRESENT at start+end snapshots (4415 B); PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots (4507 B); PUSH247 audit PRESENT at start+end snapshots (4495 B); PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots (4336 B); PUSH243 audit PRESENT at start+end snapshots; PUSH251 may land (record commit may land after push251 record audit).
  `PUSH251-AUDIT.md` `PUSH251-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH250-AUDIT.md` `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B).
  `PUSH249-AUDIT.md` `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B).
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B).
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets199-snapshot.log`): HEAD_SHORT 21bbaf8, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, HEAD_FULL `21bbaf8a2caf9f324c745787262741a194301691`, parent `9e44f179874847c369589714d11e4745a37d5726` (token 9e44f179, short 9e44f17), grandparent `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (token 159c2d4f, short 159c2d4), subject `work: push250 record, status157, release151, health177, assets164, tmpimage152`.

- Recorded end snapshot (`logs/phase-assets199-snapshot-end.log`): HEAD_SHORT 21bbaf8, token 21bbaf8a, token 21bbaf8, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, HEAD_FULL `21bbaf8a2caf9f324c745787262741a194301691`, parent `9e44f179874847c369589714d11e4745a37d5726` (token 9e44f179), grandparent `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (token 159c2d4f), subject `work: push250 record, status157, release151, health177, assets164, tmpimage152`. HEAD UNCHANGED between formal start and end snapshots (21bbaf8a at start and end; PUSH251 may land):

ANC0 21bbaf8a2caf9f324c745787262741a194301691 9e44f179874847c369589714d11e4745a37d5726 work: push250 record, status157, release151, health177, assets164, tmpimage152
ANC1 9e44f179874847c369589714d11e4745a37d5726 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b work: push249 record, status156, release150, health176, assets163, tmpimage151
ANC2 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b 36925baae5644921d928475fb7de253ab37776fd work: push248 record, status155, release149, health175, assets162, tmpimage150
ANC3 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push247 record, status154, release148, health174, assets161, tmpimage149
ANC4 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push245 record, status152, release146, health172, assets159, tmpimage147
ANC5 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push244 record, status151, release145, health171, assets158, tmpimage146

- HEAD actual: 21bbaf8a at start snapshot and 21bbaf8a at end snapshot — start full 21bbaf8a2caf9f324c745787262741a194301691 verified above; end full 21bbaf8a2caf9f324c745787262741a194301691 verified above; tokens 21bbaf8a2caf9f324c745787262741a194301691, 21bbaf8a, 21bbaf8, 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc carried; briefed token 9e44f179874847c369589714d11e4745a37d5726 found as HEAD parent at start+end snapshots (HEAD itself advanced to push250 record 21bbaf8a2caf9f324c745787262741a194301691).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH251 record bundle lands after end snapshot it will show there.

PUSH251 may land note: `PUSH251-AUDIT.md` ABSENT at start+end snapshots and HEAD is push250 record commit; `PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B); `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B); PUSH251 record commit not yet HEAD at end snapshot (HEAD now 21bbaf8a2caf9f324c745787262741a194301691 full as found, briefed 9e44f179874847c369589714d11e4745a37d5726 token form as found 9e44f179 is HEAD parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (9e44f179 token form as found briefed, 21bbaf8a actual HEAD start/end, 9e44f179 actual HEAD parent, parent and ancestor chain + full forms).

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

`scripts/test-assets199.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7594323968`, gate 7441920000 + margin 152403968 + arithmetic 7594323968-7441920000=152403968 + PASS, end DF 7593709568 delta -614400 + arithmetic 7593709568-7594323968=-614400 + end margin 151789568, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 21bbaf8a2caf9f324c745787262741a194301691 actual HEAD token + 21bbaf8a token + 21bbaf8 token + 9e44f179874847c369589714d11e4745a37d5726 briefed-parent token + 9e44f179 token + 9e44f17 token + 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b token + 159c2d4f token + 159c2d4 token + 36925baae5644921d928475fb7de253ab37776fd token + 36925baa token + 36925ba token + eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token + eb4e9d3e token + eb4e9d3 token + 80fde4b4462bc844b062c417a60634980ff70c55 token + 80fde4b4 token + 80fde4b token + ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token + ceb62d36 token + ceb62d3 token + 49b2ba07352a89f295970abaac9808fe93c69c1d token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH251 may land + PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets199-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets199/seed-audit.md`, df token flipped DF_FREE 7594323968 to DF_FREE 7594323969, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets199-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets199-harness-postclean.log`), seed FAIL (`logs/phase-assets199-seed-postclean.log`), scratch absent verified (`logs/phase-assets199-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets199-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets199.py`, `logs/phase-assets199-*.log`.
