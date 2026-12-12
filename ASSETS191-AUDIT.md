# ASSETS191 audit — disk + out/ assets snapshot #191 (report only)

Lane ASSETS191. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets191/` (removed at end, verified absent).
Logs: `logs/phase-assets191-*.log`. Harness: `scripts/test-assets191.py`.

Sources read: `ASSETS190-AUDIT.md` (DF 7644524544->7644131328, HEAD snapshot 49b2ba07 / live ceb62d36 PUSH245),
`TMPIMAGE197-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE197-AUDIT.md` PRESENT at start+end snapshots (22126 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS153-AUDIT.md` sibling snapshot-or-absent (`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51211 B); absent at initial read attempt, landed before start snapshot).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets191-snapshot.log`, rc0, scratch `tmp/phase-assets191/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets191-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets191-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:15:14.716461+02:00 start, 2026-12-12T08:15:19.112466+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS190: TMPIMAGE197-AUDIT.md PRESENT at start+end snapshots (22126 B) (new sibling, landed); STATUS153-AUDIT.md PRESENT at start+end snapshots (51211 B) (new sibling, landed); PUSH245-AUDIT.md PRESENT at start+end snapshots (4506 B) (was ABSENT at ASSETS190 snapshots, now present); PUSH246-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected token ceb62d36 (token form as found ceb62d36, full ceb62d36a35f3e13f57d17ab534cae2bcde97ac4) -> start snapshot actual full ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 (token ceb62d36, same; HEAD now push244 record/PUSH245 commit, PUSH246 may land note); end snapshot actual same ceb62d36 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS190/TMPIMAGE197/STATUS153; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets191-snapshot.log`):
DF_FREE 7643791360

Arithmetic: 7643791360-7441920000=201871360
Arithmetic: 7646154752-7643791360=2363392
Arithmetic: 7646154752-7441920000=204234752
Arithmetic: 7643791360-7644524544=-733184
Arithmetic: 7643791360-7644131328=-339968
Arithmetic: 7643791360-7655202816=-11411456
Arithmetic: 7643791360-7654846464=-11055104
Arithmetic: 7643791360-7663484928=-19693568
Arithmetic: 7643791360-7662034944=-18243584
Arithmetic: 7643791360-7667908608=-24117248
Arithmetic: 7643791360-7671705600=-27914240
Arithmetic: 7643791360-7659597824=-15806464
Arithmetic: 7643791360-7655653376=-11862016
Arithmetic: 7643791360-7643394048=397312
Arithmetic: 7643791360-7645155328=-1363968
Arithmetic: 7643791360-7645011968=-1220608
Arithmetic: 356787644-356787644=0

| ASSETS191 now (start snapshot) | 7643791360 | — |
| ASSETS191 end snapshot | 7646154752 | +2363392 |
| ASSETS191 vs ASSETS190 start baseline | 7644524544 | -733184 |
| ASSETS191 vs ASSETS190 end baseline | 7644131328 | -339968 |
| ASSETS191 vs ASSETS189 start baseline | 7655202816 | -11411456 |
| ASSETS191 vs ASSETS189 end baseline | 7654846464 | -11055104 |
| ASSETS191 vs ASSETS188 start baseline | 7663484928 | -19693568 |
| ASSETS191 vs ASSETS188 end baseline | 7662034944 | -18243584 |
| ASSETS191 vs ASSETS187 start baseline | 7667908608 | -24117248 |
| ASSETS191 vs ASSETS187 end baseline | 7671705600 | -27914240 |
| ASSETS191 vs TMPIMAGE197 probe baseline | 7643394048 | +397312 |
| ASSETS191 vs TMPIMAGE196 probe baseline | 7655653376 | -11862016 |
| ASSETS191 vs TMPIMAGE195 probe baseline | 7659597824 | -15806464 |
| ASSETS191 vs STATUS153 start baseline | 7645155328 | -1363968 |
| ASSETS191 vs STATUS153 end baseline | 7645011968 | -1220608 |
| Build gate | 7441920000 | 201871360 margin now |

Gate verdict: live free 7643791360 B ≥ 7441920000 B build gate — PASS, margin +201871360 B. Vs ASSETS190 start 7644524544: -733184 B (margin +202604544); vs ASSETS190 end 7644131328: -339968 B (margin +202211328); vs ASSETS189 start 7655202816: -11411456 B (margin +213282816); vs ASSETS189 end 7654846464: -11055104 B (margin +212926464); vs TMPIMAGE197 probe 7643394048: +397312 B (margin +201474048); vs TMPIMAGE196 probe 7655653376: -11862016 B (margin +213733376); vs STATUS153 start 7645155328: -1363968 B (margin +203235328); vs STATUS153 end 7645011968: -1220608 B (margin +203091968). STATUS153 `STATUS153-AUDIT.md` PRESENT at start+end snapshots (51211 B); TMPIMAGE197 `TMPIMAGE197-AUDIT.md` PRESENT at start+end snapshots (22126 B); ASSETS190 `ASSETS190-AUDIT.md` PRESENT at start+end snapshots (19786 B).

All baselines margins: ASSETS190 start baseline +202604544, ASSETS190 end baseline +202211328, ASSETS189 start baseline +213282816, ASSETS189 end baseline +212926464, ASSETS188 start baseline +221564928, ASSETS188 end baseline +220114944, ASSETS187 start baseline +225988608, ASSETS187 end baseline +229785600, TMPIMAGE197 probe baseline +201474048, TMPIMAGE196 probe baseline +213733376, TMPIMAGE195 probe baseline +217677824, STATUS153 start baseline +203235328, STATUS153 end baseline +203091968; this lane start +201871360; this lane end +204234752 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7643791360 -> 7646154752 +2363392 B, still PASS margin +204234752 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~202MB declining series — watch gate; margin ~202MB declining series — watch gate; ASSETS190 start +202604544 (margin ~202MB declining series — watch gate) / end +202211328 (~202MB); this lane 7643791360 B start / 7646154752 B end, watch gate. Note start point 7643791360 comparisons: vs 190 start -733184 B, vs 190 end -339968 B, vs 189 start -11411456 B, vs TMPIMAGE197 probe +397312 B, vs STATUS153 start -1363968 B; within-lane delta +2363392 B, volatility dominates single points — watch gate. Margin fell ~0.7 MB vs ASSETS190 start in one cycle but end margin rebounded to 204234752 B; gate still PASS but declining series continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets191-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS190 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE197/STATUS153/ASSETS190 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE197. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets191-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS190 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS190 start 12.215/13.719/12.218 (43972/49387/43986s); ASSETS190 end 12.213/13.717/12.217 (43967/49382/43981s); TMPIMAGE197 probe 12.212/13.716/12.216;
at this lane start 12.19/13.694/12.193h remaining (43882/49297/43896s);
at this lane end 12.188/13.692/12.192h remaining (43877/49292/43891s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE197 sibling (this lane — `TMPIMAGE197-AUDIT.md` PRESENT at start+end snapshots (22126 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE197-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS153-AUDIT.md` sibling `STATUS153-AUDIT.md` PRESENT at start+end snapshots (51211 B).
`ASSETS190-AUDIT.md` sibling `ASSETS190-AUDIT.md` PRESENT at start+end snapshots (19786 B).

`TMPIMAGE197-AUDIT.md` PRESENT at start+end snapshots (22126 B)
`TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B)
`TMPIMAGE195-AUDIT.md` PRESENT at start+end snapshots (21608 B)
`TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)
`STATUS153-AUDIT.md` PRESENT at start+end snapshots (51211 B)
`STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B)
`STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)
`STATUS150-AUDIT.md` PRESENT at start+end snapshots (53495 B)
`ASSETS190-AUDIT.md` PRESENT at start+end snapshots (19786 B)
`ASSETS189-AUDIT.md` PRESENT at start+end snapshots (19433 B)
`ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B)
`PUSH246-AUDIT.md` ABSENT at start+end snapshots
`PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`ASSETS191-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 per brief/ASSETS190 (token form as found `ceb62d36`) (PUSH246 may land) — live HEAD at start snapshot ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 (token ceb62d36, short ceb62d3, parent 49b2ba07; HEAD now push244 record/PUSH245 commit), unchanged at end snapshot ceb62d36:
  briefed token ceb62d36 confirmed as HEAD; actual HEAD ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token ceb62d36, parent 49b2ba07352a89f295970abaac9808fe93c69c1d token 49b2ba07, grandparent 43511cb63f493157bea60e95539d6c957073e8ad token 43511cb6.
  PUSH246 audit ABSENT at start+end snapshots and HEAD is push244 record/PUSH245 commit; PUSH245 audit PRESENT at start+end snapshots (4506 B); PUSH244 audit PRESENT at start+end snapshots; PUSH243 audit PRESENT at start+end snapshots; PUSH246 may land (record commit may land after push246 record audit).
  `PUSH246-AUDIT.md` `PUSH246-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH245-AUDIT.md` `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B).
  `PUSH244-AUDIT.md` `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B).
  `PUSH243-AUDIT.md` `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets191-snapshot.log`): HEAD_SHORT ceb62d3, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, parent `49b2ba07352a89f295970abaac9808fe93c69c1d` (token 49b2ba07, short 49b2ba0), grandparent `43511cb63f493157bea60e95539d6c957073e8ad` (token 43511cb6, short 43511cb), subject `work: push244 record, status151, release145, health171, assets158, tmpimage146`.

- Recorded end snapshot (`logs/phase-assets191-snapshot-end.log`): HEAD_SHORT ceb62d3, token ceb62d36, token ceb62d3, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, HEAD_FULL `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`, parent `49b2ba07352a89f295970abaac9808fe93c69c1d` (token 49b2ba07), grandparent `43511cb63f493157bea60e95539d6c957073e8ad` (token 43511cb6), subject `work: push244 record, status151, release145, health171, assets158, tmpimage146`. HEAD UNCHANGED between formal start and end snapshots (ceb62d36 at start and end; PUSH246 may land):

ANC0 ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 49b2ba07352a89f295970abaac9808fe93c69c1d work: push244 record, status151, release145, health171, assets158, tmpimage146
ANC1 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push243 record, status150, release144, health170, assets157, tmpimage145
ANC2 43511cb63f493157bea60e95539d6c957073e8ad d7cae828732e1e0595b637fa171eeadd80a7375a work: push242 record, status149, release143, health169, assets156, tmpimage144
ANC3 d7cae828732e1e0595b637fa171eeadd80a7375a 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 work: push241 record, status148, release142, health168, assets155, tmpimage143
ANC4 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca work: push240 record, status147, release141, health167, assets154, tmpimage142

- HEAD actual: ceb62d36 at start snapshot and ceb62d36 at end snapshot — start full ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 verified above; end full ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 verified above; tokens ceb62d36a35f3e13f57d17ab534cae2bcde97ac4, ceb62d36, ceb62d3, 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc4ac9995de5bff6fe60388457b6404590, 922e45fc, 922e45f carried; briefed token ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 found as HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH246 record bundle lands after end snapshot it will show there.

PUSH246 may land note: `PUSH246-AUDIT.md` ABSENT at start+end snapshots and HEAD is push244 record/PUSH245 commit; `PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B); `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B); `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B); PUSH246 record commit not yet HEAD at end snapshot (HEAD now ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 full as found, briefed ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 token form as found ceb62d36 is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (ceb62d36 token form as found briefed, ceb62d36 actual HEAD start/end, 49b2ba07 actual HEAD parent, parent and ancestor chain + full forms).

PUSH246 may land note carried for continuity.
PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets191.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7643791360`, gate 7441920000 + margin 201871360 + arithmetic 7643791360-7441920000=201871360 + PASS, end DF 7646154752 delta +2363392 + arithmetic 7646154752-7643791360=2363392 + end margin 204234752, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 briefed/actual HEAD token + ceb62d36 token + ceb62d3 token + 49b2ba07352a89f295970abaac9808fe93c69c1d token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH246 may land + PUSH245 may land + PUSH244 may land + PUSH243 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets191-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets191/seed-audit.md`, df token flipped DF_FREE 7643791360 to DF_FREE 7643791361, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets191-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets191-harness-postclean.log`), seed FAIL (`logs/phase-assets191-seed-postclean.log`), scratch absent verified (`logs/phase-assets191-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets191-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets191.py`, `logs/phase-assets191-*.log`.
