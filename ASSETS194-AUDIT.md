# ASSETS194 audit — disk + out/ assets snapshot #194 (report only)

Lane ASSETS194. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets194/` (removed at end, verified absent).
Logs: `logs/phase-assets194-*.log`. Harness: `scripts/test-assets194.py`.

Sources read: `ASSETS193-AUDIT.md` (DF 7627198464->7633108992, HEAD snapshot 80fde4b4 / live post eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef PUSH247),
`TMPIMAGE200-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS155-AUDIT.md` sibling snapshot-or-absent (`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53818 B); absent at first pre-snapshot read attempt, landed before formal start snapshot).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets194-snapshot.log`, rc0, scratch `tmp/phase-assets194/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets194-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets194-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:19:39.874966+02:00 start, 2026-12-12T08:19:46.040893+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS193: TMPIMAGE200-AUDIT.md PRESENT at start+end snapshots (23003 B) (new sibling, landed); STATUS155-AUDIT.md PRESENT at start+end snapshots (53818 B) (was ABSENT at ASSETS193 snapshots, now present); PUSH247-AUDIT.md PRESENT at start+end snapshots (4495 B) (was ABSENT at ASSETS193 snapshots, now present, HEAD now push246 record/PUSH247 commit); PUSH248-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected token eb4e9d3e (token form as found eb4e9d3e, short eb4e9d3, full eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef via git rev-parse) -> start snapshot actual full eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef (token eb4e9d3e, short eb4e9d3, same; HEAD now push246 record commit, PUSH248 may land note); end snapshot actual same eb4e9d3e unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS193/TMPIMAGE200/STATUS155; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets194-snapshot.log`):
DF_FREE 7628603392
DF_CMD start cross-check: /dev/nvme0n1p2 502393774080 469168910336 7629553664 / (950272 B above statvfs record, volatile/reserved accounting; statvfs token governs this lane as ASSETS193 method).

Arithmetic: 7628603392-7441920000=186683392
Arithmetic: 7628087296-7628603392=-516096
Arithmetic: 7628087296-7441920000=186167296
Arithmetic: 7628603392-7627198464=1404928
Arithmetic: 7628603392-7633108992=-4505600
Arithmetic: 7628603392-7637557248=-8953856
Arithmetic: 7628603392-7637458944=-8855552
Arithmetic: 7628603392-7628812288=-208896
Arithmetic: 7628603392-7627038720=1564672
Arithmetic: 7628603392-7632003072=-3399680
Arithmetic: 7628603392-7632617472=-4014080
Arithmetic: 7628603392-7643705344=-15101952
Arithmetic: 356787644-356787644=0

| ASSETS194 now (start snapshot) | 7628603392 | — |
| ASSETS194 end snapshot | 7628087296 | -516096 |
| ASSETS194 vs ASSETS193 start baseline | 7627198464 | 1404928 |
| ASSETS194 vs ASSETS193 end baseline | 7633108992 | -4505600 |
| ASSETS194 vs ASSETS192 start baseline | 7637557248 | -8953856 |
| ASSETS194 vs ASSETS192 end baseline | 7637458944 | -8855552 |
| ASSETS194 vs TMPIMAGE200 probe baseline | 7628812288 | -208896 |
| ASSETS194 vs STATUS155 start baseline | 7627038720 | 1564672 |
| ASSETS194 vs STATUS155 end baseline | 7632003072 | -3399680 |
| ASSETS194 vs TMPIMAGE199 probe baseline | 7632617472 | -4014080 |
| ASSETS194 vs STATUS154 start baseline | 7643705344 | -15101952 |
| Build gate | 7441920000 | 186683392 margin now |

Gate verdict: live free 7628603392 B ≥ 7441920000 B build gate — PASS, margin +186683392 B. Vs ASSETS193 start 7627198464: +1404928 B (margin +185278464); vs ASSETS193 end 7633108992: -4505600 B (margin +191188992); vs ASSETS192 start 7637557248: -8953856 B (margin +195637248); vs ASSETS192 end 7637458944: -8855552 B (margin +195538944); vs TMPIMAGE200 probe 7628812288: -208896 B (margin +186892288); vs STATUS155 start 7627038720: +1564672 B (margin +185118720); vs STATUS155 end 7632003072: -3399680 B (margin +190083072); vs TMPIMAGE199 probe 7632617472: -4014080 B (margin +190697472); vs STATUS154 start 7643705344: -15101952 B (margin +201785344). STATUS155 `STATUS155-AUDIT.md` PRESENT at start+end snapshots (53818 B); TMPIMAGE200 `TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B); ASSETS193 `ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B).

All baselines margins: ASSETS193 start baseline +185278464, ASSETS193 end baseline +191188992, ASSETS192 start baseline +195637248, ASSETS192 end baseline +195538944, TMPIMAGE200 probe baseline +186892288, STATUS155 start baseline +185118720, STATUS155 end baseline +190083072, TMPIMAGE199 probe baseline +190697472, STATUS154 start baseline +201785344; this lane start +186683392; this lane end +186167296 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7628603392 -> 7628087296 -516096 B, still PASS margin +186167296 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~191MB declining series — watch gate; briefed margin ~191MB declining series — watch gate (ASSETS193 end +191188992, now down ~4.5 MB vs that end at start point); margin ~186MB declining series — watch gate (ASSETS194 start +186683392 / end +186167296); ASSETS193 start +185278464 (margin ~185MB declining series — watch gate) / end +191188992 (~191MB); this lane 7628603392 B start / 7628087296 B end, watch gate. Note start point 7628603392 comparisons: vs 193 start +1404928 B, vs 193 end -4505600 B, vs 192 start -8953856 B, vs TMPIMAGE200 probe -208896 B, vs STATUS155 start +1564672 B; within-lane delta -516096 B, volatility dominates single points — watch gate. Margin still PASS but declining series vs 192/193-end continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets194-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS193 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE200/STATUS155/ASSETS193 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE200. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets194-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS193 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS193 start 12.144/13.648/12.148 (43718.681/49133.681/43732.681s); ASSETS193 end 12.141/13.646/12.145 (43709.225/49124.225/43723.225s); TMPIMAGE200 probe 12.138/13.642/12.142;
at this lane start 12.116/13.620/12.120h remaining (43617.125/49032.125/43631.125s);
at this lane end 12.114/13.618/12.118h remaining (43610.959/49025.959/43624.959s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE200 sibling (this lane — `TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE200-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS155-AUDIT.md` sibling `STATUS155-AUDIT.md` PRESENT at start+end snapshots (53818 B).
`ASSETS193-AUDIT.md` sibling `ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B).

`TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)
`TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)
`TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)
`STATUS155-AUDIT.md` PRESENT at start+end snapshots (53818 B)
`STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)
`ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)
`ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)
`ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)
`PUSH248-AUDIT.md` ABSENT at start+end snapshots
`PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)
`PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`ASSETS194-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef per brief/ASSETS193 live post (token form as found `eb4e9d3e`) (PUSH248 may land) — live HEAD at start snapshot eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef (token eb4e9d3e, short eb4e9d3, parent 80fde4b4; HEAD now push246 record commit), unchanged at end snapshot eb4e9d3e:
  briefed token eb4e9d3e confirmed as HEAD; actual HEAD eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token eb4e9d3e, parent 80fde4b4462bc844b062c417a60634980ff70c55 token 80fde4b4, grandparent ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token ceb62d36.
  PUSH248 audit ABSENT at start+end snapshots and HEAD is push246 record commit; PUSH247 audit PRESENT at start+end snapshots (4495 B); PUSH246 audit PRESENT at start+end snapshots (4323 B); PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH243 audit PRESENT at start+end snapshots; PUSH248 may land (record commit may land after push248 record audit).
  `PUSH248-AUDIT.md` `PUSH248-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH247-AUDIT.md` `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B).
  `PUSH246-AUDIT.md` `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B).
  `PUSH245-AUDIT.md` `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets194-snapshot.log`): HEAD_SHORT eb4e9d3, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, parent `80fde4b4462bc844b062c417a60634980ff70c55` (token 80fde4b4, short 80fde4b), grandparent `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token ceb62d36, short ceb62d3), subject `work: push246 record, status153, release147, health173, assets160, tmpimage148`.

- Recorded end snapshot (`logs/phase-assets194-snapshot-end.log`): HEAD_SHORT eb4e9d3, token eb4e9d3e, token eb4e9d3, token 80fde4b4, token 80fde4b, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, HEAD_FULL `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, parent `80fde4b4462bc844b062c417a60634980ff70c55` (token 80fde4b4), grandparent `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token ceb62d36), subject `work: push246 record, status153, release147, health173, assets160, tmpimage148`. HEAD UNCHANGED between formal start and end snapshots (eb4e9d3e at start and end; PUSH248 may land):

ANC0 eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef 80fde4b4462bc844b062c417a60634980ff70c55 work: push246 record, status153, release147, health173, assets160, tmpimage148
ANC1 80fde4b4462bc844b062c417a60634980ff70c55 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 work: push245 record, status152, release146, health172, assets159, tmpimage147
ANC2 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push244 record, status151, release145, health171, assets158, tmpimage146
ANC3 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push243 record, status150, release144, health170, assets157, tmpimage145
ANC4 43511cb63f493157bea60e95539d6c957073e8ad d7cae828732e1e0595b637fa171eeadd80a7375a work: push242 record, status149, release143, health169, assets156, tmpimage144
ANC5 d7cae828732e1e0595b637fa171eeadd80a7375a 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 work: push241 record, status148, release142, health168, assets155, tmpimage143

- HEAD actual: eb4e9d3e at start snapshot and eb4e9d3e at end snapshot — start full eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef verified above; end full eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef verified above; tokens eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef, eb4e9d3e, eb4e9d3, 80fde4b4462bc844b062c417a60634980ff70c55, 80fde4b4, 80fde4b, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc carried; briefed token eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef found as HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH248 record bundle lands after end snapshot it will show there.

PUSH248 may land note: `PUSH248-AUDIT.md` ABSENT at start+end snapshots and HEAD is push246 record commit; `PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B); `PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B); `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B); `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B); PUSH248 record commit not yet HEAD at end snapshot (HEAD now eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef full as found, briefed eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef token form as found eb4e9d3e is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (eb4e9d3e token form as found briefed, eb4e9d3e actual HEAD start/end, 80fde4b4 actual HEAD parent, parent and ancestor chain + full forms).

PUSH248 may land note carried for continuity.
PUSH247 may land note carried for continuity.
PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets194.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7628603392`, gate 7441920000 + margin 186683392 + arithmetic 7628603392-7441920000=186683392 + PASS, end DF 7628087296 delta -516096 + arithmetic 7628087296-7628603392=-516096 + end margin 186167296, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef briefed/actual HEAD token + eb4e9d3e token + eb4e9d3 token + 80fde4b4462bc844b062c417a60634980ff70c55 token + 80fde4b4 token + 80fde4b token + ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token + ceb62d36 token + ceb62d3 token + 49b2ba07352a89f295970abaac9808fe93c69c1d token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH248 may land + PUSH247 may land + PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets194-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets194/seed-audit.md`, df token flipped DF_FREE 7628603392 to DF_FREE 7628603393, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets194-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets194-harness-postclean.log`), seed FAIL (`logs/phase-assets194-seed-postclean.log`), scratch absent verified (`logs/phase-assets194-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets194-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets194.py`, `logs/phase-assets194-*.log`.
