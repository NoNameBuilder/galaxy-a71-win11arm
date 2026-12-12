# ASSETS172 audit — disk + out/ assets snapshot #172 (report only)

Lane ASSETS172. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets172/` (removed at end, verified absent).
Logs: `logs/phase-assets172-*.log`. Harness: `scripts/test-assets172.py`.

Sources read: `ASSETS171-AUDIT.md` (DF 7766900736->7764795392, HEAD 0c07af97 PUSH231),
`TMPIMAGE179-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE179-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS140-AUDIT.md` sibling snapshot-or-absent (`STATUS140-AUDIT.md` PRESENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets172-snapshot.log`, rc0, scratch `tmp/phase-assets172/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets172-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets172-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:38:54.971776+02:00 start, 2026-12-12T07:38:59.620136+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS171: TMPIMAGE179-AUDIT.md ABSENT at ASSETS171 start+end snapshots as lane in-flight, now PRESENT at start+end snapshots (22780 B); STATUS140-AUDIT.md ABSENT at ASSETS171 start+end snapshots, now PRESENT at start+end snapshots (43366 B); ASSETS171-AUDIT.md ABSENT at ASSETS171 start+end snapshots, now PRESENT at start+end snapshots (24043 B); PUSH231-AUDIT.md ABSENT at ASSETS171 start+end snapshots, now PRESENT at start+end snapshots (4179 B); PUSH232-AUDIT.md PRESENT at start+end snapshots (4274 B); PUSH230-AUDIT.md PRESENT at start+end snapshots (4405 B); HEAD brief-expected token 0c07af97 (full 0c07af97866a1133a8acaa23a5c8ae37c56579ac, token form as found 0c07af97) -> start snapshot actual full abaa5edc9a314386a75e4422dfe3fca5ed8b737c (token abaa5edc, parent 0c07af97), end snapshot actual same abaa5edc unchanged (PUSH232 may land note; PUSH231 record commit landed before this lane, HEAD abaa5edc). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS171/TMPIMAGE179/STATUS140; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets172-snapshot.log`):
DF_FREE 7763058688

Arithmetic: 7763058688-7441920000=321138688
Arithmetic: 7760683008-7763058688=-2375680
Arithmetic: 7760683008-7441920000=318763008
Arithmetic: 7763058688-7766900736=-3842048
Arithmetic: 7763058688-7764795392=-1736704
Arithmetic: 7763058688-7775461376=-12402688
Arithmetic: 7763058688-7774425088=-11366400
Arithmetic: 7763058688-7766089728=-3031040
Arithmetic: 7763058688-7765405696=-2347008
Arithmetic: 7763058688-7764090880=-1032192
Arithmetic: 7763058688-7764070400=-1011712
Arithmetic: 7763058688-7772102656=-9043968
Arithmetic: 7763058688-7771926528=-8867840
Arithmetic: 356787644-356787644=0

| ASSETS172 now (start snapshot) | 7763058688 | — |
| ASSETS172 end snapshot | 7760683008 | -2375680 |
| ASSETS172 vs ASSETS171 start baseline | 7766900736 | -3842048 |
| ASSETS172 vs ASSETS171 end baseline | 7764795392 | -1736704 |
| ASSETS172 vs ASSETS170 start baseline | 7775461376 | -12402688 |
| ASSETS172 vs ASSETS170 end baseline | 7774425088 | -11366400 |
| ASSETS172 vs TMPIMAGE179 probe baseline | 7766089728 | -3031040 |
| ASSETS172 vs TMPIMAGE178 probe baseline | 7765405696 | -2347008 |
| ASSETS172 vs STATUS140 start baseline | 7764090880 | -1032192 |
| ASSETS172 vs STATUS140 end baseline | 7764070400 | -1011712 |
| ASSETS172 vs STATUS139 start baseline | 7772102656 | -9043968 |
| ASSETS172 vs STATUS139 end baseline | 7771926528 | -8867840 |
| Build gate | 7441920000 | 321138688 margin now |

Gate verdict: live free 7763058688 B ≥ 7441920000 B build gate — PASS, margin +321138688 B. Vs ASSETS171 start 7766900736: -3842048 B (margin +324980736); vs ASSETS171 end 7764795392: -1736704 B (margin +322875392); vs ASSETS170 start 7775461376: -12402688 B (margin +333541376); vs ASSETS170 end 7774425088: -11366400 B (margin +332505088); vs TMPIMAGE179 probe 7766089728: -3031040 B (margin +324169728); vs TMPIMAGE178 probe 7765405696: -2347008 B (margin +323485696); vs STATUS140 start 7764090880: -1032192 B (margin +322170880); vs STATUS140 end 7764070400: -1011712 B (margin +322150400); vs STATUS139 start 7772102656: -9043968 B (margin +330182656); vs STATUS139 end 7771926528: -8867840 B (margin +330006528). STATUS140 `STATUS140-AUDIT.md` PRESENT at start+end snapshots (43366 B); TMPIMAGE179 `TMPIMAGE179-AUDIT.md` PRESENT at start+end snapshots (22780 B); ASSETS171 `ASSETS171-AUDIT.md` PRESENT at start+end snapshots (24043 B).

All baselines margins: ASSETS171 start baseline +324980736, ASSETS171 end baseline +322875392, ASSETS170 start baseline +333541376, ASSETS170 end baseline +332505088, TMPIMAGE179 probe baseline +324169728, TMPIMAGE178 probe baseline +323485696, STATUS140 start baseline +322170880, STATUS140 end baseline +322150400, STATUS139 start baseline +330182656, STATUS139 end baseline +330006528; this lane start +321138688; this lane end +318763008 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7763058688 -> 7760683008 -2375680 B, still PASS margin +318763008 B end. DF volatile, re-measure live before any build.

Margin watch: ASSETS171 start +324980736 (~324MB) / end +322875392 (~322MB); ASSETS170 start +333541376 (~333MB) / end +332505088 (~332MB); margin ~322MB declining series — watch gate; this lane 7763058688 B start / 7760683008 B end, watch gate. Note start point 7763058688 comparisons: vs 171 start -3842048 B, vs 171 end -1736704 B, vs TMPIMAGE179 probe -3031040 B; within-lane delta -2375680 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets172-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS171 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE179/STATUS140/ASSETS171 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE172. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets172-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS171 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): TMPIMAGE179 probe 12.825/14.329/12.829; ASSETS171 start 12.838/14.342/12.841; ASSETS171 end 12.834/14.339/12.838; STATUS140 snapshot 12.83/14.33 (fd10/pack10/drivers2 order variants carried);
at this lane start 12.795/14.299/12.799h remaining (46062/51477/46076s);
at this lane end 12.794/14.298/12.798h remaining (46057/51472/46071s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE179 sibling (this lane — `TMPIMAGE179-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE179-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS140-AUDIT.md` sibling `STATUS140-AUDIT.md` PRESENT at start+end snapshots.
`ASSETS171-AUDIT.md` sibling `ASSETS171-AUDIT.md` PRESENT at start+end snapshots (24043 B).

`TMPIMAGE179-AUDIT.md` PRESENT at start+end snapshots (22780 B)
`STATUS140-AUDIT.md` PRESENT at start+end snapshots (43366 B)
`ASSETS171-AUDIT.md` PRESENT at start+end snapshots (24043 B)
`PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B)
`PUSH231-AUDIT.md` PRESENT at start+end snapshots (4179 B)
`PUSH230-AUDIT.md` PRESENT at start+end snapshots (4405 B)
`TMPIMAGE178-AUDIT.md` PRESENT at start+end snapshots (22436 B)
`STATUS139-AUDIT.md` PRESENT at start+end snapshots (45260 B)
`ASSETS170-AUDIT.md` PRESENT at start+end snapshots (22714 B)
`ASSETS172-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 0c07af97866a1133a8acaa23a5c8ae37c56579ac per brief/ASSETS171 live (`0c07af97866a1133a8acaa23a5c8ae37c56579ac`, token form as found `0c07af97`) (PUSH232 may land) — live HEAD at start snapshot abaa5edc9a314386a75e4422dfe3fca5ed8b737c (token abaa5edc, short abaa5ed), unchanged at end snapshot abaa5edc:
  briefed token 0c07af97 is parent at start and end; parent 0c07af97866a1133a8acaa23a5c8ae37c56579ac token 0c07af97, grandparent fb043f043a1b461c2142c02deaaffe4ab57be320 token fb043f04.
  PUSH232 audit PRESENT at start+end snapshots; PUSH231 audit PRESENT at start+end snapshots; PUSH232 may land (record commit may land after push232 record audit).
  `PUSH232-AUDIT.md` `PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B).
  `PUSH231-AUDIT.md` `PUSH231-AUDIT.md` PRESENT at start+end snapshots (4179 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets172-snapshot.log`): HEAD_SHORT abaa5ed, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`, parent `0c07af97866a1133a8acaa23a5c8ae37c56579ac` (token 0c07af97, short 0c07af9), grandparent `fb043f043a1b461c2142c02deaaffe4ab57be320` (token fb043f04, short fb043f0), subject `work: push231 record, status138, release132, health158, assets145, tmpimage133`.

- Recorded end snapshot (`logs/phase-assets172-snapshot-end.log`): HEAD_SHORT abaa5ed, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`, parent `0c07af97866a1133a8acaa23a5c8ae37c56579ac` (token 0c07af97), grandparent `fb043f043a1b461c2142c02deaaffe4ab57be320` (token fb043f04), subject `work: push231 record, status138, release132, health158, assets145, tmpimage133`. HEAD UNCHANGED between formal start and end snapshots (abaa5edc at start and end; PUSH232 may land):

ANC0 abaa5edc9a314386a75e4422dfe3fca5ed8b737c 0c07af97866a1133a8acaa23a5c8ae37c56579ac work: push231 record, status138, release132, health158, assets145, tmpimage133
ANC1 0c07af97866a1133a8acaa23a5c8ae37c56579ac fb043f043a1b461c2142c02deaaffe4ab57be320 work: push230 record, status137, release131, health157, assets144, tmpimage132
ANC2 fb043f043a1b461c2142c02deaaffe4ab57be320 40d57714f1b59f7132a9eba0db8d054095780421 work: push229 record, status136, release130, health156, assets143, tmpimage131

- HEAD actual: abaa5edc at start snapshot and abaa5edc at end snapshot — start full abaa5edc9a314386a75e4422dfe3fca5ed8b737c verified above; end full abaa5edc9a314386a75e4422dfe3fca5ed8b737c verified above; tokens abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 0c07af97866a1133a8acaa23a5c8ae37c56579ac carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH232 record bundle lands after end snapshot it will show there.

PUSH232 may land note: `PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B); `PUSH231-AUDIT.md` `PUSH231-AUDIT.md` PRESENT at start+end snapshots (4179 B); PUSH232 record commit not yet HEAD at end snapshot (HEAD now abaa5edc9a314386a75e4422dfe3fca5ed8b737c full as found, briefed 0c07af97866a1133a8acaa23a5c8ae37c56579ac token form as found 0c07af97 is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (0c07af97 token form as found briefed HEAD, abaa5edc actual HEAD start/end, 0c07af97 actual HEAD parent, parent and ancestor chain + full forms).

PUSH232 may land note carried for continuity.
PUSH231 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets172.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7763058688`, gate 7441920000 + margin 321138688 + arithmetic 7763058688-7441920000=321138688 + PASS, end DF 7760683008 delta -2375680 + arithmetic 7760683008-7763058688=-2375680 + end margin 318763008, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, abaa5edc9a314386a75e4422dfe3fca5ed8b737c full HEAD actual token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac briefed/parent token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 briefed/grandparent token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 briefed/grand-great-grandparent token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 briefed/grand-great-grandparent token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token + 0c07af97 token form as found, PUSH232 may land + PUSH231 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets172-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets172/seed-audit.md`, df token flipped DF_FREE 7763058688 to DF_FREE 7763058687, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets172-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets172-harness-postclean.log`), seed FAIL (`logs/phase-assets172-seed-postclean.log`), scratch absent verified (`logs/phase-assets172-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets172-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets172.py`, `logs/phase-assets172-*.log`.
