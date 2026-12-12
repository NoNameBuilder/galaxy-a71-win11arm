# ASSETS198 audit — disk + out/ assets snapshot #198 (report only)

Lane ASSETS198. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets198/` (removed at end, verified absent).
Logs: `logs/phase-assets198-*.log`. Harness: `scripts/test-assets198.py`.

Sources read: `ASSETS197-AUDIT.md` (DF 7605080064->7604723712, HEAD snapshot 159c2d4f PUSH249),
`TMPIMAGE204-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE204-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS158-AUDIT.md` sibling snapshot-or-absent (`STATUS158-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets198-snapshot.log`, rc0, scratch `tmp/phase-assets198/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets198-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets198-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:25:14.210669+02:00 start, 2026-12-12T08:25:43.621289+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS197: TMPIMAGE204-AUDIT.md ABSENT at start+end snapshots (new sibling slot, not landed at snapshots); STATUS158-AUDIT.md ABSENT at start+end snapshots (new sibling slot); TMPIMAGE203-AUDIT.md PRESENT at start+end snapshots (22789 B) (was ABSENT at ASSETS197 snapshots); STATUS157-AUDIT.md PRESENT at start+end snapshots (50966 B) (was ABSENT at ASSETS197 snapshots); ASSETS197-AUDIT.md PRESENT at start+end snapshots (23143 B) (was ABSENT at ASSETS197 snapshots as self); PUSH250-AUDIT.md ABSENT at start, PRESENT at end snapshots (4415 B) (was ABSENT at ASSETS197 snapshots); HEAD brief-expected token 159c2d4 (token form as found 159c2d4f, short 159c2d4, full 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b) -> start snapshot actual full 9e44f179874847c369589714d11e4745a37d5726 (token 9e44f179, short 9e44f17; parent 159c2d4f, HEAD push249 record commit at snapshots, PUSH250 may land note); end snapshot actual same 9e44f179 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; PUSH250-AUDIT.md ABSENT at start, PRESENT at end snapshots; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS197/TMPIMAGE203/STATUS158; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets198-snapshot.log`):
DF_FREE 7601848320
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469196615680 7601848320 99% / (matches statvfs record this lane; statvfs token governs as ASSETS197 method).

Arithmetic: 7601848320-7441920000=159928320
Arithmetic: 7595782144-7601848320=-6066176
Arithmetic: 7595782144-7441920000=153862144
Arithmetic: 7601848320-7605080064=-3231744
Arithmetic: 7601848320-7604723712=-2875392
Arithmetic: 7601848320-7612538880=-10690560
Arithmetic: 7601848320-7611260928=-9412608
Arithmetic: 7601848320-7621242880=-19394560
Arithmetic: 7601848320-7624347648=-22499328
Arithmetic: 7601848320-7628603392=-26755072
Arithmetic: 7601848320-7628087296=-26238976
Arithmetic: 7601848320-7625621504=-23773184
Arithmetic: 7601848320-7627198464=-25350144
Arithmetic: 7601848320-7633108992=-31260672
Arithmetic: 7601848320-7637557248=-35708928
Arithmetic: 7601848320-7637458944=-35610624
Arithmetic: 7601848320-7628812288=-26963968
Arithmetic: 7601848320-7627038720=-25190400
Arithmetic: 7601848320-7632003072=-30154752
Arithmetic: 7601848320-7632617472=-30769152
Arithmetic: 7601848320-7643705344=-41857024
Arithmetic: 7601848320-7624822784=-22974464
Arithmetic: 356787644-356787644=0

| ASSETS198 now (start snapshot) | 7601848320 | — |
| ASSETS198 end snapshot | 7595782144 | -6066176 |
| ASSETS198 vs ASSETS197 start baseline | 7605080064 | -3231744 |
| ASSETS198 vs ASSETS197 end baseline | 7604723712 | -2875392 |
| ASSETS198 vs ASSETS196 start baseline | 7612538880 | -10690560 |
| ASSETS198 vs ASSETS196 end baseline | 7611260928 | -9412608 |
| ASSETS198 vs ASSETS195 start baseline | 7621242880 | -19394560 |
| ASSETS198 vs ASSETS195 end baseline | 7624347648 | -22499328 |
| ASSETS198 vs ASSETS194 start baseline | 7628603392 | -26755072 |
| ASSETS198 vs ASSETS194 end baseline | 7628087296 | -26238976 |
| ASSETS198 vs TMPIMAGE201 probe baseline | 7625621504 | -23773184 |
| ASSETS198 vs ASSETS193 start baseline | 7627198464 | -25350144 |
| ASSETS198 vs TMPIMAGE200 probe baseline | 7628812288 | -26963968 |
| ASSETS198 vs STATUS155 start baseline | 7627038720 | -25190400 |
| ASSETS198 vs STATUS156 start baseline | 7624822784 | -22974464 |
| ASSETS198 vs STATUS154 start baseline | 7643705344 | -41857024 |
| Build gate | 7441920000 | 159928320 margin now |

Gate verdict: live free 7601848320 B ≥ 7441920000 B build gate — PASS, margin +159928320 B. Vs ASSETS197 start 7605080064: -3231744 B (margin +163160064); vs ASSETS197 end 7604723712: -2875392 B (margin +162803712); vs ASSETS196 start 7612538880: -10690560 B (margin +170618880); vs ASSETS196 end 7611260928: -9412608 B (margin +169340928); vs ASSETS195 start 7621242880: -19394560 B (margin +179322880); vs ASSETS194 start 7628603392: -26755072 B (margin +186683392); vs TMPIMAGE201 probe 7625621504: -23773184 B (margin +183701504); vs STATUS156 start 7624822784: -22974464 B (margin +182902784). STATUS158 `STATUS158-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE204 `TMPIMAGE204-AUDIT.md` ABSENT at start+end snapshots; ASSETS197 `ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B).

All baselines margins: ASSETS197 start baseline +163160064, ASSETS197 end baseline +162803712, ASSETS196 start baseline +170618880, ASSETS196 end baseline +169340928, ASSETS195 start baseline +179322880, ASSETS195 end baseline +182427648, ASSETS194 start baseline +186683392, ASSETS194 end baseline +186167296, ASSETS193 start baseline +185278464, TMPIMAGE201 probe baseline +183701504, STATUS156 start baseline +182902784, STATUS154 start baseline +201785344; this lane start +159928320; this lane end +153862144 B.

Margin values carried: 191188992, 195637248, 195538944, 186892288, 185118720, 190083072, 190697472.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7601848320 -> 7595782144 -6066176 B, still PASS margin +153862144 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~160MB declining series — watch gate; margin ~163MB declining series — watch gate (ASSETS197 start +163160064 / end +162803712, now down ~3.2 MB vs ASSETS197 start at start point); margin ~170MB declining series — watch gate; margin ~169MB declining series — watch gate; margin ~179MB declining series — watch gate; margin ~186MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7601848320 B start / 7595782144 B end, watch gate. Note start point 7601848320 comparisons: vs 197 start -3231744 B, vs 197 end -2875392 B, vs TMPIMAGE201 probe -23773184 B, vs STATUS156 start -22974464 B; within-lane delta -6066176 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 197/196/195/194/193-end/192 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets198-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS197 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE204/STATUS158/ASSETS197 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets198-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS197 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS197 start 12.047/13.552/12.051 (43370.675/48785.675/43384.675s); ASSETS197 end 12.046/13.550/12.050 (43364.958/48779.958/43378.958s);
at this lane start 12.023/13.527/12.027h remaining (43282.789/48697.789/43296.789s);
at this lane end 12.015/13.519/12.019h remaining (43253.379/48668.379/43267.379s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE204 sibling (this lane — `TMPIMAGE204-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE204-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS158-AUDIT.md` sibling `STATUS158-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS197-AUDIT.md` sibling `ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B).

`TMPIMAGE204-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (22789 B)
`TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`STATUS158-AUDIT.md` ABSENT at start+end snapshots
`STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B)
`ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH250-AUDIT.md` ABSENT at start, PRESENT at end snapshots (4415 B)
`PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`ASSETS198-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 159c2d4 per brief/ASSETS197 live post (token form as found `159c2d4f`) (PUSH250 may land) — start snapshot HEAD 9e44f179874847c369589714d11e4745a37d5726 (token 9e44f179, short 9e44f17, parent 159c2d4f; HEAD push249 record commit at snapshots, PUSH250 may land), unchanged at end snapshot 9e44f179:
  briefed token 159c2d4f found as HEAD parent at start and end snapshots; actual HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b token 159c2d4f is HEAD parent, actual start/end HEAD 9e44f179874847c369589714d11e4745a37d5726 token 9e44f179, short 9e44f17, parent 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b token 159c2d4f, grandparent 36925baae5644921d928475fb7de253ab37776fd token 36925baa.
  PUSH250 audit ABSENT at start snapshot, PRESENT at end snapshot (4415 B) and HEAD is push249 record commit; PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots (4507 B); PUSH247 audit PRESENT at start+end snapshots (4495 B); PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH243 audit PRESENT at start+end snapshots; PUSH250 may land (record commit may land after push250 record audit).
  `PUSH250-AUDIT.md` `PUSH250-AUDIT.md` ABSENT at start, PRESENT at end snapshots (4415 B).
  `PUSH249-AUDIT.md` `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B).
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B).
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets198-snapshot.log`): HEAD_SHORT 9e44f17, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `9e44f179874847c369589714d11e4745a37d5726`, parent `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (token 159c2d4f, short 159c2d4), grandparent `36925baae5644921d928475fb7de253ab37776fd` (token 36925baa, short 36925ba), subject `work: push249 record, status156, release150, health176, assets163, tmpimage151`.

- Recorded end snapshot (`logs/phase-assets198-snapshot-end.log`): HEAD_SHORT 9e44f17, token 9e44f179, token 9e44f17, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, HEAD_FULL `9e44f179874847c369589714d11e4745a37d5726`, parent `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (token 159c2d4f), grandparent `36925baae5644921d928475fb7de253ab37776fd` (token 36925baa), subject `work: push249 record, status156, release150, health176, assets163, tmpimage151`. HEAD UNCHANGED between formal start and end snapshots (9e44f179 at start and end; PUSH250 may land):

ANC0 9e44f179874847c369589714d11e4745a37d5726 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b work: push249 record, status156, release150, health176, assets163, tmpimage151
ANC1 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b 36925baae5644921d928475fb7de253ab37776fd work: push248 record, status155, release149, health175, assets162, tmpimage150
ANC2 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push247 record, status154, release148, health174, assets161, tmpimage149
ANC3 eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef 80fde4b4462bc844b062c417a60634980ff70c55 work: push246 record, status153, release147, health173, assets160, tmpimage148
ANC4 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push245 record, status152, release146, health172, assets159, tmpimage147
ANC5 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push244 record, status151, release145, health171, assets158, tmpimage146

- HEAD actual: 9e44f179 at start snapshot and 9e44f179 at end snapshot — start full 9e44f179874847c369589714d11e4745a37d5726 verified above; end full 9e44f179874847c369589714d11e4745a37d5726 verified above; tokens 9e44f179874847c369589714d11e4745a37d5726, 9e44f179, 9e44f17, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc carried; briefed token 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b found as HEAD parent at start+end snapshots (HEAD itself advanced to push249 record 9e44f179874847c369589714d11e4745a37d5726).

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH250 record bundle lands after end snapshot it will show there.

PUSH250 may land note: `PUSH250-AUDIT.md` ABSENT at start, PRESENT at end snapshots (4415 B) and HEAD is push249 record commit; `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B); `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B); `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B); `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B); `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B); PUSH250 record commit not yet HEAD at end snapshot (HEAD now 9e44f179874847c369589714d11e4745a37d5726 full as found, briefed 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b token form as found 159c2d4f is HEAD parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (159c2d4f token form as found briefed, 9e44f179 actual HEAD start/end, 159c2d4f actual HEAD parent, parent and ancestor chain + full forms).

PUSH250 may land note carried for continuity.
PUSH249 may land note carried for continuity.
PUSH248 may land note carried for continuity.
PUSH247 may land note carried for continuity.
PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets198.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7601848320`, gate 7441920000 + margin 159928320 + arithmetic 7601848320-7441920000=159928320 + PASS, end DF 7595782144 delta -6066176 + arithmetic 7595782144-7601848320=-6066176 + end margin 153862144, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 9e44f179874847c369589714d11e4745a37d5726 actual HEAD token + 9e44f179 token + 9e44f17 token + 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b briefed-parent token + 159c2d4f token + 159c2d4 token + 36925baae5644921d928475fb7de253ab37776fd token + 36925baa token + 36925ba token + eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token + eb4e9d3e token + eb4e9d3 token + 80fde4b4462bc844b062c417a60634980ff70c55 token + 80fde4b4 token + 80fde4b token + ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token + ceb62d36 token + ceb62d3 token + 49b2ba07352a89f295970abaac9808fe93c69c1d token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets198-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets198/seed-audit.md`, df token flipped DF_FREE 7601848320 to DF_FREE 7601848321, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets198-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets198-harness-postclean.log`), seed FAIL (`logs/phase-assets198-seed-postclean.log`), scratch absent verified (`logs/phase-assets198-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets198-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets198.py`, `logs/phase-assets198-*.log`.
