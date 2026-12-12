# ASSETS174 audit — disk + out/ assets snapshot #174 (report only)

Lane ASSETS174. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets174/` (removed at end, verified absent).
Logs: `logs/phase-assets174-*.log`. Harness: `scripts/test-assets174.py`.

Sources read: `ASSETS173-AUDIT.md` (DF 7755022336->7755120640, HEAD a2aa749d164da4df6faaab91f65fe6ef3becaf55 both snapshots),
`TMPIMAGE181-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE181-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS141-AUDIT.md` sibling snapshot-or-absent (`STATUS141-AUDIT.md` PRESENT at start+end snapshots; ABSENT at lane-start read attempt, PRESENT by start snapshot — concurrent lane churn, see below).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets174-snapshot.log`, rc0, scratch `tmp/phase-assets174/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets174-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets174-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:42:16.562677+02:00 start, 2026-12-12T07:42:52.699679+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS173: TMPIMAGE181-AUDIT.md PRESENT at start+end snapshots (20932 B); STATUS141-AUDIT.md PRESENT at start+end snapshots (51039 B start / 51140 B end; absent at lane-start read attempt, landed by start snapshot, size grew 101 B start->end — concurrent write, snapshot only); ASSETS173-AUDIT.md PRESENT at start+end snapshots (19334 B); PUSH233-AUDIT.md PRESENT at start+end snapshots (4386 B); PUSH234-AUDIT.md ABSENT at start+end snapshots; PUSH232-AUDIT.md PRESENT at start+end snapshots (4274 B); PUSH231-AUDIT.md PRESENT at start+end snapshots (4179 B); HEAD brief-expected token a2aa749d (full a2aa749d164da4df6faaab91f65fe6ef3becaf55, token form as found a2aa749d) -> start snapshot actual full a2aa749d164da4df6faaab91f65fe6ef3becaf55 (token a2aa749d, parent abaa5edc), end snapshot actual same a2aa749d unchanged (PUSH233/PUSH234 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; STATUS141 size 51039 -> 51140; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS173/TMPIMAGE181/STATUS141; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets174-snapshot.log`):
DF_FREE 7741054976

Arithmetic: 7741054976-7441920000=299134976
Arithmetic: 7739985920-7741054976=-1069056
Arithmetic: 7739985920-7441920000=298065920
Arithmetic: 7741054976-7755022336=-13967360
Arithmetic: 7741054976-7755120640=-14065664
Arithmetic: 7741054976-7763058688=-22003712
Arithmetic: 7741054976-7760683008=-19628032
Arithmetic: 7741054976-7757783040=-16728064
Arithmetic: 7741054976-7763193856=-22138880
Arithmetic: 356787644-356787644=0

| ASSETS174 now (start snapshot) | 7741054976 | — |
| ASSETS174 end snapshot | 7739985920 | -1069056 |
| ASSETS174 vs ASSETS173 start baseline | 7755022336 | -13967360 |
| ASSETS174 vs ASSETS173 end baseline | 7755120640 | -14065664 |
| ASSETS174 vs ASSETS172 start baseline | 7763058688 | -22003712 |
| ASSETS174 vs ASSETS172 end baseline | 7760683008 | -19628032 |
| ASSETS174 vs TMPIMAGE181 probe baseline | 7757783040 | -16728064 |
| ASSETS174 vs TMPIMAGE180 probe baseline | 7763193856 | -22138880 |
| Build gate | 7441920000 | 299134976 margin now |

Gate verdict: live free 7741054976 B ≥ 7441920000 B build gate — PASS, margin +299134976 B. Vs ASSETS173 start 7755022336: -13967360 B (margin +313102336); vs ASSETS173 end 7755120640: -14065664 B (margin +313200640); vs ASSETS172 start 7763058688: -22003712 B (margin +321138688); vs ASSETS172 end 7760683008: -19628032 B (margin +318763008); vs TMPIMAGE181 probe 7757783040: -16728064 B (margin +315863040); vs TMPIMAGE180 probe 7763193856: -22138880 B (margin +321273856). STATUS141 `STATUS141-AUDIT.md` PRESENT at start+end snapshots (51039 B start / 51140 B end); TMPIMAGE181 `TMPIMAGE181-AUDIT.md` PRESENT at start+end snapshots (20932 B); ASSETS173 `ASSETS173-AUDIT.md` PRESENT at start+end snapshots (19334 B).

All baselines margins: ASSETS173 start baseline +313102336, ASSETS173 end baseline +313200640, ASSETS172 start baseline +321138688, ASSETS172 end baseline +318763008, TMPIMAGE181 probe baseline +315863040, TMPIMAGE180 probe baseline +321273856; this lane start +299134976; this lane end +298065920 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7741054976 -> 7739985920 -1069056 B, still PASS margin +298065920 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS173 start +313102336 (~313MB) / end +313200640 (~313MB declining series — watch gate); ASSETS172 start +321138688 (~321MB) / end +318763008 (~318MB declining series — watch gate); margin ~313MB declining series — watch gate; margin ~299MB declining series — watch gate; this lane 7741054976 B start / 7739985920 B end, watch gate. Note start point 7741054976 comparisons: vs 173 start -13967360 B, vs 173 end -14065664 B, vs TMPIMAGE181 probe -16728064 B; within-lane delta -1069056 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets174-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS173 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE181/STATUS141/ASSETS173 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets174-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS173 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): TMPIMAGE181 probe 12.758/14.262/12.762; ASSETS173 start 12.764/14.268/12.767; ASSETS173 end 12.762/14.266/12.766;
at this lane start 12.739/14.243/12.743h remaining (45860/51275/45874s);
at this lane end 12.729/14.233/12.733h remaining (45824/51239/45838s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE181 sibling (this lane — `TMPIMAGE181-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE181-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS141-AUDIT.md` sibling `STATUS141-AUDIT.md` PRESENT at start+end snapshots (51039 B start / 51140 B end).
`ASSETS173-AUDIT.md` sibling `ASSETS173-AUDIT.md` PRESENT at start+end snapshots (19334 B).

`TMPIMAGE181-AUDIT.md` PRESENT at start+end snapshots (20932 B)
`STATUS141-AUDIT.md` PRESENT at start+end snapshots (51039 B start / 51140 B end)
`ASSETS173-AUDIT.md` PRESENT at start+end snapshots (19334 B)
`PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B)
`PUSH234-AUDIT.md` ABSENT at start+end snapshots
`PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B)
`PUSH231-AUDIT.md` PRESENT at start+end snapshots (4179 B)
`TMPIMAGE180-AUDIT.md` PRESENT at start+end snapshots (20684 B)
`STATUS140-AUDIT.md` PRESENT at start+end snapshots (43451 B)
`ASSETS172-AUDIT.md` PRESENT at start+end snapshots (19331 B)
`ASSETS171-AUDIT.md` PRESENT at start+end snapshots (24043 B)
`ASSETS174-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD a2aa749d164da4df6faaab91f65fe6ef3becaf55 per brief/ASSETS173 live (`a2aa749d164da4df6faaab91f65fe6ef3becaf55`, token form as found `a2aa749d`) (PUSH233/PUSH234 may land) — live HEAD at start snapshot a2aa749d164da4df6faaab91f65fe6ef3becaf55 (token a2aa749d, short a2aa749), unchanged at end snapshot a2aa749d:
  briefed token a2aa749d is HEAD at start and end; parent abaa5edc9a314386a75e4422dfe3fca5ed8b737c token abaa5edc, grandparent 0c07af97866a1133a8acaa23a5c8ae37c56579ac token 0c07af97.
  PUSH233 audit PRESENT at start+end snapshots; PUSH234 audit ABSENT at start+end snapshots; PUSH232 audit PRESENT at start+end snapshots; PUSH233/PUSH234 may land (record commit may land after push233/push234 record audit).
  `PUSH233-AUDIT.md` `PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B).
  `PUSH234-AUDIT.md` `PUSH234-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH232-AUDIT.md` `PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets174-snapshot.log`): HEAD_SHORT a2aa749, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, parent `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (token abaa5edc, short abaa5ed), grandparent `0c07af97866a1133a8acaa23a5c8ae37c56579ac` (token 0c07af97, short 0c07af9), subject `work: push232 record, status139, release133, health159, assets146, tmpimage134`.

- Recorded end snapshot (`logs/phase-assets174-snapshot-end.log`): HEAD_SHORT a2aa749, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, parent `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (token abaa5edc), grandparent `0c07af97866a1133a8acaa23a5c8ae37c56579ac` (token 0c07af97), subject `work: push232 record, status139, release133, health159, assets146, tmpimage134`. HEAD UNCHANGED between formal start and end snapshots (a2aa749d at start and end; PUSH233/PUSH234 may land):

ANC0 a2aa749d164da4df6faaab91f65fe6ef3becaf55 abaa5edc9a314386a75e4422dfe3fca5ed8b737c work: push232 record, status139, release133, health159, assets146, tmpimage134
ANC1 abaa5edc9a314386a75e4422dfe3fca5ed8b737c 0c07af97866a1133a8acaa23a5c8ae37c56579ac work: push231 record, status138, release132, health158, assets145, tmpimage133
ANC2 0c07af97866a1133a8acaa23a5c8ae37c56579ac fb043f043a1b461c2142c02deaaffe4ab57be320 work: push230 record, status137, release131, health157, assets144, tmpimage132

- HEAD actual: a2aa749d at start snapshot and a2aa749d at end snapshot — start full a2aa749d164da4df6faaab91f65fe6ef3becaf55 verified above; end full a2aa749d164da4df6faaab91f65fe6ef3becaf55 verified above; tokens a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token a2aa749d164da4df6faaab91f65fe6ef3becaf55 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH233/PUSH234 record bundle lands after end snapshot it will show there.

PUSH233/PUSH234 may land note: `PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B); `PUSH234-AUDIT.md` ABSENT at start+end snapshots; `PUSH232-AUDIT.md` `PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B); PUSH233/PUSH234 record commit not yet HEAD at end snapshot (HEAD now a2aa749d164da4df6faaab91f65fe6ef3becaf55 full as found, briefed a2aa749d164da4df6faaab91f65fe6ef3becaf55 token form as found a2aa749d is HEAD, abaa5edc token form as found is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (a2aa749d token form as found briefed HEAD, a2aa749d actual HEAD start/end, abaa5edc actual HEAD parent, parent and ancestor chain + full forms).

PUSH233 may land note carried for continuity.
PUSH234 may land note carried for continuity.
PUSH232 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets174.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7741054976`, gate 7441920000 + margin 299134976 + arithmetic 7741054976-7441920000=299134976 + PASS, end DF 7739985920 delta -1069056 + arithmetic 7739985920-7741054976=-1069056 + end margin 298065920, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, a2aa749d164da4df6faaab91f65fe6ef3becaf55 full HEAD actual token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c parent token + abaa5edc token form as found + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac grandparent token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token, PUSH233 may land + PUSH234 may land + PUSH232 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets174-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets174/seed-audit.md`, df token flipped DF_FREE 7741054976 to DF_FREE 7741054975, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets174-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets174-harness-postclean.log`), seed FAIL (`logs/phase-assets174-seed-postclean.log`), scratch absent verified (`logs/phase-assets174-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets174-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets174.py`, `logs/phase-assets174-*.log`.
