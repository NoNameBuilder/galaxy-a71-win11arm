# ASSETS184 audit — disk + out/ assets snapshot #184 (report only)

Lane ASSETS184. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets184/` (removed at end, verified absent).
Logs: `logs/phase-assets184-*.log`. Harness: `scripts/test-assets184.py`.

Sources read: `ASSETS183-AUDIT.md` (DF 7696945152->7696883712, HEAD 922e45fc PUSH239),
`TMPIMAGE190-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE190-AUDIT.md` PRESENT at start+end snapshots (20964 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00, fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00, probe DF 7688757248),
`STATUS147-AUDIT.md` sibling snapshot-or-absent (`STATUS147-AUDIT.md` PRESENT at start+end snapshots (56031 B), start DF 7696777216).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets184-snapshot.log`, rc0, scratch `tmp/phase-assets184/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets184-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets184-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T07:59:40.890800+02:00 start, 2026-12-12T07:59:47.995713+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS183: TMPIMAGE190-AUDIT.md PRESENT at start+end snapshots (20964 B) (was ABSENT at ASSETS183 snapshots, now landed; also absent at first probe seconds before formal start snapshot, present at formal start); STATUS147-AUDIT.md PRESENT at start+end snapshots (56031 B) (was ABSENT at ASSETS183 snapshots, now landed; absent at first probe, present at formal start); PUSH239-AUDIT.md PRESENT at start+end snapshots (4140 B) (was ABSENT at ASSETS183 snapshots, now landed); ASSETS183-AUDIT.md PRESENT at start+end snapshots (22253 B); PUSH240-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected token 922e45fc4ac9995de5bff6fe60388457b6404590 (token form as found 922e45fc) -> start snapshot actual full 922e45fc4ac9995de5bff6fe60388457b6404590 (token 922e45fc, parent 7d53cd4c; HEAD unchanged, still push238 record despite PUSH239 audit present); end snapshot actual same 922e45fc unchanged (PUSH240 may land note). End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS183/TMPIMAGE190; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets184-snapshot.log`):
DF_FREE 7687168000

Arithmetic: 7687168000-7441920000=245248000
Arithmetic: 7685918720-7687168000=-1249280
Arithmetic: 7685918720-7441920000=243998720
Arithmetic: 7687168000-7696945152=-9777152
Arithmetic: 7687168000-7696883712=-9715712
Arithmetic: 7687168000-7700709376=-13541376
Arithmetic: 7687168000-7702908928=-15740928
Arithmetic: 7687168000-7688757248=-1589248
Arithmetic: 7687168000-7696777216=-9609216
Arithmetic: 7687168000-7702106112=-14938112
Arithmetic: 7687168000-7712190464=-25022464
Arithmetic: 7688757248-7441920000=246837248
Arithmetic: 7696777216-7441920000=254857216
Arithmetic: 356787644-356787644=0

| ASSETS184 now (start snapshot) | 7687168000 | — |
| ASSETS184 end snapshot | 7685918720 | -1249280 |
| ASSETS184 vs ASSETS183 start baseline | 7696945152 | -9777152 |
| ASSETS184 vs ASSETS183 end baseline | 7696883712 | -9715712 |
| ASSETS184 vs ASSETS182 start baseline | 7700709376 | -13541376 |
| ASSETS184 vs ASSETS182 end baseline | 7702908928 | -15740928 |
| ASSETS184 vs TMPIMAGE190 probe baseline | 7688757248 | -1589248 |
| ASSETS184 vs STATUS147 start baseline | 7696777216 | -9609216 |
| ASSETS184 vs TMPIMAGE189 probe baseline | 7702106112 | -14938112 |
| ASSETS184 vs TMPIMAGE188 probe baseline | 7712190464 | -25022464 |
| Build gate | 7441920000 | 245248000 margin now |

Gate verdict: live free 7687168000 B ≥ 7441920000 B build gate — PASS, margin +245248000 B. Vs ASSETS183 start 7696945152: -9777152 B (margin +255025152); vs ASSETS183 end 7696883712: -9715712 B (margin +254963712); vs TMPIMAGE190 probe 7688757248: -1589248 B (margin +246837248); vs STATUS147 start 7696777216: -9609216 B (margin +254857216); vs TMPIMAGE189 probe 7702106112: -14938112 B (margin +260186112). STATUS147 `STATUS147-AUDIT.md` PRESENT at start+end snapshots (56031 B); TMPIMAGE190 `TMPIMAGE190-AUDIT.md` PRESENT at start+end snapshots (20964 B); ASSETS183 `ASSETS183-AUDIT.md` PRESENT at start+end snapshots (22253 B).

All baselines margins: ASSETS183 start baseline +255025152, ASSETS183 end baseline +254963712, ASSETS182 start baseline +258789376, ASSETS182 end baseline +260988928, TMPIMAGE190 probe baseline +246837248, STATUS147 start baseline +254857216, TMPIMAGE189 probe baseline +260186112, TMPIMAGE188 probe baseline +270270464; this lane start +245248000; this lane end +243998720 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7687168000 -> 7685918720 -1249280 B, still PASS margin +243998720 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~255MB declining series — watch gate; margin ~245MB declining series — watch gate; ASSETS183 start +255025152 (~255MB declining series — watch gate) / end +254963712 (~254MB declining series — watch gate); this lane 7687168000 B start / 7685918720 B end, watch gate. Note start point 7687168000 comparisons: vs 183 start -9777152 B, vs 183 end -9715712 B, vs TMPIMAGE190 probe -1589248 B, vs STATUS147 start -9609216 B, vs TMPIMAGE189 probe -14938112 B; within-lane delta -1249280 B, volatility dominates single points — watch gate. Margin fell ~9.7 MB vs ASSETS183 end in one cycle; gate still PASS but declining series continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets184-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS183 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE190/STATUS147/ASSETS183 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE190. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets184-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS183 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS183 start 12.481/13.985/12.485; ASSETS183 end 12.480/13.984/12.484; TMPIMAGE189 probe 12.499/14.003/12.502 carried; TMPIMAGE188 probe 12.540/14.044/12.544 carried;
at this lane start 12.449/13.953/12.453h remaining (44816/50231/44830s);
at this lane end 12.447/13.951/12.451h remaining (44809/50224/44823s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE190 sibling (this lane — `TMPIMAGE190-AUDIT.md` PRESENT at start+end snapshots (20964 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE190-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS147-AUDIT.md` sibling `STATUS147-AUDIT.md` PRESENT at start+end snapshots (56031 B).
`ASSETS183-AUDIT.md` sibling `ASSETS183-AUDIT.md` PRESENT at start+end snapshots (22253 B).

`TMPIMAGE190-AUDIT.md` PRESENT at start+end snapshots (20964 B)
`TMPIMAGE189-AUDIT.md` PRESENT at start+end snapshots (20744 B)
`TMPIMAGE188-AUDIT.md` PRESENT at start+end snapshots (20430 B)
`TMPIMAGE187-AUDIT.md` PRESENT at start+end snapshots (20540 B)
`TMPIMAGE186-AUDIT.md` PRESENT at start+end snapshots (20638 B)
`STATUS147-AUDIT.md` PRESENT at start+end snapshots (56031 B)
`STATUS146-AUDIT.md` PRESENT at start+end snapshots (56077 B)
`STATUS145-AUDIT.md` PRESENT at start+end snapshots (54337 B)
`STATUS144-AUDIT.md` PRESENT at start+end snapshots (52031 B)
`ASSETS183-AUDIT.md` PRESENT at start+end snapshots (22253 B)
`ASSETS182-AUDIT.md` PRESENT at start+end snapshots (20987 B)
`ASSETS181-AUDIT.md` PRESENT at start+end snapshots (19737 B)
`ASSETS180-AUDIT.md` PRESENT at start+end snapshots (19325 B)
`ASSETS179-AUDIT.md` PRESENT at start+end snapshots (19017 B)
`ASSETS178-AUDIT.md` PRESENT at start+end snapshots (19340 B)
`PUSH240-AUDIT.md` ABSENT at start+end snapshots
`PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B)
`PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B)
`PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B)
`PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B)
`PUSH235-AUDIT.md` PRESENT at start+end snapshots (4574 B)
`ASSETS184-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 922e45fc4ac9995de5bff6fe60388457b6404590 per brief/ASSETS183 actual (token form as found `922e45fc`) (PUSH240 may land) — live HEAD at start snapshot 922e45fc4ac9995de5bff6fe60388457b6404590 (token 922e45fc, short 922e45f, parent 7d53cd4c; HEAD unchanged, still push238 record), unchanged at end snapshot 922e45fc:
  briefed token 922e45fc is HEAD at start and end; actual HEAD 922e45fc4ac9995de5bff6fe60388457b6404590 token 922e45fc, parent 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f token 7d53cd4c, grandparent a3078cf82f89862211c657b8a780f5773d711774 token a3078cf8.
  PUSH239 audit PRESENT at start+end snapshots (4140 B) but HEAD is still push238 record; PUSH240 audit ABSENT at start+end snapshots; PUSH238 audit PRESENT at start+end snapshots; PUSH237 audit PRESENT at start+end snapshots; PUSH240 may land (record commit may land after push240 record audit).
  `PUSH238-AUDIT.md` `PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B).
  `PUSH239-AUDIT.md` `PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B).
  `PUSH240-AUDIT.md` `PUSH240-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B).
  `PUSH236-AUDIT.md` `PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets184-snapshot.log`): HEAD_SHORT 922e45f, token 922e45fc, token 922e45f, token 7d53cd4c, token 7d53cd4, token a3078cf8, token a3078cf, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `922e45fc4ac9995de5bff6fe60388457b6404590`, parent `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (token 7d53cd4c, short 7d53cd4), grandparent `a3078cf82f89862211c657b8a780f5773d711774` (token a3078cf8, short a3078cf), subject `work: push238 record, status145, release139, health165, assets152, tmpimage140`.

- Recorded end snapshot (`logs/phase-assets184-snapshot-end.log`): HEAD_SHORT 922e45f, token 922e45fc, token 922e45f, token 7d53cd4c, token 7d53cd4, token a3078cf8, token a3078cf, token 9f6aa7f4, token 9f6aa7f, token 106f87e2, token 106f87e, token 2e7d736e, token 2e7d736, token a2aa749d, token a2aa749, token abaa5edc, token abaa5ed, token 0c07af97, token 0c07af9, token fb043f04, token fb043f0, token 40d57714, token 40d5771, token 67187280, token 6718728, token 9a483dfe, token 9a483df, HEAD_FULL `922e45fc4ac9995de5bff6fe60388457b6404590`, parent `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (token 7d53cd4c), grandparent `a3078cf82f89862211c657b8a780f5773d711774` (token a3078cf8), subject `work: push238 record, status145, release139, health165, assets152, tmpimage140`. HEAD UNCHANGED between formal start and end snapshots (922e45fc at start and end; PUSH240 may land):

ANC0 922e45fc4ac9995de5bff6fe60388457b6404590 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f work: push238 record, status145, release139, health165, assets152, tmpimage140
ANC1 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f a3078cf82f89862211c657b8a780f5773d711774 work: push237 record, status144, release138, health164, assets151, tmpimage139
ANC2 a3078cf82f89862211c657b8a780f5773d711774 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 work: push236 record, status143, release137, health163, assets150, tmpimage138
ANC3 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 106f87e2628c54c5cf884cc8444c5c431adb8d8d work: push235 record, status142, release136, health162, assets149, tmpimage137

- HEAD actual: 922e45fc at start snapshot and 922e45fc at end snapshot — start full 922e45fc4ac9995de5bff6fe60388457b6404590 verified above; end full 922e45fc4ac9995de5bff6fe60388457b6404590 verified above; tokens 922e45fc4ac9995de5bff6fe60388457b6404590, 922e45fc, 922e45f, 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f, 7d53cd4c, 7d53cd4, a3078cf82f89862211c657b8a780f5773d711774, a3078cf8, a3078cf, 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52, 9f6aa7f4, 9f6aa7f, 106f87e2628c54c5cf884cc8444c5c431adb8d8d, 106f87e2, 106f87e, 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f, 2e7d736e, 2e7d736, a2aa749d164da4df6faaab91f65fe6ef3becaf55, a2aa749d, a2aa749, abaa5edc9a314386a75e4422dfe3fca5ed8b737c, abaa5edc, abaa5ed, 0c07af97866a1133a8acaa23a5c8ae37c56579ac, 0c07af97, 0c07af9, fb043f043a1b461c2142c02deaaffe4ab57be320, fb043f04, fb043f0, 40d57714f1b59f7132a9eba0db8d054095780421, 40d57714, 40d5771, 67187280a58b5349dda8b4e67b6e7c73b024ab10, 67187280, 6718728, 9a483dfe1cec786fc26dc355e25907ff7e03d99b, 9a483dfe, 9a483df, 178e77456dd6293acb52d7cb56d6aca2bd24464a, 178e7745, 178e774, 74dc6b17baab25dfb168ef098eaaa00c2b8c5807, 74dc6b17, 74dc6b1, ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8, ec580bf3, ec580bf, b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f, b0ba53a8, b0ba53a carried; briefed token 922e45fc4ac9995de5bff6fe60388457b6404590 confirmed as HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH240 record bundle lands after end snapshot it will show there.

PUSH240 may land note: `PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B) and HEAD is push238 record; `PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B); `PUSH240-AUDIT.md` ABSENT at start+end snapshots; `PUSH237-AUDIT.md` `PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B); `PUSH236-AUDIT.md` `PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B); PUSH240 record commit not yet HEAD at end snapshot (HEAD now 922e45fc4ac9995de5bff6fe60388457b6404590 full as found, briefed 922e45fc4ac9995de5bff6fe60388457b6404590 token form as found 922e45fc is HEAD, 7d53cd4c token form as found is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (922e45fc token form as found briefed HEAD, 922e45fc actual HEAD start/end, 7d53cd4c actual HEAD parent, parent and ancestor chain + full forms).

PUSH240 may land note carried for continuity.
PUSH239 may land note carried for continuity.
PUSH238 may land note carried for continuity.
PUSH237 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets184.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7687168000`, gate 7441920000 + margin 245248000 + arithmetic 7687168000-7441920000=245248000 + PASS, end DF 7685918720 delta -1249280 + arithmetic 7685918720-7687168000=-1249280 + end margin 243998720, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 922e45fc4ac9995de5bff6fe60388457b6404590 full HEAD actual token + 922e45fc token + 922e45f token + 7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f parent token + 7d53cd4c token + 7d53cd4 token + a3078cf82f89862211c657b8a780f5773d711774 token + a3078cf8 token + a3078cf token + 9f6aa7f446d6d734eb48143b6feb99d0d99c5a52 token + 9f6aa7f4 token + 9f6aa7f token + 106f87e2628c54c5cf884cc8444c5c431adb8d8d token + 106f87e2 token + 106f87e token + 2e7d736edfa59509ec5025d7c664f8d6a2c4f77f token + 2e7d736e token + 2e7d736 token + a2aa749d164da4df6faaab91f65fe6ef3becaf55 token + a2aa749d token + a2aa749 token + abaa5edc9a314386a75e4422dfe3fca5ed8b737c token + abaa5edc token + abaa5ed token + 0c07af97866a1133a8acaa23a5c8ae37c56579ac token + 0c07af97 token + 0c07af9 token + fb043f043a1b461c2142c02deaaffe4ab57be320 token + fb043f04 token + fb043f0 token + 40d57714f1b59f7132a9eba0db8d054095780421 token + 40d57714 token + 40d5771 token + 67187280a58b5349dda8b4e67b6e7c73b024ab10 token + 67187280 token + 6718728 token + 9a483dfe token + 9a483df token + 178e77456dd6293acb52d7cb56d6aca2bd24464a token + 178e7745 token + 178e774 token + 74dc6b17 token + 74dc6b1 token + ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8 token + ec580bf3 token + ec580bf token, PUSH240 may land + PUSH239 may land + PUSH238 may land + PUSH237 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets184-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets184/seed-audit.md`, df token flipped DF_FREE 7687168000 to DF_FREE 7687168001, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets184-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets184-harness-postclean.log`), seed FAIL (`logs/phase-assets184-seed-postclean.log`), scratch absent verified (`logs/phase-assets184-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets184-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets184.py`, `logs/phase-assets184-*.log`.
