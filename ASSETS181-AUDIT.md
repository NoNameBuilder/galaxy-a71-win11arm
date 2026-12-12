# ASSETS181 audit — disk + out/ assets snapshot #181 (report only)

Lane ASSETS181. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets181/` (removed at end, verified absent).
Logs: `logs/phase-assets181-*.log`. Harness: `scripts/test-assets181.py`.

Sources read: `ASSETS180-AUDIT.md` (DF 7706451968->7720009728, HEAD snapshot a3078cf82f89862211c657b8a780f5773d711774 / live post PUSH237 a3078cf82f89862211c657b8a780f5773d711774),
`TMPIMAGE188-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE188-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS146-AUDIT.md` sibling snapshot-or-absent (`STATUS146-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets181-snapshot.log`, rc0, scratch `tmp/phase-assets181/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets181-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets181-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:54:23.747727+02:00 start, 2026-12-12T07:54:29.871846+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS180: TMPIMAGE188-AUDIT.md ABSENT at start+end snapshots (was TMPIMAGE187-AUDIT.md PRESENT at ASSETS180 snapshots); STATUS146-AUDIT.md ABSENT at start+end snapshots (was STATUS145-AUDIT.md PRESENT at ASSETS180 snapshots); ASSETS180-AUDIT.md PRESENT at start+end snapshots (19325 B); PUSH238-AUDIT.md ABSENT at start+end snapshots; PUSH237-AUDIT.md PRESENT at start+end snapshots (4273 B, landed vs ASSETS179 ABSENT); HEAD brief-expected token a3078cf82f89862211c657b8a780f5773d711774 (token form as found a3078cf8) -> start snapshot actual full a3078cf82f89862211c657b8a780f5773d711774 (token a3078cf8, parent 9f6aa7f4; PUSH237 audit landed, HEAD push236 record), end snapshot actual same a3078cf8 unchanged (PUSH238 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS180/TMPIMAGE187; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets181-snapshot.log`):
DF_FREE 7708635136

Arithmetic: 7708635136-7441920000=266715136
Arithmetic: 7707209728-7708635136=-1425408
Arithmetic: 7707209728-7441920000=265289728
Arithmetic: 7708635136-7706451968=2183168
Arithmetic: 7708635136-7720009728=-11374592
Arithmetic: 7708635136-7719997440=-11362304
Arithmetic: 7708635136-7719407616=-10772480
Arithmetic: 7708635136-7719309312=-10674176
Arithmetic: 7708635136-7719735296=-11100160
Arithmetic: 356787644-356787644=0

| ASSETS181 now (start snapshot) | 7708635136 | — |
| ASSETS181 end snapshot | 7707209728 | -1425408 |
| ASSETS181 vs ASSETS180 start baseline | 7706451968 | 2183168 |
| ASSETS181 vs ASSETS180 end baseline | 7720009728 | -11374592 |
| ASSETS181 vs ASSETS179 start baseline | 7719997440 | -11362304 |
| ASSETS181 vs ASSETS179 end baseline | 7719407616 | -10772480 |
| ASSETS181 vs TMPIMAGE187 probe baseline | 7719309312 | -10674176 |
| ASSETS181 vs ASSETS178 start baseline | 7719735296 | -11100160 |
| Build gate | 7441920000 | 266715136 margin now |

Gate verdict: live free 7708635136 B ≥ 7441920000 B build gate — PASS, margin +266715136 B. Vs ASSETS180 start 7706451968: 2183168 B (margin +264531968); vs ASSETS180 end 7720009728: -11374592 B (margin +278089728); vs TMPIMAGE187 probe 7719309312: -10674176 B (margin +277389312). STATUS146 `STATUS146-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE188 `TMPIMAGE188-AUDIT.md` ABSENT at start+end snapshots; ASSETS180 `ASSETS180-AUDIT.md` PRESENT at start+end snapshots (19325 B).

All baselines margins: ASSETS180 start baseline +264531968, ASSETS180 end baseline +278089728, ASSETS179 start baseline +278077440, ASSETS179 end baseline +277487616, TMPIMAGE187 probe baseline +277389312, ASSETS178 start baseline +277815296; this lane start +266715136; this lane end +265289728 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7708635136 -> 7707209728 -1425408 B, still PASS margin +265289728 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~278MB declining series — watch gate; margin ~266MB declining series — watch gate; ASSETS180 start +264531968 (~264MB declining series — watch gate) / end +278089728 (~278MB declining series — watch gate); this lane 7708635136 B start / 7707209728 B end, watch gate. Note start point 7708635136 comparisons: vs 180 start 2183168 B, vs 180 end -11374592 B, vs TMPIMAGE187 probe -10674176 B; within-lane delta -1425408 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets181-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS180 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE188/STATUS146/ASSETS180 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE187. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets181-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS180 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS180 start 12.559/14.063/12.563; ASSETS180 end 12.558/14.062/12.562; TMPIMAGE187 probe carried;
at this lane start 12.537/14.041/12.541h remaining (45133/50548/45147s);
at this lane end 12.535/14.039/12.539h remaining (45127/50542/45141s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE188 sibling (this lane — `TMPIMAGE188-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE188-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS146-AUDIT.md` sibling `STATUS146-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS180-AUDIT.md` sibling `ASSETS180-AUDIT.md` PRESENT at start+end snapshots (19325 B).

`TMPIMAGE188-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE187-AUDIT.md` PRESENT at start+end snapshots (20540 B)
`STATUS146-AUDIT.md` ABSENT at start+end snapshots
`STATUS145-AUDIT.md` PRESENT at start+end snapshots (54337 B)
`ASSETS180-AUDIT.md` PRESENT at start+end snapshots (19325 B)
`ASSETS179-AUDIT.md` PRESENT at start+end snapshots (19017 B)
`TMPIMAGE186-AUDIT.md` PRESENT at start+end snapshots (20638 B)
`STATUS144-AUDIT.md` PRESENT at start+end snapshots (52031 B)
`ASSETS178-AUDIT.md` PRESENT at start+end snapshots (19340 B)
`PUSH238-AUDIT.md` ABSENT at start+end snapshots
`PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B)
`PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B)
`PUSH235-AUDIT.md` PRESENT at start+end snapshots (4574 B)
`ASSETS181-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD a3078cf82f89862211c657b8a780f5773d711774 per brief/ASSETS180 live (`a3078cf82f89862211c657b8a780f5773d711774`, token form as found `a3078cf8`) (PUSH238 may land) — live HEAD at start snapshot a3078cf82f89862211c657b8a780f5773d711774 (token a3078cf8, short a3078cf), unchanged at end snapshot a3078cf8:
  briefed token a3078cf8 is HEAD at start and end; parent 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 token 9f6aa7f4, grandparent 106f87e2628c54c5cf884cc8444c5c431adb8d8d token 106f87e2.
  PUSH237 audit PRESENT at start+end snapshots; PUSH238 audit ABSENT at start+end snapshots; PUSH236 audit PRESENT at start+end snapshots; PUSH238 may land (record commit may land after push237/push238 record audit).
  `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B).
  `PUSH238-AUDIT.md` `PUSH238-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH236-AUDIT.md` `PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets181-snapshot.log`): HEAD_SHORT a3078cf, token a3078cf8, token a3078cf, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `a3078cf82f89862211c657b8a780f5773d711774`, parent `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (token 9f6aa7f4, short 9f6aa7f), grandparent `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (token 106f87e2, short 106f87e), subject `work: push236 record, status143, release137, health163, assets150, tmpimage138`.

- Recorded end snapshot (`logs/phase-assets181-snapshot-end.log`): HEAD_SHORT a3078cf, token a3078cf8, token a3078cf, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `a3078cf82f89862211c657b8a780f5773d711774`, parent `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (token 9f6aa7f4), grandparent `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (token 106f87e2), subject `work: push236 record, status143, release137, health163, assets150, tmpimage138`. HEAD UNCHANGED between formal start and end snapshots (a3078cf8 at start and end; PUSH238 may land):

ANC0 a3078cf82f89862211c657b8a780f5773d711774 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 work: push236 record, status143, release137, health163, assets150, tmpimage138
ANC1 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 106f87e2628c54c5cf884cc8444c5c431adb8d8d work: push235 record, status142, release136, health162, assets149, tmpimage137
ANC2 106f87e2628c54c5cf884cc8444c5c431adb8d8d 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f work: push234 record, status141, release135, health161, assets148, tmpimage136
ANC3 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f a2aa749d164da4df6faaab91f65fe6ef3becaf55 work: push233 record, status140, release134, health160, assets147, tmpimage135

- HEAD actual: a3078cf8 at start snapshot and a3078cf8 at end snapshot — start full a3078cf82f89862211c657b8a780f5773d711774 verified above; end full a3078cf82f89862211c657b8a780f5773d711774 verified above; tokens a3078cf82f89862211c657b8a780f5773d711774, a3078cf8, a3078cf, 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, 9f6aa7f4, 9f6aa7f, 106f87e2628c54c5cf884cc8444c5c431adb8d8d, 106f87e2, 106f87e, 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, 2e7d736e, 2e7d736, a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token a3078cf82f89862211c657b8a780f5773d711774 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH238 record bundle lands after end snapshot it will show there.

PUSH238 may land note: `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B); `PUSH238-AUDIT.md` ABSENT at start+end snapshots; `PUSH236-AUDIT.md` `PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B); PUSH238 record commit not yet HEAD at end snapshot (HEAD now a3078cf82f89862211c657b8a780f5773d711774 full as found, briefed a3078cf82f89862211c657b8a780f5773d711774 token form as found a3078cf8 is HEAD, a3078cf8 token form as found is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (a3078cf8 token form as found briefed HEAD, a3078cf8 actual HEAD start/end, 9f6aa7f4 actual HEAD parent, parent and ancestor chain + full forms).

PUSH238 may land note carried for continuity.
PUSH237 may land note carried for continuity.
PUSH236 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets181.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7708635136`, gate 7441920000 + margin 266715136 + arithmetic 7708635136-7441920000=266715136 + PASS, end DF 7707209728 delta -1425408 + arithmetic 7707209728-7708635136=-1425408 + end margin 265289728, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, a3078cf82f89862211c657b8a780f5773d711774 full HEAD actual token + a3078cf8 token + a3078cf token + 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 parent token + 9f6aa7f4 token form as found + 9f6aa7f token + 106f87e2628c54c5cf884cc8444c5c431adb8d8d grandparent token + 106f87e2 token + 106f87e token + 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f token + 2e7d736e token + 2e7d736 token + a2aa749d164da4df6faaab91f65fe6ef3becaf55 token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token, PUSH238 may land + PUSH237 may land + PUSH236 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets181-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets181/seed-audit.md`, df token flipped DF_FREE 7708635136 to DF_FREE 7708635135, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets181-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets181-harness-postclean.log`), seed FAIL (`logs/phase-assets181-seed-postclean.log`), scratch absent verified (`logs/phase-assets181-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets181-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets181.py`, `logs/phase-assets181-*.log`.
