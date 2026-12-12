# ASSETS190 audit — disk + out/ assets snapshot #190 (report only)

Lane ASSETS190. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets190/` (removed at end, verified absent).
Logs: `logs/phase-assets190-*.log`. Harness: `scripts/test-assets190.py`.

Sources read: `ASSETS189-AUDIT.md` (DF 7655202816->7654846464, HEAD 49b2ba07352a89f295970abaac9808fe93c69c1d token 49b2ba07 PUSH244),
`TMPIMAGE196-AUDIT.md` sibling snapshot-or-absent (`TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00),
`STATUS152-AUDIT.md` sibling snapshot-or-absent (`STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B)).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at lane start (`logs/phase-assets190-snapshot.log`, rc0, scratch `tmp/phase-assets190/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE `nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb` (`logs/phase-assets190-du.log`, rc0, timeout not hit; timeout=partial rule applied, completed), (3) end listdir re-check (`logs/phase-assets190-snapshot-end.log`, rc0). No hashing, no other du this lane; `out/` via listdir+stat only. Reclaim dirs via listdir+stat depth1 only.

Snapshot time: 2026-12-12T08:13:44.568474+02:00 start, 2026-12-12T08:13:49.700955+02:00 end (snapshot logs).

Sibling churn note: vs ASSETS189: TMPIMAGE196-AUDIT.md PRESENT at start+end snapshots (22150 B) (was ABSENT at ASSETS189 snapshots, now landed); STATUS152-AUDIT.md PRESENT at start+end snapshots (55664 B) (new sibling, landed); PUSH244-AUDIT.md PRESENT at start+end snapshots (4336 B) (was ABSENT at ASSETS189 snapshots, now present); PUSH245-AUDIT.md ABSENT at start+end snapshots; HEAD brief-expected token 49b2ba07 (token form as found 49b2ba07, full 49b2ba07352a89f295970abaac9808fe93c69c1d) -> start snapshot actual full 49b2ba07352a89f295970abaac9808fe93c69c1d (token 49b2ba07, same; HEAD now push243 record, PUSH245 may land note); end snapshot actual same 49b2ba07 unchanged. End-vs-start diff this lane: SNAPSHOT_TIME; DF_FREE; DF_STATVFS; RECLAIM remaining_s/h rounding only; all other sibling presence/sizes identical start vs end. HEAD unchanged start vs end.

## 1. Disk free — now vs ASSETS189/TMPIMAGE196; build gate

Recorded primary token (start snapshot `statvfs` on project root, `logs/phase-assets190-snapshot.log`):
DF_FREE 7644524544

Arithmetic: 7644524544-7441920000=202604544
Arithmetic: 7644131328-7644524544=-393216
Arithmetic: 7644131328-7441920000=202211328
Arithmetic: 7644524544-7655202816=-10678272
Arithmetic: 7644524544-7654846464=-10321920
Arithmetic: 7644524544-7663484928=-18960384
Arithmetic: 7644524544-7662034944=-17510400
Arithmetic: 7644524544-7667908608=-23384064
Arithmetic: 7644524544-7671705600=-27181056
Arithmetic: 7644524544-7659597824=-15073280
Arithmetic: 7644524544-7655653376=-11128832
Arithmetic: 7644524544-7655522304=-10997760
Arithmetic: 7644524544-7655530496=-11005952
Arithmetic: 356787644-356787644=0

| ASSETS190 now (start snapshot) | 7644524544 | — |
| ASSETS190 end snapshot | 7644131328 | -393216 |
| ASSETS190 vs ASSETS189 start baseline | 7655202816 | -10678272 |
| ASSETS190 vs ASSETS189 end baseline | 7654846464 | -10321920 |
| ASSETS190 vs ASSETS188 start baseline | 7663484928 | -18960384 |
| ASSETS190 vs ASSETS188 end baseline | 7662034944 | -17510400 |
| ASSETS190 vs ASSETS187 start baseline | 7667908608 | -23384064 |
| ASSETS190 vs ASSETS187 end baseline | 7671705600 | -27181056 |
| ASSETS190 vs TMPIMAGE195 probe baseline | 7659597824 | -15073280 |
| ASSETS190 vs TMPIMAGE196 probe baseline | 7655653376 | -11128832 |
| ASSETS190 vs STATUS152 start baseline | 7655522304 | -10997760 |
| ASSETS190 vs STATUS152 end baseline | 7655530496 | -11005952 |
| Build gate | 7441920000 | 202604544 margin now |

Gate verdict: live free 7644524544 B ≥ 7441920000 B build gate — PASS, margin +202604544 B. Vs ASSETS189 start 7655202816: -10678272 B (margin +213282816); vs ASSETS189 end 7654846464: -10321920 B (margin +212926464); vs ASSETS188 start 7663484928: -18960384 B (margin +221564928); vs ASSETS188 end 7662034944: -17510400 B (margin +220114944); vs ASSETS187 start 7667908608: -23384064 B (margin +225988608); vs ASSETS187 end 7671705600: -27181056 B (margin +229785600); vs TMPIMAGE195 probe 7659597824: -15073280 B (margin +217677824); vs TMPIMAGE196 probe 7655653376: -11128832 B (margin +213733376); vs STATUS152 start 7655522304: -10997760 B (margin +213602304); vs STATUS152 end 7655530496: -11005952 B (margin +213610496). STATUS152 `STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B); TMPIMAGE196 `TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B); ASSETS189 `ASSETS189-AUDIT.md` PRESENT at start+end snapshots (19433 B).

All baselines margins: ASSETS189 start baseline +213282816, ASSETS189 end baseline +212926464, ASSETS188 start baseline +221564928, ASSETS188 end baseline +220114944, ASSETS187 start baseline +225988608, ASSETS187 end baseline +229785600, TMPIMAGE195 probe baseline +217677824, TMPIMAGE196 probe baseline +213733376, STATUS152 start baseline +213602304, STATUS152 end baseline +213610496; this lane start +202604544; this lane end +202211328 B.

Volatile note: DF volatile, single snapshots not growth evidence, concurrent lanes; no per-lane attribution beyond recorded snapshots. single snapshots not growth evidence

Start→end within lane: 7644524544 -> 7644131328 -393216 B, still PASS margin +202211328 B end. DF volatile, re-measure live before any build.

Margin watch: margin ~213MB declining series — watch gate; margin ~203MB declining series — watch gate; ASSETS189 start +213282816 (margin ~213MB declining series — watch gate) / end +212926464 (~213MB); this lane 7644524544 B start / 7644131328 B end, watch gate. Note start point 7644524544 comparisons: vs 189 start -10678272 B, vs 189 end -10321920 B, vs 188 start -18960384 B, vs TMPIMAGE195 probe -15073280 B, vs TMPIMAGE196 probe -11128832 B; within-lane delta -393216 B, volatility dominates single points — watch gate. Margin fell ~10.7 MB vs ASSETS189 start in one cycle but end margin 202211328 B; gate still PASS but declining series continues — watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15 (`logs/phase-assets190-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev + boot12-fd12): `Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`, `Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`, `Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`, `Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog, boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` carried from R09FD4/ASSETS152 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane.
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20, full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` carried from FD12BUILD/ASSETS152 (no hash this lane).

- Full start sizes: Mu-a71-boot-bisect.img 1517568, Mu-a71-boot-memmaprev.img 1564672, Mu-a71-boot-pristine.img 1488896, Mu-a71-boot-r08rev.img 1564672, Mu-a71-boot-r09rev.img 1564672, Mu-a71-boot-r11rev.img 1564672, Mu-a71-boot-seclog.img 1542144, Mu-a71-boot.img 1519616, Mu-a71-boot10.img 1533952, Mu-a71-boot11.img 1564672, Mu-a71-boot12-fd12.img 1564672, Mu-a71-boot12.img 1564672, Mu-a71-boot9.img 1533952, SILICIUM_UEFI-windows.fd 3145728, SILICIUM_UEFI-windows10.fd 3145728, SILICIUM_UEFI-windows11.fd 3145728, SILICIUM_UEFI-windows2.fd 3145728, SILICIUM_UEFI-windows3.fd 3145728, SILICIUM_UEFI-windows4.fd 3145728, SILICIUM_UEFI-windows5.fd 3145728, SILICIUM_UEFI-windows6.fd 3145728, SILICIUM_UEFI-windows7.fd 3145728, SILICIUM_UEFI-windows8.fd 3145728, SILICIUM_UEFI-windows9.fd 3145728, a71-esp-rehearsal.img 805340672, a71-winpe.img 1677721600, driver-manifest.json 122097.

- End snapshot: still IMG_COUNT 15, same names, same sizes, r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS189 15, as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE196/STATUS152/ASSETS189 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS126).

Live names at start snapshot: `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` , FEEDS_COUNT 2.

- FEED mu_basecore-89034cbb lexists=True islink=False isdir=True readlink=None
- FEED mu_basecore-8f10084c lexists=True islink=True isdir=True readlink=mu_basecore-89034cbb
- Same 2 names/symlink as ASSETS126/TMPIMAGE196. End snapshot feeds identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets190-du.log`): `356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`, rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0 vs ASSETS189 du 356787644 B: 0 B unchanged (mu du token 356787644). No du on symlink.

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical except seconds rounding): all three PRESENT this lane, dir mtimes unchanged, now still before every guard crossing TODAY 2026-12-12 20:26/21:56 +02:00, HOLD-not-stale timing unchanged. Depth1 sums immediate regular files only — NOT deep-tree du (1366644356 B conditional total carried, not re-measured).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | entries=['DSDT.aml', 'uefi', 'work'] | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | entries=['moorea-pristine'] | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | entries=['work'] | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00, drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.

Carried hours tokens (continuity): ASSETS189 start 12.243/13.748/12.247 (44077/49492/44091s); ASSETS189 end 12.242/13.746/12.246 (44072/49487/44086s); TMPIMAGE196 probe 12.245/13.749/12.249;
at this lane start 12.215/13.719/12.218h remaining (43972/49387/43986s);
at this lane end 12.213/13.717/12.217h remaining (43967/49382/43981s);
STALE_CANDIDATE_COUNT 0
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE196 sibling (this lane — `TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B), HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00):
`TMPIMAGE196-AUDIT.md` sibling lines follow in section 3 lists below.
`STATUS152-AUDIT.md` sibling `STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B).
`ASSETS189-AUDIT.md` sibling `ASSETS189-AUDIT.md` PRESENT at start+end snapshots (19433 B).

`TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B)
`TMPIMAGE195-AUDIT.md` PRESENT at start+end snapshots (21608 B)
`TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)
`TMPIMAGE193-AUDIT.md` PRESENT at start+end snapshots (21579 B)
`STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B)
`STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)
`STATUS150-AUDIT.md` PRESENT at start+end snapshots (53495 B)
`ASSETS189-AUDIT.md` PRESENT at start+end snapshots (19433 B)
`ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B)
`PUSH245-AUDIT.md` ABSENT at start+end snapshots
`PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)
`PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)
`PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B)
`ASSETS190-AUDIT.md` ABSENT at start+end snapshots

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 49b2ba07352a89f295970abaac9808fe93c69c1d per brief/ASSETS189 (token form as found `49b2ba07`) (PUSH245 may land) — live HEAD at start snapshot 49b2ba07352a89f295970abaac9808fe93c69c1d (token 49b2ba07, short 49b2ba0, parent 43511cb6; HEAD now push243 record), unchanged at end snapshot 49b2ba07:
  briefed token 49b2ba07 confirmed as HEAD; actual HEAD 49b2ba07352a89f295970abaac9808fe93c69c1d token 49b2ba07, parent 43511cb63f493157bea60e95539d6c957073e8ad token 43511cb6, grandparent d7cae828732e1e0595b637fa171eeadd80a7375a token d7cae828.
  PUSH245 audit ABSENT at start+end snapshots and HEAD is push243 record; PUSH244 audit PRESENT at start+end snapshots (4336 B); PUSH243 audit PRESENT at start+end snapshots; PUSH242 audit PRESENT at start+end snapshots; PUSH245 may land (record commit may land after push245 record audit).
  `PUSH245-AUDIT.md` `PUSH245-AUDIT.md` ABSENT at start+end snapshots.
  `PUSH244-AUDIT.md` `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B).
  `PUSH243-AUDIT.md` `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B).
  `PUSH242-AUDIT.md` `PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B).
  Actual HEAD full stated (start and end, same — see below).

- Recorded start snapshot (`logs/phase-assets190-snapshot.log`): HEAD_SHORT 49b2ba0, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, HEAD_FULL `49b2ba07352a89f295970abaac9808fe93c69c1d`, parent `43511cb63f493157bea60e95539d6c957073e8ad` (token 43511cb6, short 43511cb), grandparent `d7cae828732e1e0595b637fa171eeadd80a7375a` (token d7cae828, short d7cae82), subject `work: push243 record, status150, release144, health170, assets157, tmpimage145`.

- Recorded end snapshot (`logs/phase-assets190-snapshot-end.log`): HEAD_SHORT 49b2ba0, token 49b2ba07, token 49b2ba0, token 43511cb6, token 43511cb, token d7cae828, token d7cae82, token 1697f04e, token 1697f04, token d9d4d043, token d9d4d04, token 922e45fc, token 922e45f, HEAD_FULL `49b2ba07352a89f295970abaac9808fe93c69c1d`, parent `43511cb63f493157bea60e95539d6c957073e8ad` (token 43511cb6), grandparent `d7cae828732e1e0595b637fa171eeadd80a7375a` (token d7cae828), subject `work: push243 record, status150, release144, health170, assets157, tmpimage145`. HEAD UNCHANGED between formal start and end snapshots (49b2ba07 at start and end; PUSH245 may land):

ANC0 49b2ba07352a89f295970abaac9808fe93c69c1d 43511cb63f493157bea60e95539d6c957073e8ad work: push243 record, status150, release144, health170, assets157, tmpimage145
ANC1 43511cb63f493157bea60e95539d6c957073e8ad d7cae828732e1e0595b637fa171eeadd80a7375a work: push242 record, status149, release143, health169, assets156, tmpimage144
ANC2 d7cae828732e1e0595b637fa171eeadd80a7375a 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 work: push241 record, status148, release142, health168, assets155, tmpimage143
ANC3 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca work: push240 record, status147, release141, health167, assets154, tmpimage142
ANC4 d9d4d043dd335c2238209c6cd0811a5a7e02c3ca 922e45fc4ac9995de5bff6fe60388457b6404590 work: push239 record, status146, release140, health166, assets153, tmpimage141

- HEAD actual: 49b2ba07 at start snapshot and 49b2ba07 at end snapshot — start full 49b2ba07352a89f295970abaac9808fe93c69c1d verified above; end full 49b2ba07352a89f295970abaac9808fe93c69c1d verified above; tokens 49b2ba07352a89f295970abaac9808fe93c69c1d, 49b2ba07, 49b2ba0, 43511cb63f493157bea60e95539d6c957073e8ad, 43511cb6, 43511cb, d7cae828732e1e0595b637fa171eeadd80a7375a, d7cae828, d7cae82, 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1, 1697f04e, 1697f04, d9d4d043dd335c2238209c6cd0811a5a7e02c3ca, d9d4d043, d9d4d04, 922e45fc4ac9995de5bff6fe60388457b6404590, 922e45fc, 922e45f carried; briefed token 49b2ba07352a89f295970abaac9808fe93c69c1d found as HEAD.

- Post-end-snapshot live HEAD (harness run): printed snapshot-only by harness (`HEAD_SHORT_LIVE`), not hard-asserted (volatile under concurrent push lanes); if PUSH245 record bundle lands after end snapshot it will show there.

PUSH245 may land note: `PUSH245-AUDIT.md` ABSENT at start+end snapshots and HEAD is push243 record; `PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B); `PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B); `PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B); PUSH245 record commit not yet HEAD at end snapshot (HEAD now 49b2ba07352a89f295970abaac9808fe93c69c1d full as found, briefed 49b2ba07352a89f295970abaac9808fe93c69c1d token form as found 49b2ba07 is HEAD). Live HEAD printed snapshot-only by harness, not hard-asserted. Tokens carried above (49b2ba07 token form as found briefed, 49b2ba07 actual HEAD start/end, 43511cb6 actual HEAD parent, parent and ancestor chain + full forms).

PUSH245 may land note carried for continuity.
PUSH244 may land note carried for continuity.
PUSH243 may land note carried for continuity.
PUSH242 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets190.py` (stdlib, `nice -n 10`, ≤60s): audit tokens (DF_FREE recorded token as found `DF_FREE 7644524544`, gate 7441920000 + margin 202604544 + arithmetic 7644524544-7441920000=202604544 + PASS, end DF 7644131328 delta -393216 + arithmetic 7644131328-7644524544=-393216 + end margin 202211328, baselines arithmetics as in section 1, mu du 356787644 delta 0 arithmetic 356787644-356787644=0, 1564672 size token, 49b2ba07352a89f295970abaac9808fe93c69c1d briefed/actual HEAD token + 49b2ba07 token + 49b2ba0 token + 43511cb63f493157bea60e95539d6c957073e8ad token + 43511cb6 token + 43511cb token + d7cae828732e1e0595b637fa171eeadd80a7375a token + d7cae828 token + d7cae82 token + 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1 token + 1697f04e token + d9d4d043dd335c2238209c6cd0811a5a7e02c3ca token + 922e45fc token, PUSH245 may land + PUSH244 may land + PUSH243 may land + PUSH242 may land note, 5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens, sibling PRESENT/ABSENT tokens as listed in section 3, 1366644356 HOLD reclaim token + crossings + hours as listed in section 3, STALE_CANDIDATE_COUNT 0 stale-0 token, reclaim dirs PRESENT tokens + depth1_file_sum tokens, single snapshots not growth evidence token), live checks (live img set == snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only, mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb, feeds count 2, reclaim dirs present isdir; siblings live presence printed snapshot-only, not hard-asserted). Live DF and live HEAD printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets190-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets190/seed-audit.md`, df token flipped DF_FREE 7644524544 to DF_FREE 7644524545, all occurrences in copy): FAIL rc1 expected (`logs/phase-assets190-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets190-harness-postclean.log`), seed FAIL (`logs/phase-assets190-seed-postclean.log`), scratch absent verified (`logs/phase-assets190-cleanup.log`, `SCRATCH_ABSENT_OK`) and final cleanup after postclean seed (`logs/phase-assets190-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets190.py`, `logs/phase-assets190-*.log`.
