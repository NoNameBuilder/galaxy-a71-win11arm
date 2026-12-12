# ASSETS187 audit — disk + out/ assets snapshot #187 (report only)

Lane ASSETS187. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets187/` (removed at end, verified absent).
Logs: `logs/phase-assets187-*.log`. Harness: `scripts/test-assets187.py`.

Sources read: `ASSETS186-AUDIT.md` (DF 7679201280->7678386176, HEAD 1697f04e PUSH241),
`TMPIMAGE193-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE193-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS149-AUDIT.md` sibling snapshot-or-absent (`STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets187-snapshot.log`, rc0, scratch `tmp/phase-assets187/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets187-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets187-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:06:04.285776+02:00 start, 2026-12-12T08:06:08.137813+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS186: TMPIMAGE193-AUDIT.md ABSENT at start+end snapshots (new sibling expected, not yet landed); STATUS149-AUDIT.md PRESENT at start+end snapshots (54419 B) (was ABSENT at ASSETS186 snapshots, now landed); STATUS148-AUDIT.md PRESENT at start+end snapshots (53665 B); ASSETS186-AUDIT.md PRESENT at start+end snapshots (24125 B) (was ABSENT at ASSETS186 snapshots, this lane is #187); PUSH242-AUDIT.md ABSENT at start+end snapshots; PUSH241-AUDIT.md PRESENT at start+end snapshots (4493 B); HEAD brief-expected token 1697f04e (token form as found 1697f04e, full 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1) -> start snapshot actual full 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 (token 1697f04e, parent d9d4d043; HEAD still push240 record); end snapshot actual same 1697f04e unchanged (PUSH242 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS186/TMPIMAGE192; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets187-snapshot.log`):
DF_FREE 7667908608

Arithmetic: 7667908608-7441920000=225988608
Arithmetic: 7671705600-7667908608=3796992
Arithmetic: 7671705600-7441920000=229785600
Arithmetic: 7667908608-7679201280=-11292672
Arithmetic: 7667908608-7678386176=-10477568
Arithmetic: 7667908608-7686791168=-18882560
Arithmetic: 7667908608-7683870720=-15962112
Arithmetic: 7667908608-7687168000=-19259392
Arithmetic: 7667908608-7685918720=-18010112
Arithmetic: 7667908608-7696945152=-29036544
Arithmetic: 7667908608-7696883712=-28975104
Arithmetic: 7667908608-7700709376=-32800768
Arithmetic: 7667908608-7702908928=-35000320
Arithmetic: 7667908608-7678676992=-10768384
Arithmetic: 7667908608-7659601920=8306688
Arithmetic: 7667908608-7696777216=-28868608
Arithmetic: 7667908608-7688757248=-20848640
Arithmetic: 7667908608-7702106112=-34197504
Arithmetic: 7667908608-7712190464=-44281856
Arithmetic: 7688757248-7441920000=246837248
Arithmetic: 7696777216-7441920000=254857216
Arithmetic: 7678676992-7441920000=236756992
Arithmetic: 356787644-356787644=0

| ASSETS187 now (start snapshot) | 7667908608 | — |
| ASSETS187 end snapshot | 7671705600 | 3796992 |
| ASSETS187 vs ASSETS186 start baseline | 7679201280 | -11292672 |
| ASSETS187 vs ASSETS186 end baseline | 7678386176 | -10477568 |
| ASSETS187 vs ASSETS185 start baseline | 7686791168 | -18882560 |
| ASSETS187 vs ASSETS185 end baseline | 7683870720 | -15962112 |
| ASSETS187 vs ASSETS184 start baseline | 7687168000 | -19259392 |
| ASSETS187 vs ASSETS184 end baseline | 7685918720 | -18010112 |
| ASSETS187 vs ASSETS183 start baseline | 7696945152 | -29036544 |
| ASSETS187 vs ASSETS183 end baseline | 7696883712 | -28975104 |
| ASSETS187 vs ASSETS182 start/end baseline | 7700709376/7702908928 | -32800768/-35000320 |
| ASSETS187 vs TMPIMAGE192 probe baseline | 7678676992 | -10768384 |
| ASSETS187 vs TMPIMAGE191 probe baseline | 7659601920 | 8306688 |
| ASSETS187 vs STATUS147 start baseline | 7696777216 | -28868608 |
| ASSETS187 vs TMPIMAGE190 probe baseline | 7688757248 | -20848640 |
| ASSETS187 vs TMPIMAGE189 probe baseline | 7702106112 | -34197504 |
| ASSETS187 vs TMPIMAGE188 probe baseline | 7712190464 | -44281856 |
| Build gate | 7441920000 | 225988608 margin now |

Gate verdict: live free 7667908608 B ≥ 7441920000 B build gate — PASS, margin +225988608 B. Vs ASSETS186 start 7679201280: -11292672 B (margin +237281280); vs ASSETS186 end 7678386176: -10477568 B (margin +236466176); vs ASSETS185 start 7686791168: -18882560 B (margin +244871168); vs TMPIMAGE192 probe 7678676992: -10768384 B (margin +236756992); vs TMPIMAGE191 probe 7659601920: 8306688 B (margin +217681920); vs STATUS147 start 7696777216: -28868608 B (margin +254857216); vs TMPIMAGE190 probe 7688757248: -20848640 B (margin +246837248). STATUS149 `STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B); TMPIMAGE193 `TMPIMAGE193-AUDIT.md` ABSENT at start+end snapshots; ASSETS186 `ASSETS186-AUDIT.md` PRESENT at start+end snapshots (24125 B).

All baselines margins: ASSETS186 start baseline +237281280, ASSETS186 end baseline +236466176, ASSETS185 start baseline +244871168, ASSETS185 end baseline +241950720, ASSETS184 start baseline +245248000, ASSETS184 end baseline +243998720, ASSETS183 start baseline +255025152, ASSETS183 end baseline +254963712, ASSETS182 start baseline +258789376, ASSETS182 end baseline +260988928, TMPIMAGE192 probe baseline +236756992, TMPIMAGE191 probe baseline +217681920, STATUS147 start baseline +254857216, TMPIMAGE190 probe baseline +246837248, TMPIMAGE189 probe baseline +260186112, TMPIMAGE188 probe baseline +270270464; this lane start +225988608; this lane end +229785600 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7667908608 -> 7671705600 3796992 B, still PASS margin +229785600 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~226MB declining series — watch gate; margin ~237MB declining series — watch gate; margin ~236MB declining series — watch gate; margin ~244MB declining series — watch gate; ASSETS186 start +237281280 (~237MB declining series — watch gate) / end +236466176 (~236MB); this lane 7667908608 B start / 7671705600 B end, watch gate. Note start point 7667908608 comparisons: vs 186 start -11292672 B, vs 186 end -10477568 B, vs TMPIMAGE192 probe -10768384 B, vs TMPIMAGE191 probe 8306688 B, vs STATUS147 start -28868608 B, vs TMPIMAGE190 probe -20848640 B; within-lane delta 3796992 B, volatility dominates single points — watch gate. Margin fell ~11.3 MB vs ASSETS186 start in one cycle but end margin 229785600 B; gate still PASS but declining series continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets187-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS186 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE193/STATUS149/ASSETS186 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE192. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets187-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS186 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS186 start 12.377/13.881/12.381; ASSETS186 end 12.375/13.879/12.379; TMPIMAGE192 probe 12.405/13.909/12.409 carried; ASSETS185 start 12.423/13.927/12.427 carried; ASSETS185 end 12.414/13.918/12.418 carried;
at this lane start 12.342/13.847/12.346h remaining (44432/49847/44446s);
at this lane end 12.341/13.846/12.345h remaining (44428/49843/44442s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE193 sibling (this lane — `TMPIMAGE193-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE193-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS149-AUDIT.md` sibling `STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B).
`ASSETS186-AUDIT.md` sibling `ASSETS186-AUDIT.md` PRESENT at start+end snapshots (24125 B).

`TMPIMAGE193-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE192-AUDIT.md` PRESENT at start+end snapshots (21565 B)
`TMPIMAGE191-AUDIT.md` PRESENT at start+end snapshots (21409 B)
`TMPIMAGE190-AUDIT.md` PRESENT at start+end snapshots (20964 B)
`TMPIMAGE189-AUDIT.md` PRESENT at start+end snapshots (20744 B)
`TMPIMAGE188-AUDIT.md` PRESENT at start+end snapshots (20430 B)
`TMPIMAGE187-AUDIT.md` PRESENT at start+end snapshots (20540 B)
`TMPIMAGE186-AUDIT.md` PRESENT at start+end snapshots (20638 B)
`STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B)
`STATUS148-AUDIT.md` PRESENT at start+end snapshots (53665 B)
`STATUS147-AUDIT.md` PRESENT at start+end snapshots (56031 B)
`STATUS146-AUDIT.md` PRESENT at start+end snapshots (56077 B)
`STATUS145-AUDIT.md` PRESENT at start+end snapshots (54337 B)
`STATUS144-AUDIT.md` PRESENT at start+end snapshots (52031 B)
`ASSETS186-AUDIT.md` PRESENT at start+end snapshots (24125 B)
`ASSETS185-AUDIT.md` PRESENT at start+end snapshots (23099 B)
`ASSETS184-AUDIT.md` PRESENT at start+end snapshots (22174 B)
`ASSETS183-AUDIT.md` PRESENT at start+end snapshots (22253 B)
`ASSETS182-AUDIT.md` PRESENT at start+end snapshots (20987 B)
`ASSETS181-AUDIT.md` PRESENT at start+end snapshots (19737 B)
`ASSETS180-AUDIT.md` PRESENT at start+end snapshots (19325 B)
`ASSETS179-AUDIT.md` PRESENT at start+end snapshots (19017 B)
`ASSETS178-AUDIT.md` PRESENT at start+end snapshots (19340 B)
`PUSH242-AUDIT.md` ABSENT at start+end snapshots
`PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B)
`PUSH240-AUDIT.md` PRESENT at start+end snapshots (4216 B)
`PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B)
`PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B)
`PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B)
`PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B)
`PUSH235-AUDIT.md` PRESENT at start+end snapshots (4574 B)
`ASSETS187-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 per brief/ASSETS186 (token form as found `1697f04e`) (PUSH242 may land) — live HEAD at start snapshot 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 (token 1697f04e, short 1697f04, parent d9d4d043; HEAD now push240 record), unchanged at end snapshot 1697f04e:
  briefed token 1697f04e confirmed as actual HEAD; actual HEAD 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token 1697f04e, parent d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token d9d4d043, grandparent 922e45fc4ac9995de5bff6fe60388457b6404590 token 922e45fc.
  PUSH242 audit ABSENT at start+end snapshots and HEAD is push240 record; PUSH241 audit PRESENT at start+end snapshots; PUSH240 audit PRESENT at start+end snapshots; PUSH239 audit PRESENT at start+end snapshots; PUSH238 audit PRESENT at start+end snapshots; PUSH242 may land (record commit may land after push242 record audit).
  `PUSH239-AUDIT.md` `PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B).
  `PUSH240-AUDIT.md` `PUSH240-AUDIT.md` PRESENT at start+end snapshots (4216 B).
  `PUSH241-AUDIT.md` `PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B).
  `PUSH242-AUDIT.md` `PUSH242-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH238-AUDIT.md` `PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B).
  `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets187-snapshot.log`): HEAD_SHORT 1697f04, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, token 7d53cd4c, token 7d53cd4, token a3078cf8, token a3078cf, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, parent `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token d9d4d043, short d9d4d04), grandparent `922e45fc4ac9995de5bff6fe60388457b6404590` (token 922e45fc, short 922e45f), subject `work: push240 record, status147, release141, health167, assets154, tmpimage142`.

- Recorded end snapshot (`logs/phase-assets187-snapshot-end.log`): HEAD_SHORT 1697f04, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, token 7d53cd4c, token 7d53cd4, token a3078cf8, token a3078cf, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, parent `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token d9d4d043), grandparent `922e45fc4ac9995de5bff6fe60388457b6404590` (token 922e45fc), subject `work: push240 record, status147, release141, health167, assets154, tmpimage142`. HEAD UNCHANGED between formal start and end snapshots (1697f04e at start and end; PUSH242 may land):

ANC0 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca work: push240 record, status147, release141, health167, assets154, tmpimage142
ANC1 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca 922e45fc4ac9995de5bff6fe60388457b6404590 work: push239 record, status146, release140, health166, assets153, tmpimage141
ANC2 922e45fc4ac9995de5bff6fe60388457b6404590 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f work: push238 record, status145, release139, health165, assets152, tmpimage140
ANC3 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f a3078cf82f89862211c657b8a780f5773d711774 work: push237 record, status144, release138, health164, assets151, tmpimage139

- HEAD actual: 1697f04e at start snapshot and 1697f04e at end snapshot — start full 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 verified above; end full 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 verified above; tokens 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc4ac9995de5bff6fe60388457b6404590, 922e45fc, 922e45f, 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f, 7d53cd4c, 7d53cd4, a3078cf82f89862211c657b8a780f5773d711774, a3078cf8, a3078cf, 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, 9f6aa7f4, 9f6aa7f, 106f87e2628c54c5cf884cc8444c5c431adb8d8d, 106f87e2, 106f87e, 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, 2e7d736e, 2e7d736, a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a, 48d610439d81755b8c3f5e5fc09e04e59b72aecb, 48d61043, 48d6104, e4a84422b318396791844ca5145c050a64f6d06d, e4a84422, e4a8442 carried; briefed token 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 confirmed as actual HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH242 record bundle lands after end snapshot it will show there.

PUSH242 may land note: `PUSH242-AUDIT.md` ABSENT at start+end snapshots and HEAD is push240 record; `PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B); `PUSH240-AUDIT.md` PRESENT at start+end snapshots (4216 B); `PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B); `PUSH238-AUDIT.md` `PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B); `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B); PUSH242 record commit not yet HEAD at end snapshot (HEAD now 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 full as found, briefed 1697f04e token form as found is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (1697f04e token form as found briefed, 1697f04e actual HEAD start/end, d9d4d043 actual HEAD parent, parent and ancestor chain + full forms).

PUSH242 may land note carried for continuity.
PUSH241 may land note carried for continuity.
PUSH240 may land note carried for continuity.
PUSH239 may land note carried for continuity.
PUSH238 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets187.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7667908608`, gate 7441920000 + margin 225988608 + arithmetic 7667908608-7441920000=225988608 + PASS, end DF 7671705600 delta 3796992 + arithmetic 7671705600-7667908608=3796992 + end margin 229785600, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 full HEAD actual token + 1697f04e token + 1697f04 token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca parent token + d9d4d043 token + d9d4d04 token + 922e45fc4ac9995de5bff6fe60388457b6404590 token + 922e45fc token + 922e45f token + 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f token + 7d53cd4c token + 7d53cd4 token + a3078cf82f89862211c657b8a780f5773d711774 token + a3078cf8 token + a3078cf token + 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 token + 9f6aa7f4 token + 9f6aa7f token + 106f87e2628c54c5cf884cc8444c5c431adb8d8d token + 106f87e2 token + 106f87e token + 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f token + 2e7d736e token + 2e7d736 token + a2aa749d164da4df6faaab91f65fe6ef3becaf55 token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 48d610439d81755b8c3f5e5fc09e04e59b72aecb token + 48d61043 token + e4a84422 token, PUSH242 may land + PUSH241 may land + PUSH240 may land + PUSH239 may land + PUSH238 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets187-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets187/seed-audit.md`, df token flipped DF_FREE 7667908608 to DF_FREE 7667908609, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets187-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets187-harness-postclean.log`), seed FAIL (`logs/phase-assets187-seed-postclean.log`), scratch absent verified (`logs/phase-assets187-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets187-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets187.py`, `logs/phase-assets187-*.log`.
