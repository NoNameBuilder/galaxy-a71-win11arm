# ASSETS189 audit — disk + out/ assets snapshot #189 (report only)

Lane ASSETS189. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets189/` (removed at end, verified absent).
Logs: `logs/phase-assets189-*.log`. Harness: `scripts/test-assets189.py`.

Sources read: `ASSETS188-AUDIT.md` (DF 7663484928->7662034944, HEAD snapshot d7cae828 / live post 43511cb6 PUSH243),
`TMPIMAGE196-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE196-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS151-AUDIT.md` sibling snapshot-or-absent (`STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets189-snapshot.log`, rc0, scratch `tmp/phase-assets189/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets189-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets189-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:12:00.493671+02:00 start, 2026-12-12T08:12:04.747028+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS188: TMPIMAGE196-AUDIT.md ABSENT at start+end snapshots; TMPIMAGE195-AUDIT.md PRESENT at start+end snapshots (21608 B) (new sibling, landed); STATUS151-AUDIT.md PRESENT at start+end snapshots (56646 B) (new sibling, landed); PUSH244-AUDIT.md ABSENT at start+end snapshots; PUSH243-AUDIT.md PRESENT at start+end snapshots (4428 B) (was ABSENT at ASSETS188 snapshots, now landed); HEAD brief-expected token 43511cb6 (token form as found 43511cb6, full 43511cb63f493157bea60e95539d6c957073e8ad) -> start snapshot actual full 49b2ba07352a89f295970abaac9808fe93c69c1d (token 49b2ba07, parent 43511cb6; HEAD now push243 record, PUSH244 may land note); end snapshot actual same 49b2ba07 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS188/TMPIMAGE195; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets189-snapshot.log`):
DF_FREE 7655202816

Arithmetic: 7655202816-7441920000=213282816
Arithmetic: 7654846464-7655202816=-356352
Arithmetic: 7654846464-7441920000=212926464
Arithmetic: 7655202816-7663484928=-8282112
Arithmetic: 7655202816-7662034944=-6832128
Arithmetic: 7655202816-7667908608=-12705792
Arithmetic: 7655202816-7671705600=-16502784
Arithmetic: 7655202816-7659597824=-4395008
Arithmetic: 7655202816-7668420608=-13217792
Arithmetic: 7655202816-7678676992=-23474176
Arithmetic: 7655202816-7659601920=-4399104
Arithmetic: 356787644-356787644=0

| ASSETS189 now (start snapshot) | 7655202816 | — |
| ASSETS189 end snapshot | 7654846464 | -356352 |
| ASSETS189 vs ASSETS188 start baseline | 7663484928 | -8282112 |
| ASSETS189 vs ASSETS188 end baseline | 7662034944 | -6832128 |
| ASSETS189 vs ASSETS187 start baseline | 7667908608 | -12705792 |
| ASSETS189 vs ASSETS187 end baseline | 7671705600 | -16502784 |
| ASSETS189 vs TMPIMAGE195 probe baseline | 7659597824 | -4395008 |
| ASSETS189 vs TMPIMAGE194 probe baseline | 7668420608 | -13217792 |
| ASSETS189 vs TMPIMAGE192 probe baseline | 7678676992 | -23474176 |
| ASSETS189 vs TMPIMAGE191 probe baseline | 7659601920 | -4399104 |
| Build gate | 7441920000 | 213282816 margin now |

Gate verdict: live free 7655202816 B ≥ 7441920000 B build gate — PASS, margin +213282816 B. Vs ASSETS188 start 7663484928: -8282112 B (margin +221564928); vs ASSETS188 end 7662034944: -6832128 B (margin +220114944); vs ASSETS187 start 7667908608: -12705792 B (margin +225988608); vs ASSETS187 end 7671705600: -16502784 B (margin +229785600); vs TMPIMAGE195 probe 7659597824: -4395008 B (margin +217677824); vs TMPIMAGE194 probe 7668420608: -13217792 B (margin +226500608); vs TMPIMAGE192 probe 7678676992: -23474176 B (margin +236756992); vs TMPIMAGE191 probe 7659601920: -4399104 B (margin +217681920). STATUS151 `STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B); TMPIMAGE196 `TMPIMAGE196-AUDIT.md` ABSENT at start+end snapshots; ASSETS188 `ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B).

All baselines margins: ASSETS188 start baseline +221564928, ASSETS188 end baseline +220114944, ASSETS187 start baseline +225988608, ASSETS187 end baseline +229785600, TMPIMAGE195 probe baseline +217677824, TMPIMAGE194 probe baseline +226500608, TMPIMAGE192 probe baseline +236756992, TMPIMAGE191 probe baseline +217681920; this lane start +213282816; this lane end +212926464 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7655202816 -> 7654846464 -356352 B, still PASS margin +212926464 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~220MB declining series — watch gate; margin ~213MB declining series — watch gate; ASSETS188 start +221564928 (margin ~222MB declining series — watch gate) / end +220114944 (~220MB); this lane 7655202816 B start / 7654846464 B end, watch gate. Note start point 7655202816 comparisons: vs 188 start -8282112 B, vs 188 end -6832128 B, vs 187 start -12705792 B, vs TMPIMAGE195 probe -4395008 B, vs TMPIMAGE194 probe -13217792 B; within-lane delta -356352 B, volatility dominates single points — watch gate. Margin fell ~8.3 MB vs ASSETS188 start in one cycle but end margin 212926464 B; gate still PASS but declining series continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets189-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS188 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE196/STATUS151/ASSETS188 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE195. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets189-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS188 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS188 start 12.296/13.800/12.300 (44266/49681/44280s); ASSETS188 end 12.294/13.798/12.298 (44258/49673/44272s); TMPIMAGE195 probe carried;
at this lane start 12.243/13.748/12.247h remaining (44077/49492/44091s);
at this lane end 12.242/13.746/12.246h remaining (44072/49487/44086s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE196 sibling (this lane — `TMPIMAGE196-AUDIT.md` ABSENT at start+end snapshots, HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE196-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS151-AUDIT.md` sibling `STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B).
`ASSETS188-AUDIT.md` sibling `ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B).

`TMPIMAGE196-AUDIT.md` ABSENT at start+end snapshots
`TMPIMAGE195-AUDIT.md` PRESENT at start+end snapshots (21608 B)
`TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)
`TMPIMAGE193-AUDIT.md` PRESENT at start+end snapshots (21579 B)
`TMPIMAGE192-AUDIT.md` PRESENT at start+end snapshots (21565 B)
`STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)
`STATUS150-AUDIT.md` PRESENT at start+end snapshots (53495 B)
`STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B)
`ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B)
`ASSETS187-AUDIT.md` PRESENT at start+end snapshots (24829 B)
`PUSH244-AUDIT.md` ABSENT at start+end snapshots
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B)
`PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B)
`ASSETS189-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 43511cb63f493157bea60e95539d6c957073e8ad per brief/ASSETS188 live post (token form as found `43511cb6`) (PUSH244 may land) — live HEAD at start snapshot 49b2ba07352a89f295970abaac9808fe93c69c1d (token 49b2ba07, short 49b2ba0, parent 43511cb6; HEAD now push243 record), unchanged at end snapshot 49b2ba07:
  briefed token 43511cb6 confirmed as parent, not HEAD; actual HEAD 49b2ba07352a89f295970abaac9808fe93c69c1d token 49b2ba07, parent 43511cb63f493157bea60e95539d6c957073e8ad token 43511cb6, grandparent d7cae828732e1e0595b637fa171eeadd80a7375a token d7cae828.
  PUSH244 audit ABSENT at start+end snapshots and HEAD is push243 record; PUSH243 audit PRESENT at start+end snapshots; PUSH242 audit PRESENT at start+end snapshots; PUSH241 audit PRESENT at start+end snapshots; PUSH244 may land (record commit may land after push244 record audit).
  `PUSH244-AUDIT.md` `PUSH244-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH243-AUDIT.md` `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B).
  `PUSH242-AUDIT.md` `PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B).
  `PUSH241-AUDIT.md` `PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets189-snapshot.log`): HEAD_SHORT 49b2ba0, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, HEAD_FULL `49b2ba07352a89f295970abaac9808fe93c69c1d`, parent `43511cb63f493157bea60e95539d6c957073e8ad` (token 43511cb6, short 43511cb), grandparent `d7cae828732e1e0595b637fa171eeadd80a7375a` (token d7cae828, short d7cae82), subject `work: push243 record, status150, release144, health170, assets157, tmpimage145`.

- Recorded end snapshot (`logs/phase-assets189-snapshot-end.log`): HEAD_SHORT 49b2ba0, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, HEAD_FULL `49b2ba07352a89f295970abaac9808fe93c69c1d`, parent `43511cb63f493157bea60e95539d6c957073e8ad` (token 43511cb6), grandparent `d7cae828732e1e0595b637fa171eeadd80a7375a` (token d7cae828), subject `work: push243 record, status150, release144, health170, assets157, tmpimage145`. HEAD UNCHANGED between formal start and end snapshots (49b2ba07 at start and end; PUSH244 may land):

ANC0 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push243 record, status150, release144, health170, assets157, tmpimage145
ANC1 43511cb63f493157bea60e95539d6c957073e8ad d7cae828732e1e0595b637fa171eeadd80a7375a work: push242 record, status149, release143, health169, assets156, tmpimage144
ANC2 d7cae828732e1e0595b637fa171eeadd80a7375a 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 work: push241 record, status148, release142, health168, assets155, tmpimage143
ANC3 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca work: push240 record, status147, release141, health167, assets154, tmpimage142
ANC4 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca 922e45fc4ac9995de5bff6fe60388457b6404590 work: push239 record, status146, release140, health166, assets153, tmpimage141

- HEAD actual: 49b2ba07 at start snapshot and 49b2ba07 at end snapshot — start full 49b2ba07352a89f295970abaac9808fe93c69c1d verified above; end full 49b2ba07352a89f295970abaac9808fe93c69c1d verified above; tokens 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc4ac9995de5bff6fe60388457b6404590, 922e45fc, 922e45f carried; briefed token 43511cb63f493157bea60e95539d6c957073e8ad found as parent of actual HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH244 record bundle lands after end snapshot it will show there.

PUSH244 may land note: `PUSH244-AUDIT.md` ABSENT at start+end snapshots and HEAD is push243 record; `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B); `PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B); `PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B); PUSH244 record commit not yet HEAD at end snapshot (HEAD now 49b2ba07352a89f295970abaac9808fe93c69c1d full as found, briefed 43511cb63f493157bea60e95539d6c957073e8ad token form as found 43511cb6 is parent). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (43511cb6 token form as found briefed, 49b2ba07 actual HEAD start/end, 43511cb6 actual HEAD parent, parent and ancestor chain + full forms).

PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.
PUSH242 may land note carried for continuity.
PUSH241 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets189.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7655202816`, gate 7441920000 + margin 213282816 + arithmetic 7655202816-7441920000=213282816 + PASS, end DF 7654846464 delta -356352 + arithmetic 7654846464-7655202816=-356352 + end margin 212926464, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 43511cb63f493157bea60e95539d6c957073e8ad full briefed token + 43511cb6 token + 43511cb token + 49b2ba07352a89f295970abaac9808fe93c69c1d actual HEAD token + 49b2ba07 token + 49b2ba0 token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH244 may land + PUSH243 may land + PUSH242 may land + PUSH241 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets189-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets189/seed-audit.md`, df token flipped DF_FREE 7655202816 to DF_FREE 7655202817, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets189-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets189-harness-postclean.log`), seed FAIL (`logs/phase-assets189-seed-postclean.log`), scratch absent verified (`logs/phase-assets189-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets189-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets189.py`, `logs/phase-assets189-*.log`.
