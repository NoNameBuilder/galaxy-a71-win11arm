# ASSETS197 audit — disk + out/ assets snapshot #197 (report only)

Lane ASSETS197. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets197/` (removed at end, verified absent).
Logs: `logs/phase-assets197-*.log`. Harness: `scripts/test-assets197.py`.

Sources read: `ASSETS196-AUDIT.md` (DF 7612538880->7611260928, HEAD snapshot 36925baa / live post 159c2d4 PUSH249),
`TMPIMAGE203-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE203-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS157-AUDIT.md` sibling snapshot-or-absent (`STATUS157-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets197-snapshot.log`, rc0, scratch `tmp/phase-assets197/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets197-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets197-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:23:46.324660+02:00 start, 2026-12-12T08:23:52.041694+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS196: TMPIMAGE203-AUDIT.md ABSENT at start+end snapshots (new sibling slot, not landed at snapshots); STATUS157-AUDIT.md ABSENT at start+end snapshots (new sibling slot); TMPIMAGE202-AUDIT.md PRESENT at start+end snapshots (23147 B) (was ABSENT at ASSETS196 snapshots); ASSETS196-AUDIT.md PRESENT at start+end snapshots (21916 B) (was ABSENT at ASSETS196 snapshots); PUSH249-AUDIT.md PRESENT at start+end snapshots (4426 B) (was ABSENT at ASSETS196 snapshots); PUSH250-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected token 159c2d4 (token form as found 159c2d4f, short 159c2d4, full 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b) -> start snapshot actual full 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b (token 159c2d4f, short 159c2d4; parent 36925baa, HEAD push248 record commit at snapshots, PUSH250 may land note); end snapshot actual same 159c2d4f unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; DF_CMD; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS196/TMPIMAGE202/STATUS157; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets197-snapshot.log`):
DF_FREE 7605080064
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469193383936 7605080064 / (matches statvfs record this lane; statvfs token governs as ASSETS196 method).

Arithmetic: 7605080064-7441920000=163160064
Arithmetic: 7604723712-7605080064=-356352
Arithmetic: 7604723712-7441920000=162803712
Arithmetic: 7605080064-7612538880=-7458816
Arithmetic: 7605080064-7611260928=-6180864
Arithmetic: 7605080064-7621242880=-16162816
Arithmetic: 7605080064-7624347648=-19267584
Arithmetic: 7605080064-7628603392=-23523328
Arithmetic: 7605080064-7628087296=-23007232
Arithmetic: 7605080064-7625621504=-20541440
Arithmetic: 7605080064-7627198464=-22118400
Arithmetic: 7605080064-7633108992=-28028928
Arithmetic: 7605080064-7637557248=-32477184
Arithmetic: 7605080064-7637458944=-32378880
Arithmetic: 7605080064-7628812288=-23732224
Arithmetic: 7605080064-7627038720=-21958656
Arithmetic: 7605080064-7632003072=-26923008
Arithmetic: 7605080064-7632617472=-27537408
Arithmetic: 7605080064-7643705344=-38625280
Arithmetic: 7605080064-7624822784=-19742720
Arithmetic: 356787644-356787644=0

| ASSETS197 now (start snapshot) | 7605080064 | — |
| ASSETS197 end snapshot | 7604723712 | -356352 |
| ASSETS197 vs ASSETS196 start baseline | 7612538880 | -7458816 |
| ASSETS197 vs ASSETS196 end baseline | 7611260928 | -6180864 |
| ASSETS197 vs ASSETS195 start baseline | 7621242880 | -16162816 |
| ASSETS197 vs ASSETS195 end baseline | 7624347648 | -19267584 |
| ASSETS197 vs ASSETS194 start baseline | 7628603392 | -23523328 |
| ASSETS197 vs ASSETS194 end baseline | 7628087296 | -23007232 |
| ASSETS197 vs TMPIMAGE201 probe baseline | 7625621504 | -20541440 |
| ASSETS197 vs ASSETS193 start baseline | 7627198464 | -22118400 |
| ASSETS197 vs TMPIMAGE200 probe baseline | 7628812288 | -23732224 |
| ASSETS197 vs STATUS155 start baseline | 7627038720 | -21958656 |
| ASSETS197 vs STATUS156 start baseline | 7624822784 | -19742720 |
| ASSETS197 vs STATUS154 start baseline | 7643705344 | -38625280 |
| Build gate | 7441920000 | 163160064 margin now |

Gate verdict: live free 7605080064 B ≥ 7441920000 B build gate — PASS, margin +163160064 B. Vs ASSETS196 start 7612538880: -7458816 B (margin +170618880); vs ASSETS196 end 7611260928: -6180864 B (margin +169340928); vs ASSETS195 start 7621242880: -16162816 B (margin +179322880); vs ASSETS195 end 7624347648: -19267584 B (margin +182427648); vs ASSETS194 start 7628603392: -23523328 B (margin +186683392); vs TMPIMAGE201 probe 7625621504: -20541440 B (margin +183701504); vs STATUS156 start 7624822784: -19742720 B (margin +182902784). STATUS157 `STATUS157-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE203 `TMPIMAGE203-AUDIT.md` ABSENT at start+end snapshots; ASSETS196 `ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B).

All baselines margins: ASSETS196 start baseline +170618880, ASSETS196 end baseline +169340928, ASSETS195 start baseline +179322880, ASSETS195 end baseline +182427648, ASSETS194 start baseline +186683392, ASSETS194 end baseline +186167296, ASSETS193 start baseline +185278464, TMPIMAGE201 probe baseline +183701504, STATUS156 start baseline +182902784, STATUS154 start baseline +201785344; this lane start +163160064; this lane end +162803712 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7605080064 -> 7604723712 -356352 B, still PASS margin +162803712 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~163MB declining series — watch gate; briefed margin ~169MB declining series — watch gate (ASSETS196 start +170618880 / end +169340928, now down ~7.5 MB vs ASSETS196 start at start point); margin ~170MB declining series — watch gate; margin ~169MB declining series — watch gate; margin ~179MB declining series — watch gate; margin ~186MB declining series — watch gate; margin ~191MB declining series — watch gate (ASSETS193 end +191188992); this lane 7605080064 B start / 7604723712 B end, watch gate. Note start point 7605080064 comparisons: vs 196 start -7458816 B, vs 196 end -6180864 B, vs TMPIMAGE201 probe -20541440 B, vs STATUS156 start -19742720 B; within-lane delta -356352 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 196/195/194/193-end/192 continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets197-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS196 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE203/STATUS157/ASSETS196 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE201. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets197-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS196 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS196 start 12.077/13.581/12.081 (43477.996/48892.996/43491.996s); ASSETS196 end 12.076/13.580/12.080 (43472.286/48887.286/43486.286s);
at this lane start 12.047/13.552/12.051h remaining (43370.675/48785.675/43384.675s);
at this lane end 12.046/13.550/12.050h remaining (43364.958/48779.958/43378.958s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE203 sibling (this lane — `TMPIMAGE203-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE203-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS157-AUDIT.md` sibling `STATUS157-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS196-AUDIT.md` sibling `ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B).

`TMPIMAGE203-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)
`TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)
`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`STATUS157-AUDIT.md` ABSENT at start+end snapshots
`STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)
`ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)
`ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH250-AUDIT.md` ABSENT at start+end snapshots
`PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)
`PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`ASSETS197-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 159c2d4 per brief/ASSETS196 live post (token form as found `159c2d4f`) (PUSH250 may land) — start snapshot HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b confirmed briefed token; live HEAD at start snapshot 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b (token 159c2d4f, short 159c2d4, parent 36925baa; HEAD push248 record commit at snapshots, PUSH249 audit now PRESENT but its record commit not HEAD), unchanged at end snapshot 159c2d4f:
  briefed token 159c2d4f confirmed as HEAD at start and end snapshots; actual HEAD 36925baae5644921d928475fb7de253ab37776fd token 36925baa is HEAD parent, actual start/end HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b token 159c2d4f, short 159c2d4, parent 36925baae5644921d928475fb7de253ab37776fd token 36925baa, grandparent eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token eb4e9d3e.
  PUSH250 audit ABSENT at start+end snapshots and HEAD is push248 record commit; PUSH249 audit PRESENT at start+end snapshots (4426 B); PUSH248 audit PRESENT at start+end snapshots (4507 B); PUSH247 audit PRESENT at start+end snapshots (4495 B); PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH243 audit PRESENT at start+end snapshots; PUSH250 may land (record commit may land after push250 record audit).
  `PUSH250-AUDIT.md` `PUSH250-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH249-AUDIT.md` `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B).
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B).
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets197-snapshot.log`): HEAD_SHORT 159c2d4, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, parent `36925baae5644921d928475fb7de253ab37776fd` (token 36925baa, short 36925ba), grandparent `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token eb4e9d3e, short eb4e9d3), subject `work: push248 record, status155, release149, health175, assets162, tmpimage150`.

- Recorded end snapshot (`logs/phase-assets197-snapshot-end.log`): HEAD_SHORT 159c2d4, token 159c2d4f, token 159c2d4, token 36925baa, token 36925ba, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, HEAD_FULL `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, parent `36925baae5644921d928475fb7de253ab37776fd` (token 36925baa), grandparent `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token eb4e9d3e), subject `work: push248 record, status155, release149, health175, assets162, tmpimage150`. HEAD UNCHANGED between formal start and end snapshots (159c2d4f at start and end; PUSH250 may land):

ANC0 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b 36925baae5644921d928475fb7de253ab37776fd work: push248 record, status155, release149, health175, assets162, tmpimage150
ANC1 36925baae5644921d928475fb7de253ab37776fd eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef work: push247 record, status154, release148, health174, assets161, tmpimage149
ANC2 eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef 80fde4b4462bc844b062c417a60634980ff70c55 work: push246 record, status153, release147, health173, assets160, tmpimage148
ANC3 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push245 record, status152, release146, health172, assets159, tmpimage147
ANC4 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push244 record, status151, release145, health171, assets158, tmpimage146
ANC5 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push243 record, status150, release144, health170, assets157, tmpimage145

- HEAD actual: 159c2d4f at start snapshot and 159c2d4f at end snapshot — start full 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b verified above; end full 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b verified above; tokens 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b, 159c2d4f, 159c2d4, 36925baae5644921d928475fb7de253ab37776fd, 36925baa, 36925ba, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc carried; briefed token 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b found as HEAD at start+end snapshots.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH250 record bundle lands after end snapshot it will show there.

PUSH250 may land note: `PUSH250-AUDIT.md` ABSENT at start+end snapshots and HEAD is push248 record commit; `PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B); `PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B); `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B); `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B); `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B); `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B); PUSH250 record commit not yet HEAD at end snapshot (HEAD now 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b full as found, briefed 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b token form as found 159c2d4f is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (159c2d4f token form as found briefed, 159c2d4f actual HEAD start/end, 36925baa actual HEAD parent, parent and ancestor chain + full forms).

PUSH250 may land note carried for continuity.
PUSH249 may land note carried for continuity.
PUSH248 may land note carried for continuity.
PUSH247 may land note carried for continuity.
PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets197.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7605080064`, gate 7441920000 + margin 163160064 + arithmetic 7605080064-7441920000=163160064 + PASS, end DF 7604723712 delta -356352 + arithmetic 7604723712-7605080064=-356352 + end margin 162803712, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b actual HEAD token + 159c2d4f token + 159c2d4 token + 36925baae5644921d928475fb7de253ab37776fd briefed-parent token + 36925baa token + 36925ba token + eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token + eb4e9d3e token + eb4e9d3 token + 80fde4b4462bc844b062c417a60634980ff70c55 token + 80fde4b4 token + 80fde4b token + ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token + ceb62d36 token + ceb62d3 token + 49b2ba07352a89f295970abaac9808fe93c69c1d token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH250 may land + PUSH249 may land + PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets197-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets197/seed-audit.md`, df token flipped DF_FREE 7605080064 to DF_FREE 7605080065, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets197-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets197-harness-postclean.log`), seed FAIL (`logs/phase-assets197-seed-postclean.log`), scratch absent verified (`logs/phase-assets197-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets197-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets197.py`, `logs/phase-assets197-*.log`.
