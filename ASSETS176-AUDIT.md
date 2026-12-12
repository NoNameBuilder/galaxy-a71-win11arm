# ASSETS176 audit — disk + out/ assets snapshot #176 (report only)

Lane ASSETS176. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets176/` (removed at end, verified absent).
Logs: `logs/phase-assets176-*.log`. Harness: `scripts/test-assets176.py`.

Sources read: `ASSETS175-AUDIT.md` (DF 7746273280->7744446464, HEAD snapshot 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f / live post PUSH234 2e7d736e),
`TMPIMAGE183-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE183-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS143-AUDIT.md` sibling snapshot-or-absent (`STATUS143-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets176-snapshot.log`, rc0, scratch `tmp/phase-assets176/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets176-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets176-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:46:05.759538+02:00 start, 2026-12-12T07:46:13.389617+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS175: TMPIMAGE183-AUDIT.md PRESENT at start+end snapshots (was ABSENT at ASSETS175 snapshots); STATUS143-AUDIT.md ABSENT at start+end snapshots; STATUS142-AUDIT.md PRESENT at start+end snapshots (was ABSENT at ASSETS175 snapshots); ASSETS175-AUDIT.md PRESENT at start+end snapshots (19258 B); PUSH234-AUDIT.md PRESENT at start+end snapshots (4238 B); PUSH235-AUDIT.md ABSENT at start+end snapshots; PUSH233-AUDIT.md PRESENT at start+end snapshots (4386 B); HEAD brief-expected token 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f (token form as found 2e7d736e) -> start snapshot actual full 106f87e2628c54c5cf884cc8444c5c431adb8d8d (token 106f87e2, parent 2e7d736e; PUSH234 landed), end snapshot actual same 106f87e2 unchanged (PUSH235 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS175/TMPIMAGE183; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets176-snapshot.log`):
DF_FREE 7729631232

Arithmetic: 7729631232-7441920000=287711232
Arithmetic: 7731286016-7729631232=1654784
Arithmetic: 7731286016-7441920000=289366016
Arithmetic: 7729631232-7746273280=-16642048
Arithmetic: 7729631232-7744446464=-14815232
Arithmetic: 7729631232-7741054976=-11423744
Arithmetic: 7729631232-7739985920=-10354688
Arithmetic: 7729631232-7755022336=-25391104
Arithmetic: 7729631232-7755120640=-25489408
Arithmetic: 7729631232-7763058688=-33427456
Arithmetic: 7729631232-7760683008=-31051776
Arithmetic: 7729631232-7739711488=-10080256
Arithmetic: 7729631232-7738093568=-8462336
Arithmetic: 356787644-356787644=0

| ASSETS176 now (start snapshot) | 7729631232 | — |
| ASSETS176 end snapshot | 7731286016 | 1654784 |
| ASSETS176 vs ASSETS175 start baseline | 7746273280 | -16642048 |
| ASSETS176 vs ASSETS175 end baseline | 7744446464 | -14815232 |
| ASSETS176 vs ASSETS174 start baseline | 7741054976 | -11423744 |
| ASSETS176 vs ASSETS174 end baseline | 7739985920 | -10354688 |
| ASSETS176 vs ASSETS173 start baseline | 7755022336 | -25391104 |
| ASSETS176 vs ASSETS173 end baseline | 7755120640 | -25489408 |
| ASSETS176 vs ASSETS172 start baseline | 7763058688 | -33427456 |
| ASSETS176 vs ASSETS172 end baseline | 7760683008 | -31051776 |
| ASSETS176 vs TMPIMAGE182 probe baseline | 7739711488 | -10080256 |
| ASSETS176 vs TMPIMAGE183 probe baseline | 7738093568 | -8462336 |
| Build gate | 7441920000 | 287711232 margin now |

Gate verdict: live free 7729631232 B ≥ 7441920000 B build gate — PASS, margin +287711232 B. Vs ASSETS175 start 7746273280: -16642048 B (margin +304353280); vs ASSETS175 end 7744446464: -14815232 B (margin +302526464); vs ASSETS174 start 7741054976: -11423744 B (margin +299134976); vs ASSETS174 end 7739985920: -10354688 B (margin +298065920); vs ASSETS173 start 7755022336: -25391104 B (margin +313102336); vs ASSETS173 end 7755120640: -25489408 B (margin +313200640); vs ASSETS172 start 7763058688: -33427456 B (margin +321138688); vs ASSETS172 end 7760683008: -31051776 B (margin +318763008); vs TMPIMAGE182 probe 7739711488: -10080256 B (margin +297791488); vs TMPIMAGE183 probe 7738093568: -8462336 B (margin +296173568). STATUS143 `STATUS143-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE183 `TMPIMAGE183-AUDIT.md` PRESENT at start+end snapshots (20825 B); ASSETS175 `ASSETS175-AUDIT.md` PRESENT at start+end snapshots (19258 B).

All baselines margins: ASSETS175 start baseline +304353280, ASSETS175 end baseline +302526464, ASSETS174 start baseline +299134976, ASSETS174 end baseline +298065920, ASSETS173 start baseline +313102336, ASSETS173 end baseline +313200640, ASSETS172 start baseline +321138688, ASSETS172 end baseline +318763008, TMPIMAGE182 probe baseline +297791488, TMPIMAGE183 probe baseline +296173568; this lane start +287711232; this lane end +289366016 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7729631232 -> 7731286016 1654784 B, still PASS margin +289366016 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS175 start +304353280 (~304MB declining series — watch gate) / end +302526464 (~302MB declining series — watch gate); ASSETS174 start +299134976 (~299MB declining series — watch gate) / end +298065920 (~298MB declining series — watch gate); ASSETS173 start +313102336 (~313MB declining series — watch gate) / end +313200640 (~313MB declining series — watch gate); margin ~287MB declining series — watch gate; margin ~302MB declining series — watch gate; this lane 7729631232 B start / 7731286016 B end, watch gate. Note start point 7729631232 comparisons: vs 175 start -16642048 B, vs 175 end -14815232 B, vs TMPIMAGE183 probe -8462336 B; within-lane delta 1654784 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets176-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS175 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE183/STATUS143/ASSETS175 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE174. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets176-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS175 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS175 start 12.708/14.212/12.712; ASSETS175 end 12.707/14.211/12.71;
at this lane start 12.675/14.18/12.679h remaining (45631/51046/45645s);
at this lane end 12.673/14.177/12.677h remaining (45623/51038/45637s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE183 sibling (this lane — `TMPIMAGE183-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE183-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS143-AUDIT.md` sibling `STATUS143-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS175-AUDIT.md` sibling `ASSETS175-AUDIT.md` PRESENT at start+end snapshots (19258 B).

`TMPIMAGE183-AUDIT.md` PRESENT at start+end snapshots (20825 B)
`STATUS143-AUDIT.md` ABSENT at start+end snapshots
`ASSETS175-AUDIT.md` PRESENT at start+end snapshots (19258 B)
`PUSH235-AUDIT.md` ABSENT at start+end snapshots
`PUSH234-AUDIT.md` PRESENT at start+end snapshots (4238 B)
`PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B)
`PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B)
`TMPIMAGE182-AUDIT.md` PRESENT at start+end snapshots (20894 B)
`STATUS142-AUDIT.md` PRESENT at start+end snapshots (49654 B)
`STATUS141-AUDIT.md` PRESENT at start+end snapshots (51140 B)
`ASSETS174-AUDIT.md` PRESENT at start+end snapshots (19283 B)
`ASSETS176-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f per brief/ASSETS175 live (`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, token form as found `2e7d736e`) (PUSH235 may land) — live HEAD at start snapshot 106f87e2628c54c5cf884cc8444c5c431adb8d8d (token 106f87e2, short 106f87e), unchanged at end snapshot 106f87e2:
  briefed token 2e7d736e is parent at start and end; parent 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f token 2e7d736e, grandparent a2aa749d164da4df6faaab91f65fe6ef3becaf55 token a2aa749d.
  PUSH234 audit PRESENT at start+end snapshots; PUSH235 audit ABSENT at start+end snapshots; PUSH233 audit PRESENT at start+end snapshots; PUSH235 may land (record commit may land after push234/push235 record audit).
  `PUSH234-AUDIT.md` `PUSH234-AUDIT.md` PRESENT at start+end snapshots (4238 B).
  `PUSH235-AUDIT.md` `PUSH235-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH233-AUDIT.md` `PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets176-snapshot.log`): HEAD_SHORT 106f87e, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `106f87e2628c54c5cf884cc8444c5c431adb8d8d`, parent `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (token 2e7d736e, short 2e7d736), grandparent `a2aa749d164da4df6faaab91f65fe6ef3becaf55` (token a2aa749d, short a2aa749), subject `work: push234 record, status141, release135, health161, assets148, tmpimage136`.

- Recorded end snapshot (`logs/phase-assets176-snapshot-end.log`): HEAD_SHORT 106f87e, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `106f87e2628c54c5cf884cc8444c5c431adb8d8d`, parent `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (token 2e7d736e), grandparent `a2aa749d164da4df6faaab91f65fe6ef3becaf55` (token a2aa749d), subject `work: push234 record, status141, release135, health161, assets148, tmpimage136`. HEAD UNCHANGED between formal start and end snapshots (106f87e2 at start and end; PUSH235 may land):

ANC0 106f87e2628c54c5cf884cc8444c5c431adb8d8d 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f work: push234 record, status141, release135, health161, assets148, tmpimage136
ANC1 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f a2aa749d164da4df6faaab91f65fe6ef3becaf55 work: push233 record, status140, release134, health160, assets147, tmpimage135
ANC2 a2aa749d164da4df6faaab91f65fe6ef3becaf55 abaa5edc9a314386a75e4422dfe3fca5ed8b737c work: push232 record, status139, release133, health159, assets146, tmpimage134
ANC3 abaa5edc9a314386a75e4422dfe3fca5ed8b737c 0c07af97866a1133a8acaa23a5c8ae37c56579ac work: push231 record, status138, release132, health158, assets145, tmpimage133

- HEAD actual: 106f87e2 at start snapshot and 106f87e2 at end snapshot — start full 106f87e2628c54c5cf884cc8444c5c431adb8d8d verified above; end full 106f87e2628c54c5cf884cc8444c5c431adb8d8d verified above; tokens 106f87e2628c54c5cf884cc8444c5c431adb8d8d, 106f87e2, 106f87e, 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, 2e7d736e, 2e7d736, a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH235 record bundle lands after end snapshot it will show there.

PUSH235 may land note: `PUSH234-AUDIT.md` PRESENT at start+end snapshots (4238 B); `PUSH235-AUDIT.md` ABSENT at start+end snapshots; `PUSH233-AUDIT.md` `PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B); PUSH235 record commit not yet HEAD at end snapshot (HEAD now 106f87e2628c54c5cf884cc8444c5c431adb8d8d full as found, briefed 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f token form as found 2e7d736e is parent, 106f87e2 token form as found is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (2e7d736e token form as found briefed HEAD, 106f87e2 actual HEAD start/end, 2e7d736e actual HEAD parent, parent and ancestor chain + full forms).

PUSH235 may land note carried for continuity.
PUSH234 may land note carried for continuity.
PUSH233 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets176.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7729631232`, gate 7441920000 + margin 287711232 + arithmetic 7729631232-7441920000=287711232 + PASS, end DF 7731286016 delta 1654784 + arithmetic 7731286016-7729631232=1654784 + end margin 289366016, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 106f87e2628c54c5cf884cc8444c5c431adb8d8d full HEAD actual token + 106f87e2 token + 106f87e token + 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f parent token + 2e7d736e token form as found + 2e7d736 token + a2aa749d164da4df6faaab91f65fe6ef3becaf55 grandparent token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token, PUSH235 may land + PUSH234 may land + PUSH233 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets176-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets176/seed-audit.md`, df token flipped DF_FREE 7729631232 to DF_FREE 7729631231, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets176-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets176-harness-postclean.log`), seed FAIL (`logs/phase-assets176-seed-postclean.log`), scratch absent verified (`logs/phase-assets176-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets176-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets176.py`, `logs/phase-assets176-*.log`.
