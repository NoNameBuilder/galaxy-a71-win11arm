# ASSETS173 audit — disk + out/ assets snapshot #173 (report only)

Lane ASSETS173. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets173/` (removed at end, verified absent).
Logs: `logs/phase-assets173-*.log`. Harness: `scripts/test-assets173.py`.

Sources read: `ASSETS172-AUDIT.md` (DF 7763058688->7760683008, HEAD abaa5edc PUSH232),
`TMPIMAGE180-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE180-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS141-AUDIT.md` sibling snapshot-or-absent (`STATUS141-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets173-snapshot.log`, rc0, scratch `tmp/phase-assets173/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets173-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets173-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:40:48.251785+02:00 start, 2026-12-12T07:40:52.963528+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS172: TMPIMAGE180-AUDIT.md ABSENT at ASSETS172? now PRESENT at start+end snapshots (20684 B); STATUS141-AUDIT.md ABSENT at start+end snapshots; ASSETS172-AUDIT.md ABSENT at ASSETS172 start+end snapshots, now PRESENT at start+end snapshots (19331 B); PUSH233-AUDIT.md ABSENT at start+end snapshots; PUSH232-AUDIT.md PRESENT at start+end snapshots (4274 B); PUSH231-AUDIT.md PRESENT at start+end snapshots (4179 B); HEAD brief-expected token abaa5edc (full abaa5edc9a314386a75e4422dfe3fca5ed8b737c, token form as found abaa5edc) -> start snapshot actual full a2aa749d164da4df6faaab91f65fe6ef3becaf55 (token a2aa749d, parent abaa5edc), end snapshot actual same a2aa749d unchanged (PUSH233 may land note; PUSH232 record commit landed between preliminary probe and start snapshot, HEAD a2aa749d). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS172/TMPIMAGE180/STATUS141; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets173-snapshot.log`):
DF_FREE 7755022336

Arithmetic: 7755022336-7441920000=313102336
Arithmetic: 7755120640-7755022336=98304
Arithmetic: 7755120640-7441920000=313200640
Arithmetic: 7755022336-7763058688=-8036352
Arithmetic: 7755022336-7760683008=-5660672
Arithmetic: 7755022336-7766900736=-11878400
Arithmetic: 7755022336-7764795392=-9773056
Arithmetic: 7755022336-7763193856=-8171520
Arithmetic: 7755022336-7766089728=-11067392
Arithmetic: 7755022336-7764090880=-9068544
Arithmetic: 7755022336-7764070400=-9048064
Arithmetic: 7755022336-7775461376=-20439040
Arithmetic: 7755022336-7774425088=-19402752
Arithmetic: 356787644-356787644=0

| ASSETS173 now (start snapshot) | 7755022336 | — |
| ASSETS173 end snapshot | 7755120640 | 98304 |
| ASSETS173 vs ASSETS172 start baseline | 7763058688 | -8036352 |
| ASSETS173 vs ASSETS172 end baseline | 7760683008 | -5660672 |
| ASSETS173 vs ASSETS171 start baseline | 7766900736 | -11878400 |
| ASSETS173 vs ASSETS171 end baseline | 7764795392 | -9773056 |
| ASSETS173 vs TMPIMAGE180 probe baseline | 7763193856 | -8171520 |
| ASSETS173 vs TMPIMAGE179 probe baseline | 7766089728 | -11067392 |
| ASSETS173 vs STATUS140 start baseline | 7764090880 | -9068544 |
| ASSETS173 vs STATUS140 end baseline | 7764070400 | -9048064 |
| ASSETS173 vs ASSETS170 start baseline | 7775461376 | -20439040 |
| ASSETS173 vs ASSETS170 end baseline | 7774425088 | -19402752 |
| Build gate | 7441920000 | 313102336 margin now |

Gate verdict: live free 7755022336 B ≥ 7441920000 B build gate — PASS, margin +313102336 B. Vs ASSETS172 start 7763058688: -8036352 B (margin +321138688); vs ASSETS172 end 7760683008: -5660672 B (margin +318763008); vs ASSETS171 start 7766900736: -11878400 B (margin +324980736); vs ASSETS171 end 7764795392: -9773056 B (margin +322875392); vs TMPIMAGE180 probe 7763193856: -8171520 B (margin +321273856); vs TMPIMAGE179 probe 7766089728: -11067392 B (margin +324169728); vs STATUS140 start 7764090880: -9068544 B (margin +322170880); vs STATUS140 end 7764070400: -9048064 B (margin +322150400); vs ASSETS170 start 7775461376: -20439040 B (margin +333541376); vs ASSETS170 end 7774425088: -19402752 B (margin +332505088). STATUS141 `STATUS141-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE180 `TMPIMAGE180-AUDIT.md` PRESENT at start+end snapshots (20684 B); ASSETS172 `ASSETS172-AUDIT.md` PRESENT at start+end snapshots (19331 B).

All baselines margins: ASSETS172 start baseline +321138688, ASSETS172 end baseline +318763008, ASSETS171 start baseline +324980736, ASSETS171 end baseline +322875392, TMPIMAGE180 probe baseline +321273856, TMPIMAGE179 probe baseline +324169728, STATUS140 start baseline +322170880, STATUS140 end baseline +322150400, ASSETS170 start baseline +333541376, ASSETS170 end baseline +332505088; this lane start +313102336; this lane end +313200640 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7755022336 -> 7755120640 98304 B, still PASS margin +313200640 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS172 start +321138688 (~321MB) / end +318763008 (~318MB declining series — watch gate); ASSETS171 start +324980736 (~324MB) / end +322875392 (~322MB); margin ~313MB declining series — watch gate; this lane 7755022336 B start / 7755120640 B end, watch gate. Note start point 7755022336 comparisons: vs 172 start -8036352 B, vs 172 end -5660672 B, vs TMPIMAGE180 probe -8171520 B; within-lane delta 98304 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets173-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS172 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE180/STATUS141/ASSETS172 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets173-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS172 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): TMPIMAGE180 probe 12.791/14.295/12.795; ASSETS172 start 12.795/14.299/12.799; ASSETS172 end 12.794/14.298/12.798;
at this lane start 12.764/14.268/12.767h remaining (45948/51363/45962s);
at this lane end 12.762/14.266/12.766h remaining (45944/51359/45958s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE180 sibling (this lane — `TMPIMAGE180-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE180-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS141-AUDIT.md` sibling `STATUS141-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS172-AUDIT.md` sibling `ASSETS172-AUDIT.md` PRESENT at start+end snapshots (19331 B).

`TMPIMAGE180-AUDIT.md` PRESENT at start+end snapshots (20684 B)
`STATUS141-AUDIT.md` ABSENT at start+end snapshots
`ASSETS172-AUDIT.md` PRESENT at start+end snapshots (19331 B)
`PUSH233-AUDIT.md` ABSENT at start+end snapshots
`PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B)
`PUSH231-AUDIT.md` PRESENT at start+end snapshots (4179 B)
`TMPIMAGE179-AUDIT.md` PRESENT at start+end snapshots (22780 B)
`STATUS140-AUDIT.md` PRESENT at start+end snapshots (43451 B)
`ASSETS171-AUDIT.md` PRESENT at start+end snapshots (24043 B)
`ASSETS173-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD abaa5edc9a314386a75e4422dfe3fca5ed8b737c per brief/ASSETS172 live (`abaa5edc9a314386a75e4422dfe3fca5ed8b737c`, token form as found `abaa5edc`) (PUSH233 may land) — live HEAD at start snapshot a2aa749d164da4df6faaab91f65fe6ef3becaf55 (token a2aa749d, short a2aa749), unchanged at end snapshot a2aa749d:
  briefed token abaa5edc is parent at start and end; parent abaa5edc9a314386a75e4422dfe3fca5ed8b737c token abaa5edc, grandparent 0c07af97866a1133a8acaa23a5c8ae37c56579ac token 0c07af97.
  PUSH233 audit ABSENT at start+end snapshots; PUSH232 audit PRESENT at start+end snapshots; PUSH233 may land (record commit may land after push233 record audit).
  `PUSH233-AUDIT.md` `PUSH233-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH232-AUDIT.md` `PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets173-snapshot.log`): HEAD_SHORT a2aa749, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, parent `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (token abaa5edc, short abaa5ed), grandparent `0c07af97866a1133a8acaa23a5c8ae37c56579ac` (token 0c07af97, short 0c07af9), subject `work: push232 record, status139, release133, health159, assets146, tmpimage134`.

- Recorded end snapshot (`logs/phase-assets173-snapshot-end.log`): HEAD_SHORT a2aa749, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, parent `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` (token abaa5edc), grandparent `0c07af97866a1133a8acaa23a5c8ae37c56579ac` (token 0c07af97), subject `work: push232 record, status139, release133, health159, assets146, tmpimage134`. HEAD UNCHANGED between formal start and end snapshots (a2aa749d at start and end; PUSH233 may land):

ANC0 a2aa749d164da4df6faaab91f65fe6ef3becaf55 abaa5edc9a314386a75e4422dfe3fca5ed8b737c work: push232 record, status139, release133, health159, assets146, tmpimage134
ANC1 abaa5edc9a314386a75e4422dfe3fca5ed8b737c 0c07af97866a1133a8acaa23a5c8ae37c56579ac work: push231 record, status138, release132, health158, assets145, tmpimage133
ANC2 0c07af97866a1133a8acaa23a5c8ae37c56579ac fb043f043a1b461c2142c02deaaffe4ab57be320 work: push230 record, status137, release131, health157, assets144, tmpimage132

- HEAD actual: a2aa749d at start snapshot and a2aa749d at end snapshot — start full a2aa749d164da4df6faaab91f65fe6ef3becaf55 verified above; end full a2aa749d164da4df6faaab91f65fe6ef3becaf55 verified above; tokens a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token abaa5edc9a314386a75e4422dfe3fca5ed8b737c carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH233 record bundle lands after end snapshot it will show there.

PUSH233 may land note: `PUSH233-AUDIT.md` ABSENT at start+end snapshots; `PUSH232-AUDIT.md` `PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B); PUSH233 record commit not yet HEAD at end snapshot (HEAD now a2aa749d164da4df6faaab91f65fe6ef3becaf55 full as found, briefed abaa5edc9a314386a75e4422dfe3fca5ed8b737c token form as found abaa5edc is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (abaa5edc token form as found briefed HEAD, a2aa749d actual HEAD start/end, abaa5edc actual HEAD parent, parent and ancestor chain + full forms).

PUSH233 may land note carried for continuity.
PUSH232 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets173.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7755022336`, gate 7441920000 + margin 313102336 + arithmetic 7755022336-7441920000=313102336 + PASS, end DF 7755120640 delta 98304 + arithmetic 7755120640-7755022336=98304 + end margin 313200640, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, a2aa749d164da4df6faaab91f65fe6ef3becaf55 full HEAD actual token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c briefed/parent token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac briefed/grandparent token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 briefed/grand-great-grandparent token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 briefed/grand-great-grandparent token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 briefed/grand-great-grandparent token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + abaa5edc token form as found, PUSH233 may land + PUSH232 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets173-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets173/seed-audit.md`, df token flipped DF_FREE 7755022336 to DF_FREE 7755022335, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets173-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets173-harness-postclean.log`), seed FAIL (`logs/phase-assets173-seed-postclean.log`), scratch absent verified (`logs/phase-assets173-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets173-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets173.py`, `logs/phase-assets173-*.log`.
