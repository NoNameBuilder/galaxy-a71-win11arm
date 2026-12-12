# ASSETS188 audit — disk + out/ assets snapshot #188 (report only)

Lane ASSETS188. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets188/` (removed at end, verified absent).
Logs: `logs/phase-assets188-*.log`. Harness: `scripts/test-assets188.py`.

Sources read: `ASSETS187-AUDIT.md` (DF 7667908608->7671705600, HEAD snapshot 1697f04e / harness live d7cae82),
`TMPIMAGE194-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS150-AUDIT.md` sibling snapshot-or-absent (`STATUS150-AUDIT.md` PRESENT at start+end snapshots (53413 B start, 53495 B end)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets188-snapshot.log`, rc0, scratch `tmp/phase-assets188/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets188-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets188-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:08:50.819888+02:00 start, 2026-12-12T08:08:58.642167+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS187: TMPIMAGE194-AUDIT.md PRESENT at start+end snapshots (21541 B) (new sibling, landed); TMPIMAGE193-AUDIT.md PRESENT at start+end snapshots (21579 B) (was ABSENT at ASSETS187 snapshots, now landed); STATUS150-AUDIT.md PRESENT at start+end snapshots (53413 B start, 53495 B end) (was ABSENT at TMPIMAGE194 probe, now landed; size grew 53413->53495 B within lane, concurrent lane writing); STATUS149-AUDIT.md PRESENT at start+end snapshots (54419 B); ASSETS187-AUDIT.md PRESENT at start+end snapshots (24829 B) (was ABSENT at ASSETS187 snapshots, this lane is #188); PUSH243-AUDIT.md ABSENT at start+end snapshots; PUSH242-AUDIT.md PRESENT at start+end snapshots (4395 B) (was ABSENT at ASSETS187 snapshots, now landed); PUSH241-AUDIT.md PRESENT at start+end snapshots (4493 B); HEAD brief-expected token d7cae82 (token form as found d7cae828, full d7cae828732e1e0595b637fa171eeadd80a7375a) -> start snapshot actual full d7cae828732e1e0595b637fa171eeadd80a7375a (token d7cae828, parent 1697f04e; HEAD still push241 record); end snapshot actual same d7cae828 unchanged (PUSH242/PUSH243 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; STATUS150-AUDIT.md size 53413 B start -> 53495 B end; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS187/TMPIMAGE194; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets188-snapshot.log`):
DF_FREE 7663484928

Arithmetic: 7663484928-7441920000=221564928
Arithmetic: 7662034944-7663484928=-1449984
Arithmetic: 7662034944-7441920000=220114944
Arithmetic: 7663484928-7667908608=-4423680
Arithmetic: 7663484928-7671705600=-8220672
Arithmetic: 7663484928-7679201280=-15716352
Arithmetic: 7663484928-7678386176=-14901248
Arithmetic: 7663484928-7686791168=-23306240
Arithmetic: 7663484928-7683870720=-20385792
Arithmetic: 7663484928-7687168000=-23683072
Arithmetic: 7663484928-7685918720=-22433792
Arithmetic: 7663484928-7696945152=-33460224
Arithmetic: 7663484928-7696883712=-33398784
Arithmetic: 7663484928-7700709376=-37224448
Arithmetic: 7663484928-7702908928=-39424000
Arithmetic: 7663484928-7678676992=-15192064
Arithmetic: 7663484928-7659601920=3883008
Arithmetic: 7663484928-7668420608=-4935680
Arithmetic: 7663484928-7696777216=-33292288
Arithmetic: 7663484928-7688757248=-25272320
Arithmetic: 7663484928-7702106112=-38621184
Arithmetic: 7663484928-7712190464=-48705536
Arithmetic: 7688757248-7441920000=246837248
Arithmetic: 7696777216-7441920000=254857216
Arithmetic: 7678676992-7441920000=236756992
Arithmetic: 356787644-356787644=0

| ASSETS188 now (start snapshot) | 7663484928 | — |
| ASSETS188 end snapshot | 7662034944 | -1449984 |
| ASSETS188 vs ASSETS187 start baseline | 7667908608 | -4423680 |
| ASSETS188 vs ASSETS187 end baseline | 7671705600 | -8220672 |
| ASSETS188 vs ASSETS186 start baseline | 7679201280 | -15716352 |
| ASSETS188 vs ASSETS186 end baseline | 7678386176 | -14901248 |
| ASSETS188 vs ASSETS185 start baseline | 7686791168 | -23306240 |
| ASSETS188 vs ASSETS185 end baseline | 7683870720 | -20385792 |
| ASSETS188 vs ASSETS184 start baseline | 7687168000 | -23683072 |
| ASSETS188 vs ASSETS184 end baseline | 7685918720 | -22433792 |
| ASSETS188 vs ASSETS183 start baseline | 7696945152 | -33460224 |
| ASSETS188 vs ASSETS183 end baseline | 7696883712 | -33398784 |
| ASSETS188 vs ASSETS182 start/end baseline | 7700709376/7702908928 | -37224448/-39424000 |
| ASSETS188 vs TMPIMAGE192 probe baseline | 7678676992 | -15192064 |
| ASSETS188 vs TMPIMAGE191 probe baseline | 7659601920 | 3883008 |
| ASSETS188 vs TMPIMAGE194 probe baseline | 7668420608 | -4935680 |
| ASSETS188 vs STATUS147 start baseline | 7696777216 | -33292288 |
| ASSETS188 vs TMPIMAGE190 probe baseline | 7688757248 | -25272320 |
| ASSETS188 vs TMPIMAGE189 probe baseline | 7702106112 | -38621184 |
| ASSETS188 vs TMPIMAGE188 probe baseline | 7712190464 | -48705536 |
| Build gate | 7441920000 | 221564928 margin now |

Gate verdict: live free 7663484928 B ≥ 7441920000 B build gate — PASS, margin +221564928 B. Vs ASSETS187 start 7667908608: -4423680 B (margin +225988608); vs ASSETS187 end 7671705600: -8220672 B (margin +229785600); vs ASSETS186 start 7679201280: -15716352 B (margin +237281280); vs TMPIMAGE194 probe 7668420608: -4935680 B (margin +226500608); vs TMPIMAGE192 probe 7678676992: -15192064 B (margin +236756992); vs TMPIMAGE191 probe 7659601920: 3883008 B (margin +217681920); vs STATUS147 start 7696777216: -33292288 B (margin +254857216); vs TMPIMAGE190 probe 7688757248: -25272320 B (margin +246837248). STATUS150 `STATUS150-AUDIT.md` PRESENT at start+end snapshots (53413 B start, 53495 B end); TMPIMAGE194 `TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B); ASSETS187 `ASSETS187-AUDIT.md` PRESENT at start+end snapshots (24829 B).

All baselines margins: ASSETS187 start baseline +225988608, ASSETS187 end baseline +229785600, ASSETS186 start baseline +237281280, ASSETS186 end baseline +236466176, ASSETS185 start baseline +244871168, ASSETS185 end baseline +241950720, ASSETS184 start baseline +245248000, ASSETS184 end baseline +243998720, ASSETS183 start baseline +255025152, ASSETS183 end baseline +254963712, ASSETS182 start baseline +258789376, ASSETS182 end baseline +260988928, TMPIMAGE194 probe baseline +226500608, TMPIMAGE192 probe baseline +236756992, TMPIMAGE191 probe baseline +217681920, STATUS147 start baseline +254857216, TMPIMAGE190 probe baseline +246837248, TMPIMAGE189 probe baseline +260186112, TMPIMAGE188 probe baseline +270270464; this lane start +221564928; this lane end +220114944 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7663484928 -> 7662034944 -1449984 B, still PASS margin +220114944 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~222MB declining series — watch gate; margin ~226MB declining series — watch gate; margin ~229MB declining series — watch gate; margin ~237MB declining series — watch gate; margin ~236MB declining series — watch gate; margin ~244MB declining series — watch gate; ASSETS187 start +225988608 (~226MB declining series — watch gate) / end +229785600 (~229MB); this lane 7663484928 B start / 7662034944 B end, watch gate. Note start point 7663484928 comparisons: vs 187 start -4423680 B, vs 187 end -8220672 B, vs TMPIMAGE194 probe -4935680 B, vs TMPIMAGE192 probe -15192064 B, vs TMPIMAGE191 probe 3883008 B, vs STATUS147 start -33292288 B, vs TMPIMAGE190 probe -25272320 B; within-lane delta -1449984 B, volatility dominates single points — watch gate. Margin fell ~4.4 MB vs ASSETS187 start in one cycle but end margin 220114944 B; gate still PASS but declining series continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets188-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS187 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE194/STATUS150/ASSETS187 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE194. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets188-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS187 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS187 start 12.342/13.847/12.346 (44432/49847/44446s); ASSETS187 end 12.341/13.846/12.345 (44428/49843/44442s); TMPIMAGE194 probe 12.323/13.827/12.327 carried; ASSETS186 start 12.377/13.881/12.381 carried; ASSETS186 end 12.375/13.879/12.379 carried;
at this lane start 12.296/13.800/12.300h remaining (44266/49681/44280s);
at this lane end 12.294/13.798/12.298h remaining (44258/49673/44272s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE194 sibling (this lane — `TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE194-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS150-AUDIT.md` sibling `STATUS150-AUDIT.md` PRESENT at start+end snapshots (53413 B start, 53495 B end).
`ASSETS187-AUDIT.md` sibling `ASSETS187-AUDIT.md` PRESENT at start+end snapshots (24829 B).

`TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)
`TMPIMAGE193-AUDIT.md` PRESENT at start+end snapshots (21579 B)
`TMPIMAGE192-AUDIT.md` PRESENT at start+end snapshots (21565 B)
`TMPIMAGE191-AUDIT.md` PRESENT at start+end snapshots (21409 B)
`TMPIMAGE190-AUDIT.md` PRESENT at start+end snapshots (20964 B)
`TMPIMAGE189-AUDIT.md` PRESENT at start+end snapshots (20744 B)
`TMPIMAGE188-AUDIT.md` PRESENT at start+end snapshots (20430 B)
`TMPIMAGE187-AUDIT.md` PRESENT at start+end snapshots (20540 B)
`TMPIMAGE186-AUDIT.md` PRESENT at start+end snapshots (20638 B)
`STATUS150-AUDIT.md` PRESENT at start+end snapshots (53413 B start, 53495 B end)
`STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B)
`STATUS148-AUDIT.md` PRESENT at start+end snapshots (53665 B)
`STATUS147-AUDIT.md` PRESENT at start+end snapshots (56031 B)
`STATUS146-AUDIT.md` PRESENT at start+end snapshots (56077 B)
`STATUS145-AUDIT.md` PRESENT at start+end snapshots (54337 B)
`STATUS144-AUDIT.md` PRESENT at start+end snapshots (52031 B)
`ASSETS187-AUDIT.md` PRESENT at start+end snapshots (24829 B)
`ASSETS186-AUDIT.md` PRESENT at start+end snapshots (24125 B)
`ASSETS185-AUDIT.md` PRESENT at start+end snapshots (23099 B)
`ASSETS184-AUDIT.md` PRESENT at start+end snapshots (22174 B)
`ASSETS183-AUDIT.md` PRESENT at start+end snapshots (22253 B)
`ASSETS182-AUDIT.md` PRESENT at start+end snapshots (20987 B)
`ASSETS181-AUDIT.md` PRESENT at start+end snapshots (19737 B)
`ASSETS180-AUDIT.md` PRESENT at start+end snapshots (19325 B)
`PUSH243-AUDIT.md` ABSENT at start+end snapshots
`PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B)
`PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B)
`PUSH240-AUDIT.md` PRESENT at start+end snapshots (4216 B)
`PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B)
`PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B)
`PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B)
`PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B)
`ASSETS188-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD d7cae828732e1e0595b637fa171eeadd80a7375a per brief/ASSETS187 harness live (token form as found `d7cae828`) (PUSH242/PUSH243 may land) — live HEAD at start snapshot d7cae828732e1e0595b637fa171eeadd80a7375a (token d7cae828, short d7cae82, parent 1697f04e; HEAD now push241 record), unchanged at end snapshot d7cae828:
  briefed token d7cae828 confirmed as actual HEAD; actual HEAD d7cae828732e1e0595b637fa171eeadd80a7375a token d7cae828, parent 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token 1697f04e, grandparent d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token d9d4d043.
  PUSH243 audit ABSENT at start+end snapshots and HEAD is push241 record; PUSH242 audit PRESENT at start+end snapshots; PUSH241 audit PRESENT at start+end snapshots; PUSH240 audit PRESENT at start+end snapshots; PUSH239 audit PRESENT at start+end snapshots; PUSH242/PUSH243 may land (record commit may land after push242/push243 record audit).
  `PUSH243-AUDIT.md` `PUSH243-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH242-AUDIT.md` `PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B).
  `PUSH241-AUDIT.md` `PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B).
  `PUSH240-AUDIT.md` `PUSH240-AUDIT.md` PRESENT at start+end snapshots (4216 B).
  `PUSH239-AUDIT.md` `PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B).
  `PUSH238-AUDIT.md` `PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B).
  `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets188-snapshot.log`): HEAD_SHORT d7cae82, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, token 7d53cd4c, token 7d53cd4, token a3078cf8, token a3078cf, HEAD_FULL `d7cae828732e1e0595b637fa171eeadd80a7375a`, parent `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token 1697f04e, short 1697f04), grandparent `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token d9d4d043, short d9d4d04), subject `work: push241 record, status148, release142, health168, assets155, tmpimage143`.

- Recorded end snapshot (`logs/phase-assets188-snapshot-end.log`): HEAD_SHORT d7cae82, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, token 7d53cd4c, token 7d53cd4, token a3078cf8, token a3078cf, HEAD_FULL `d7cae828732e1e0595b637fa171eeadd80a7375a`, parent `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token 1697f04e), grandparent `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token d9d4d043), subject `work: push241 record, status148, release142, health168, assets155, tmpimage143`. HEAD UNCHANGED between formal start and end snapshots (d7cae828 at start and end; PUSH242/PUSH243 may land):

ANC0 d7cae828732e1e0595b637fa171eeadd80a7375a 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 work: push241 record, status148, release142, health168, assets155, tmpimage143
ANC1 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca work: push240 record, status147, release141, health167, assets154, tmpimage142
ANC2 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca 922e45fc4ac9995de5bff6fe60388457b6404590 work: push239 record, status146, release140, health166, assets153, tmpimage141
ANC3 922e45fc4ac9995de5bff6fe60388457b6404590 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f work: push238 record, status145, release139, health165, assets152, tmpimage140
ANC4 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f a3078cf82f89862211c657b8a780f5773d711774 work: push237 record, status144, release138, health164, assets151, tmpimage139

- HEAD actual: d7cae828 at start snapshot and d7cae828 at end snapshot — start full d7cae828732e1e0595b637fa171eeadd80a7375a verified above; end full d7cae828732e1e0595b637fa171eeadd80a7375a verified above; tokens d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc4ac9995de5bff6fe60388457b6404590, 922e45fc, 922e45f, 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f, 7d53cd4c, 7d53cd4, a3078cf82f89862211c657b8a780f5773d711774, a3078cf8, a3078cf, 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, 9f6aa7f4, 9f6aa7f, 106f87e2628c54c5cf884cc8444c5c431adb8d8d, 106f87e2, 106f87e, 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, 2e7d736e, 2e7d736, a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a, 48d610439d81755b8c3f5e5fc09e04e59b72aecb, 48d61043, 48d6104, e4a84422b318396791844ca5145c050a64f6d06d, e4a84422, e4a8442 carried; briefed token d7cae828732e1e0595b637fa171eeadd80a7375a confirmed as actual HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH242/PUSH243 record bundle lands after end snapshot it will show there.

PUSH242/PUSH243 may land note: `PUSH243-AUDIT.md` ABSENT at start+end snapshots and HEAD is push241 record; `PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B); `PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B); `PUSH240-AUDIT.md` PRESENT at start+end snapshots (4216 B); `PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B); `PUSH238-AUDIT.md` `PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B); `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B); PUSH242/PUSH243 record commit not yet HEAD at end snapshot (HEAD now d7cae828732e1e0595b637fa171eeadd80a7375a full as found, briefed d7cae828 token form as found is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (d7cae828 token form as found briefed, d7cae828 actual HEAD start/end, 1697f04e actual HEAD parent, parent and ancestor chain + full forms).

PUSH243 may land note carried for continuity.
PUSH242 may land note carried for continuity.
PUSH241 may land note carried for continuity.
PUSH240 may land note carried for continuity.
PUSH239 may land note carried for continuity.
PUSH238 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets188.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7663484928`, gate 7441920000 + margin 221564928 + arithmetic 7663484928-7441920000=221564928 + PASS, end DF 7662034944 delta -1449984 + arithmetic 7662034944-7663484928=-1449984 + end margin 220114944, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, d7cae828732e1e0595b637fa171eeadd80a7375a full HEAD actual token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 parent token + 1697f04e token + 1697f04 token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + d9d4d043 token + d9d4d04 token + 922e45fc4ac9995de5bff6fe60388457b6404590 token + 922e45fc token + 922e45f token + 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f token + 7d53cd4c token + 7d53cd4 token + a3078cf82f89862211c657b8a780f5773d711774 token + a3078cf8 token + a3078cf token + 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 token + 9f6aa7f4 token + 9f6aa7f token + 106f87e2628c54c5cf884cc8444c5c431adb8d8d token + 106f87e2 token + 106f87e token + 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f token + 2e7d736e token + 2e7d736 token + a2aa749d164da4df6faaab91f65fe6ef3becaf55 token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 48d610439d81755b8c3f5e5fc09e04e59b72aecb token + 48d61043 token + e4a84422 token, PUSH243 may land + PUSH242 may land + PUSH241 may land + PUSH240 may land + PUSH239 may land + PUSH238 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets188-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets188/seed-audit.md`, df token flipped DF_FREE 7663484928 to DF_FREE 7663484929, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets188-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets188-harness-postclean.log`), seed FAIL (`logs/phase-assets188-seed-postclean.log`), scratch absent verified (`logs/phase-assets188-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets188-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets188.py`, `logs/phase-assets188-*.log`.
