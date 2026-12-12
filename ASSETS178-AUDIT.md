# ASSETS178 audit — disk + out/ assets snapshot #178 (report only)

Lane ASSETS178. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets178/` (removed at end, verified absent).
Logs: `logs/phase-assets178-*.log`. Harness: `scripts/test-assets178.py`.

Sources read: `ASSETS177-AUDIT.md` (DF 7732498432->7731777536, HEAD snapshot 106f87e2628c54c5cf884cc8444c5c431adb8d8d / live post PUSH235 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52),
`TMPIMAGE185-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE185-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00),
`STATUS144-AUDIT.md` sibling snapshot-or-absent (`STATUS144-AUDIT.md` ABSENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets178-snapshot.log`, rc0, scratch `tmp/phase-assets178/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets178-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets178-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:49:46.640104+02:00 start, 2026-12-12T07:49:50.057117+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS177: TMPIMAGE185-AUDIT.md PRESENT at start+end snapshots (was TMPIMAGE184-AUDIT.md PRESENT at ASSETS177 snapshots); STATUS144-AUDIT.md ABSENT at start+end snapshots (was STATUS143-AUDIT.md PRESENT at ASSETS177 snapshots); ASSETS177-AUDIT.md PRESENT at start+end snapshots (20712 B); PUSH236-AUDIT.md PRESENT at start+end snapshots (4372 B, was ABSENT at ASSETS177 snapshots); PUSH237-AUDIT.md ABSENT at start+end snapshots; PUSH235-AUDIT.md PRESENT at start+end snapshots (4574 B); HEAD brief-expected token 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 (token form as found 9f6aa7f4) -> start snapshot actual full 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 (token 9f6aa7f4, parent 106f87e2; PUSH236 audit landed, HEAD push235 record), end snapshot actual same 9f6aa7f4 unchanged (PUSH237 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM hours/seconds rounding only; all sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS177/TMPIMAGE185; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets178-snapshot.log`):
DF_FREE 7719735296

Arithmetic: 7719735296-7441920000=277815296
Arithmetic: 7722266624-7719735296=2531328
Arithmetic: 7722266624-7441920000=280346624
Arithmetic: 7719735296-7732498432=-12763136
Arithmetic: 7719735296-7731777536=-12042240
Arithmetic: 7719735296-7729848320=-10113024
Arithmetic: 7719735296-7729963008=-10227712
Arithmetic: 356787644-356787644=0

| ASSETS178 now (start snapshot) | 7719735296 | — |
| ASSETS178 end snapshot | 7722266624 | 2531328 |
| ASSETS178 vs ASSETS177 start baseline | 7732498432 | -12763136 |
| ASSETS178 vs ASSETS177 end baseline | 7731777536 | -12042240 |
| ASSETS178 vs TMPIMAGE185 probe baseline | 7729848320 | -10113024 |
| ASSETS178 vs TMPIMAGE184 probe baseline | 7729963008 | -10227712 |
| Build gate | 7441920000 | 277815296 margin now |

Gate verdict: live free 7719735296 B ≥ 7441920000 B build gate — PASS, margin +277815296 B. Vs ASSETS177 start 7732498432: -12763136 B (margin +290578432); vs ASSETS177 end 7731777536: -12042240 B (margin +289857536); vs TMPIMAGE185 probe 7729848320: -10113024 B (margin +287926320). STATUS144 `STATUS144-AUDIT.md` ABSENT at start+end snapshots; TMPIMAGE185 `TMPIMAGE185-AUDIT.md` PRESENT at start+end snapshots (20367 B); ASSETS177 `ASSETS177-AUDIT.md` PRESENT at start+end snapshots (20712 B).

All baselines margins: ASSETS177 start baseline +290578432, ASSETS177 end baseline +289857536, TMPIMAGE185 probe baseline +287926320, TMPIMAGE184 probe baseline +288043008; this lane start +277815296; this lane end +280346624 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7719735296 -> 7722266624 2531328 B, still PASS margin +280346624 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~289MB declining series — watch gate; margin ~277MB declining series — watch gate; ASSETS177 start +290578432 (~290MB declining series — watch gate) / end +289857536 (~289MB declining series — watch gate); this lane 7719735296 B start / 7722266624 B end, watch gate. Note start point 7719735296 comparisons: vs 177 start -12763136 B, vs 177 end -12042240 B, vs TMPIMAGE185 probe -10113024 B; within-lane delta 2531328 B, volatility dominates single points — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets178-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS177 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE185/STATUS144/ASSETS177 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE185. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets178-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS177 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except hours rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS177 start 12.646/14.15/12.65; ASSETS177 end 12.645/14.149/12.648; TMPIMAGE185 probe 12.631/14.135/12.635;
at this lane start 12.614/14.118/12.618h remaining (45410/50825/45424s);
at this lane end 12.613/14.117/12.617h remaining (45406/50821/45420s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE185 sibling (this lane — `TMPIMAGE185-AUDIT.md` PRESENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE185-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS144-AUDIT.md` sibling `STATUS144-AUDIT.md` ABSENT at start+end snapshots.
`ASSETS177-AUDIT.md` sibling `ASSETS177-AUDIT.md` PRESENT at start+end snapshots (20712 B).

`TMPIMAGE185-AUDIT.md` PRESENT at start+end snapshots (20367 B)
`STATUS144-AUDIT.md` ABSENT at start+end snapshots
`ASSETS177-AUDIT.md` PRESENT at start+end snapshots (20712 B)
`PUSH237-AUDIT.md` ABSENT at start+end snapshots
`PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B)
`PUSH235-AUDIT.md` PRESENT at start+end snapshots (4574 B)
`PUSH234-AUDIT.md` PRESENT at start+end snapshots (4238 B)
`PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B)
`TMPIMAGE184-AUDIT.md` PRESENT at start+end snapshots (20364 B)
`STATUS143-AUDIT.md` PRESENT at start+end snapshots (51092 B)
`STATUS142-AUDIT.md` PRESENT at start+end snapshots (49654 B)
`ASSETS176-AUDIT.md` PRESENT at start+end snapshots (20463 B)
`ASSETS175-AUDIT.md` PRESENT at start+end snapshots (19258 B)
`ASSETS178-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 per brief/ASSETS177 live (`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, token form as found `9f6aa7f4`) (PUSH237 may land) — live HEAD at start snapshot 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 (token 9f6aa7f4, short 9f6aa7f), unchanged at end snapshot 9f6aa7f4:
  briefed token 9f6aa7f4 is HEAD at start and end; parent 106f87e2628c54c5cf884cc8444c5c431adb8d8d token 106f87e2, grandparent 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f token 2e7d736e.
  PUSH236 audit PRESENT at start+end snapshots; PUSH237 audit ABSENT at start+end snapshots; PUSH235 audit PRESENT at start+end snapshots; PUSH237 may land (record commit may land after push236/push237 record audit).
  `PUSH236-AUDIT.md` `PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B).
  `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH235-AUDIT.md` `PUSH235-AUDIT.md` PRESENT at start+end snapshots (4574 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets178-snapshot.log`): HEAD_SHORT 9f6aa7f, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, parent `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (token 106f87e2, short 106f87e), grandparent `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (token 2e7d736e, short 2e7d736), subject `work: push235 record, status142, release136, health162, assets149, tmpimage137`.

- Recorded end snapshot (`logs/phase-assets178-snapshot-end.log`): HEAD_SHORT 9f6aa7f, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, parent `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (token 106f87e2), grandparent `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (token 2e7d736e), subject `work: push235 record, status142, release136, health162, assets149, tmpimage137`. HEAD UNCHANGED between formal start and end snapshots (9f6aa7f4 at start and end; PUSH237 may land):

ANC0 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 106f87e2628c54c5cf884cc8444c5c431adb8d8d work: push235 record, status142, release136, health162, assets149, tmpimage137
ANC1 106f87e2628c54c5cf884cc8444c5c431adb8d8d 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f work: push234 record, status141, release135, health161, assets148, tmpimage136
ANC2 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f a2aa749d164da4df6faaab91f65fe6ef3becaf55 work: push233 record, status140, release134, health160, assets147, tmpimage135
ANC3 a2aa749d164da4df6faaab91f65fe6ef3becaf55 abaa5edc9a314386a75e4422dfe3fca5ed8b737c work: push232 record, status139, release133, health159, assets146, tmpimage134

- HEAD actual: 9f6aa7f4 at start snapshot and 9f6aa7f4 at end snapshot — start full 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 verified above; end full 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 verified above; tokens 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, 9f6aa7f4, 9f6aa7f, 106f87e2628c54c5cf884cc8444c5c431adb8d8d, 106f87e2, 106f87e, 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, 2e7d736e, 2e7d736, a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 carried.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH237 record bundle lands after end snapshot it will show there.

PUSH237 may land note: `PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B); `PUSH237-AUDIT.md` ABSENT at start+end snapshots; `PUSH235-AUDIT.md` `PUSH235-AUDIT.md` PRESENT at start+end snapshots (4574 B); PUSH237 record commit not yet HEAD at end snapshot (HEAD now 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 full as found, briefed 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 token form as found 9f6aa7f4 is HEAD, 9f6aa7f4 token form as found is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (9f6aa7f4 token form as found briefed HEAD, 9f6aa7f4 actual HEAD start/end, 106f87e2 actual HEAD parent, parent and ancestor chain + full forms).

PUSH237 may land note carried for continuity.
PUSH236 may land note carried for continuity.
PUSH235 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets178.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7719735296`, gate 7441920000 + margin 277815296 + arithmetic 7719735296-7441920000=277815296 + PASS, end DF 7722266624 delta 2531328 + arithmetic 7722266624-7719735296=2531328 + end margin 280346624, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 full HEAD actual token + 9f6aa7f4 token + 9f6aa7f token + 106f87e2628c54c5cf884cc8444c5c431adb8d8d parent token + 106f87e2 token form as found + 106f87e token + 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f grandparent token + 2e7d736e token + 2e7d736 token + a2aa749d164da4df6faaab91f65fe6ef3becaf55 token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token, PUSH237 may land + PUSH236 may land + PUSH235 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets178-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets178/seed-audit.md`, df token flipped DF_FREE 7719735296 to DF_FREE 7719735295, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets178-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets178-harness-postclean.log`), seed FAIL (`logs/phase-assets178-seed-postclean.log`), scratch absent verified (`logs/phase-assets178-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets178-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets178.py`, `logs/phase-assets178-*.log`.
