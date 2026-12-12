# ASSETS193 audit — disk + out/ assets snapshot #193 (report only)

Lane ASSETS193. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets193/` (removed at end, verified absent).
Logs: `logs/phase-assets193-*.log`. Harness: `scripts/test-assets193.py`.

Sources read: `ASSETS192-AUDIT.md` (DF 7637557248->7637458944, HEAD 80fde4b4 PUSH246),
`TMPIMAGE199-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS154-AUDIT.md` sibling snapshot-or-absent (`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B); was ABSENT at ASSETS192 start+end snapshots, now present).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets193-snapshot.log`, rc0, scratch `tmp/phase-assets193/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets193-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets193-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:17:58.319146+02:00 start, 2026-12-12T08:18:07.775227+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS192: TMPIMAGE199-AUDIT.md PRESENT at start+end snapshots (22768 B) (new sibling, landed); STATUS154-AUDIT.md PRESENT at start+end snapshots (54695 B) (was ABSENT at ASSETS192 snapshots, now present); PUSH247-AUDIT.md ABSENT at start+end snapshots; PUSH248-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected token 80fde4b4 (token form as found 80fde4b4, short 80fde4b, full 80fde4b4462bc844b062c417a60634980ff70c55 via git rev-parse) -> start snapshot actual full 80fde4b4462bc844b062c417a60634980ff70c55 (token 80fde4b4, short 80fde4b, same; HEAD now push245 record/PUSH246 commit, PUSH247 may land note); end snapshot actual same 80fde4b4 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS192/TMPIMAGE199/STATUS154; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets193-snapshot.log`):
DF_FREE 7627198464
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469172305920 7626158080 / (1040384 B below statvfs record, volatile/reserved accounting; statvfs token governs this lane as ASSETS192 method).

Arithmetic: 7627198464-7441920000=185278464
Arithmetic: 7633108992-7627198464=5910528
Arithmetic: 7633108992-7441920000=191188992
Arithmetic: 7627198464-7637557248=-10358784
Arithmetic: 7627198464-7637458944=-10260480
Arithmetic: 7627198464-7643791360=-16592896
Arithmetic: 7627198464-7646154752=-18956288
Arithmetic: 7627198464-7644524544=-17326080
Arithmetic: 7627198464-7644131328=-16932864
Arithmetic: 7627198464-7655202816=-28004352
Arithmetic: 7627198464-7654846464=-27648000
Arithmetic: 7627198464-7663484928=-36286464
Arithmetic: 7627198464-7662034944=-34836480
Arithmetic: 7627198464-7667908608=-40710144
Arithmetic: 7627198464-7671705600=-44507136
Arithmetic: 7627198464-7632617472=-5419008
Arithmetic: 7627198464-7644282880=-17084416
Arithmetic: 7627198464-7643394048=-16195584
Arithmetic: 7627198464-7643705344=-16506880
Arithmetic: 7627198464-7643324416=-16125952
Arithmetic: 7627198464-7645155328=-17956864
Arithmetic: 7627198464-7645011968=-17813504
Arithmetic: 356787644-356787644=0

| ASSETS193 now (start snapshot) | 7627198464 | — |
| ASSETS193 end snapshot | 7633108992 | 5910528 |
| ASSETS193 vs ASSETS192 start baseline | 7637557248 | -10358784 |
| ASSETS193 vs ASSETS192 end baseline | 7637458944 | -10260480 |
| ASSETS193 vs ASSETS191 start baseline | 7643791360 | -16592896 |
| ASSETS193 vs ASSETS191 end baseline | 7646154752 | -18956288 |
| ASSETS193 vs ASSETS190 start baseline | 7644524544 | -17326080 |
| ASSETS193 vs ASSETS190 end baseline | 7644131328 | -16932864 |
| ASSETS193 vs ASSETS189 start baseline | 7655202816 | -28004352 |
| ASSETS193 vs ASSETS189 end baseline | 7654846464 | -27648000 |
| ASSETS193 vs ASSETS188 start baseline | 7663484928 | -36286464 |
| ASSETS193 vs ASSETS188 end baseline | 7662034944 | -34836480 |
| ASSETS193 vs ASSETS187 start baseline | 7667908608 | -40710144 |
| ASSETS193 vs ASSETS187 end baseline | 7671705600 | -44507136 |
| ASSETS193 vs TMPIMAGE199 probe baseline | 7632617472 | -5419008 |
| ASSETS193 vs TMPIMAGE198 probe baseline | 7644282880 | -17084416 |
| ASSETS193 vs TMPIMAGE197 probe baseline | 7643394048 | -16195584 |
| ASSETS193 vs STATUS154 start baseline | 7643705344 | -16506880 |
| ASSETS193 vs STATUS154 end baseline | 7643324416 | -16125952 |
| ASSETS193 vs STATUS153 start baseline | 7645155328 | -17956864 |
| ASSETS193 vs STATUS153 end baseline | 7645011968 | -17813504 |
| Build gate | 7441920000 | 185278464 margin now |

Gate verdict: live free 7627198464 B ≥ 7441920000 B build gate — PASS, margin +185278464 B. Vs ASSETS192 start 7637557248: -10358784 B (margin +195637248); vs ASSETS192 end 7637458944: -10260480 B (margin +195538944); vs ASSETS191 start 7643791360: -16592896 B (margin +201871360); vs ASSETS191 end 7646154752: -18956288 B (margin +204234752); vs ASSETS190 start 7644524544: -17326080 B (margin +202604544); vs ASSETS190 end 7644131328: -16932864 B (margin +202211328); vs ASSETS189 start 7655202816: -28004352 B (margin +213282816); vs TMPIMAGE199 probe 7632617472: -5419008 B (margin +190697472); vs TMPIMAGE198 probe 7644282880: -17084416 B (margin +202362880); vs TMPIMAGE197 probe 7643394048: -16195584 B (margin +201474048); vs STATUS154 start 7643705344: -16506880 B (margin +201785344); vs STATUS154 end 7643324416: -16125952 B (margin +201404416); vs STATUS153 start 7645155328: -17956864 B (margin +203235328); vs STATUS153 end 7645011968: -17813504 B (margin +203091968). STATUS154 `STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B); TMPIMAGE199 `TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B); ASSETS192 `ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B).

All baselines margins: ASSETS192 start baseline +195637248, ASSETS192 end baseline +195538944, ASSETS191 start baseline +201871360, ASSETS191 end baseline +204234752, ASSETS190 start baseline +202604544, ASSETS190 end baseline +202211328, ASSETS189 start baseline +213282816, ASSETS189 end baseline +212926464, ASSETS188 start baseline +221564928, ASSETS188 end baseline +220114944, ASSETS187 start baseline +225988608, ASSETS187 end baseline +229785600, TMPIMAGE199 probe baseline +190697472, TMPIMAGE198 probe baseline +202362880, TMPIMAGE197 probe baseline +201474048, STATUS154 start baseline +201785344, STATUS154 end baseline +201404416, STATUS153 start baseline +203235328, STATUS153 end baseline +203091968; this lane start +185278464; this lane end +191188992 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7627198464 -> 7633108992 5910528 B, still PASS margin +191188992 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~195MB declining series — watch gate; briefed margin ~195MB declining series — watch gate (ASSETS192 end +195538944, now down ~10.3 MB vs that end at start point); margin ~185MB declining series — watch gate (ASSETS193 start +185278464 / end +191188992); ASSETS192 start +195637248 (margin ~195MB declining series — watch gate) / end +195538944 (~195MB); this lane 7627198464 B start / 7633108992 B end, watch gate. Note start point 7627198464 comparisons: vs 192 start -10358784 B, vs 192 end -10260480 B, vs 191 start -16592896 B, vs 189 start -28004352 B, vs TMPIMAGE199 probe -5419008 B, vs STATUS154 start -16506880 B; within-lane delta 5910528 B, volatility dominates single points — watch gate. Margin fell ~10.4 MB vs ASSETS192 start and ~10.3 MB vs ASSETS192 end at start point, then rebounded within lane; gate still PASS but declining series continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets193-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS192 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE199/STATUS154/ASSETS192 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE199. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets193-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS192 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS192 start 12.166/13.670/12.170 (43799/49214/43813s); ASSETS192 end 12.165/13.670/12.169 (43796/49211/43810s); TMPIMAGE199 probe 12.159/13.663/12.163;
at this lane start 12.144/13.648/12.148h remaining (43718.681/49133.681/43732.681s);
at this lane end 12.141/13.646/12.145h remaining (43709.225/49124.225/43723.225s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE199 sibling (this lane — `TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE199-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS154-AUDIT.md` sibling `STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B).
`ASSETS192-AUDIT.md` sibling `ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B).

`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`TMPIMAGE197-AUDIT.md` PRESENT at start+end snapshots (22126 B)
`TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B)
`TMPIMAGE195-AUDIT.md` PRESENT at start+end snapshots (21608 B)
`TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B)
`STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)
`STATUS150-AUDIT.md` PRESENT at start+end snapshots (53495 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`ASSETS190-AUDIT.md` PRESENT at start+end snapshots (19786 B)
`ASSETS189-AUDIT.md` PRESENT at start+end snapshots (19433 B)
`ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B)
`PUSH248-AUDIT.md` ABSENT at start+end snapshots
`PUSH247-AUDIT.md` ABSENT at start+end snapshots
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`ASSETS193-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 80fde4b4462bc844b062c417a60634980ff70c55 per brief/ASSETS192 live post (token form as found `80fde4b4`) (PUSH247 may land) — live HEAD at start snapshot 80fde4b4462bc844b062c417a60634980ff70c55 (token 80fde4b4, short 80fde4b, parent ceb62d36; HEAD now push245 record/PUSH246 commit), unchanged at end snapshot 80fde4b4:
  briefed token 80fde4b4 confirmed as HEAD; actual HEAD 80fde4b4462bc844b062c417a60634980ff70c55 token 80fde4b4, parent ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token ceb62d36, grandparent 49b2ba07352a89f295970abaac9808fe93c69c1d token 49b2ba07.
  PUSH247 audit ABSENT at start+end snapshots and HEAD is push245 record/PUSH246 commit; PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH243 audit PRESENT at start+end snapshots; PUSH247 may land (record commit may land after push247 record audit).
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH246-AUDIT.md` `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B).
  `PUSH245-AUDIT.md` `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B).
  `PUSH244-AUDIT.md` `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B).
  `PUSH243-AUDIT.md` `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets193-snapshot.log`): HEAD_SHORT 80fde4b, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `80fde4b4462bc844b062c417a60634980ff70c55`, parent `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token ceb62d36, short ceb62d3), grandparent `49b2ba07352a89f295970abaac9808fe93c69c1d` (token 49b2ba07, short 49b2ba0), subject `work: push245 record, status152, release146, health172, assets159, tmpimage147`.

- Recorded end snapshot (`logs/phase-assets193-snapshot-end.log`): HEAD_SHORT 80fde4b, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `80fde4b4462bc844b062c417a60634980ff70c55`, parent `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token ceb62d36), grandparent `49b2ba07352a89f295970abaac9808fe93c69c1d` (token 49b2ba07), subject `work: push245 record, status152, release146, health172, assets159, tmpimage147`. HEAD UNCHANGED between formal start and end snapshots (80fde4b4 at start and end; PUSH247 may land):

ANC0 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push245 record, status152, release146, health172, assets159, tmpimage147
ANC1 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push244 record, status151, release145, health171, assets158, tmpimage146
ANC2 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push243 record, status150, release144, health170, assets157, tmpimage145
ANC3 43511cb63f493157bea60e95539d6c957073e8ad d7cae828732e1e0595b637fa171eeadd80a7375a work: push242 record, status149, release143, health169, assets156, tmpimage144
ANC4 d7cae828732e1e0595b637fa171eeadd80a7375a 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 work: push241 record, status148, release142, health168, assets155, tmpimage143
ANC5 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca work: push240 record, status147, release141, health167, assets154, tmpimage142

- HEAD actual: 80fde4b4 at start snapshot and 80fde4b4 at end snapshot — start full 80fde4b4462bc844b062c417a60634980ff70c55 verified above; end full 80fde4b4462bc844b062c417a60634980ff70c55 verified above; tokens 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc4ac9995de5bff6fe60388457b6404590, 922e45fc, 922e45f carried; briefed token 80fde4b4462bc844b062c417a60634980ff70c55 found as HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH247 record bundle lands after end snapshot it will show there.

PUSH247 may land note: `PUSH247-AUDIT.md` ABSENT at start+end snapshots and HEAD is push245 record/PUSH246 commit; `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B); `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B); `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B); `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B); PUSH247 record commit not yet HEAD at end snapshot (HEAD now 80fde4b4462bc844b062c417a60634980ff70c55 full as found, briefed 80fde4b4462bc844b062c417a60634980ff70c55 token form as found 80fde4b4 is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (80fde4b4 token form as found briefed, 80fde4b4 actual HEAD start/end, ceb62d36 actual HEAD parent, parent and ancestor chain + full forms).

PUSH247 may land note carried for continuity.
PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets193.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7627198464`, gate 7441920000 + margin 185278464 + arithmetic 7627198464-7441920000=185278464 + PASS, end DF 7633108992 delta 5910528 + arithmetic 7633108992-7627198464=5910528 + end margin 191188992, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 80fde4b4462bc844b062c417a60634980ff70c55 briefed/actual HEAD token + 80fde4b4 token + 80fde4b token + ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token + ceb62d36 token + ceb62d3 token + 49b2ba07352a89f295970abaac9808fe93c69c1d token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets193-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets193/seed-audit.md`, df token flipped DF_FREE 7627198464 to DF_FREE 7627198465, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets193-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets193-harness-postclean.log`), seed FAIL (`logs/phase-assets193-seed-postclean.log`), scratch absent verified (`logs/phase-assets193-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets193-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets193.py`, `logs/phase-assets193-*.log`.
