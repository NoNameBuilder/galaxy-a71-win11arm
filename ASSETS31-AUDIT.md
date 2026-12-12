# ASSETS31 audit — disk + out/ assets snapshot #31 (report only)

Lane ASSETS31. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets31/` (removed at end, verified absent).
Logs: `logs/phase-assets31-*.log`. Harness: `scripts/test-assets31.py`.

Sources read: `ASSETS30-AUDIT.md` (DF 8794882048→8793686016 start→end,
rebound +388132864 vs ASSETS29 end 8406749184 dip, margin +1352962048
start / +1351766016 end, HEAD 8985352 PUSH113-bundle, 15 imgs, feeds
2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE19-AUDIT.md` sibling snapshot-or-absent (ABSENT this lane;
HOLD crossings 2026-12-12T20:26:37+02:00 fd10 /
2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00 pack10
carried below),
`STATUS35-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane,
36865 B, snapshot log DOC token; disk 8794652672 carried below).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets31-snapshot.log`, rc0, scratch
`tmp/phase-assets31/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets31-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets31-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:43:37+02:00 start,
2026-12-12T02:43:42+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS30; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets31-snapshot.log`):
DF_FREE 8794296320

Arithmetic: 8794296320-8794882048=-585728
Arithmetic: 8794296320-8793686016=610304
Arithmetic: 8794296320-7441920000=1352376320
Arithmetic: 8794296320-8488845312=305451008
Arithmetic: 8794296320-8794652672=-356352
Arithmetic: 8793870336-8794296320=-425984
Arithmetic: 8793870336-8794882048=-1011712
Arithmetic: 8793870336-8793686016=184320
Arithmetic: 8793870336-7441920000=1351950336
Arithmetic: 8793870336-8794652672=-782336

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS31 now (start snapshot) | 8794296320 | — |
| ASSETS30 start baseline | 8794882048 | -585728 |
| ASSETS30 end baseline | 8793686016 | +610304 |
| STATUS35 baseline | 8794652672 | -356352 |
| STATUS34 baseline | 8488845312 | +305451008 |
| Build gate | 7441920000 | +1352376320 margin now |

Gate verdict: live free 8794296320 B ≥ 7441920000 B build gate — PASS,
margin +1352376320 B. Vs ASSETS30 start 8794882048: -585728 B;
vs ASSETS30 end 8793686016: +610304 B (margin +1351766016 at its
end snapshot); vs STATUS35 8794652672: -356352 B (margin
+1352732672 at its snapshot); vs STATUS34 8488845312: +305451008 B
(margin +1046925312 at its snapshot).

Volatile note: start free is below ASSETS30 start 8794882048 by
585728 B and above ASSETS30 end 8793686016 by 610304 B; end free is
above ASSETS30 end by 184320 B (numbers only, volatile band,
concurrent lanes continuing volatile rebound/dip pattern noted in
ASSETS30: ASSETS30 start rebounded +388132864 vs ASSETS29 end
8406749184 dip; no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets31-snapshot-end.log`): DF_FREE
8793870336 (start→end -425984 B, still PASS margin +1351950336 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets31-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`,
`Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`,
`Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`,
`Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`,
`Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`,
`Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS30 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS30 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS30 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE19/STATUS35 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS30).

Live names at start snapshot (exact, `logs/phase-assets31-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS30/STATUS35. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets31-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS30 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE18,
now (2026-12-12T02:43+02:00) still before every guard crossing, so
HOLD-not-stale timing unchanged. Depth1 sums below are immediate
regular files only — NOT the deep-tree du sizes (1366644356 B
conditional total carried from TMPIMAGE18, not re-measured this lane,
no walk >2MB sample: no depth1 file >2097152 B found).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE17 probe those were 17.780h / 19.284h / 17.784h future;
at ASSETS29 lane they were 17.794h / 19.298h / 17.798h future;
at TMPIMAGE16 probe they were 17.814h / 19.318h / 17.818h future;
at ASSETS30 lane they were 17.746h / 19.250h / 17.750h future;
at this lane start 17.717h / 19.221h / 17.720h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE19 sibling (snapshot-or-absent, this lane — absent):
`TMPIMAGE19-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; may land during/after this lane — see §4).
Carried tokens: HOLD reclaim 1366644356 B conditional total from
TMPIMAGE18, crossings above.

TMPIMAGE18 sibling:
`TMPIMAGE18-AUDIT.md` PRESENT at start+end snapshots (16354 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours 17.780/19.284/17.784 at its
probe, `STALE_CANDIDATE_COUNT 0` stale-0.

TMPIMAGE17 sibling:
`TMPIMAGE17-AUDIT.md` PRESENT at start+end snapshots (16210 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours 17.780/19.284/17.784 at its
probe, `STALE_CANDIDATE_COUNT 0` stale-0.

TMPIMAGE16 sibling:
`TMPIMAGE16-AUDIT.md` PRESENT at start+end snapshots (15121 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours 17.814/19.318/17.818 at its
probe, `STALE_CANDIDATE_COUNT 0` stale-0.

STATUS35 sibling (snapshot-or-absent, this lane — present):
`STATUS35-AUDIT.md` PRESENT at start+end snapshots (36865 B,
snapshot log DOC token).
STATUS35 disk token carried: 8794652672 (margin +1352732672 vs gate at
its snapshot, HEAD 8985352 at its freeze). No STATUS35 re-census
this lane beyond listing/stat/readlink tokens above.
STATUS34 sibling:
`STATUS34-AUDIT.md` PRESENT at start+end snapshots (39606 B,
snapshot log DOC token). Its disk token carried: 8488845312 (margin
+1046925312 vs gate at its snapshot, HEAD 2bc972ca at its freeze).
No STATUS34 re-census this lane beyond listing/stat/readlink tokens above.
STATUS33 sibling:
`STATUS33-AUDIT.md` PRESENT at start+end snapshots (35978 B).
Its disk token carried: 8796659712 (margin +1354739712 vs gate at
its snapshot, HEAD 2bc972ca at its freeze). No STATUS33 re-census
this lane beyond listing/stat/readlink tokens above.
`ASSETS30-AUDIT.md` PRESENT at start+end snapshots (17885 B).
`ASSETS29-AUDIT.md` PRESENT at start+end snapshots (18089 B).
`ASSETS28-AUDIT.md` PRESENT at start+end snapshots (20371 B).
`ASSETS27-AUDIT.md` PRESENT at start+end snapshots (19116 B).
`ASSETS26-AUDIT.md` PRESENT at start+end snapshots (17804 B).
`ASSETS25-AUDIT.md` PRESENT at start+end snapshots (17176 B).
`ASSETS24-AUDIT.md` PRESENT at start+end snapshots (16044 B).
`ASSETS23-AUDIT.md` PRESENT at start+end snapshots (15010 B).
`ASSETS22-AUDIT.md` PRESENT at start+end snapshots (14428 B).
`ASSETS21-AUDIT.md` PRESENT at start+end snapshots (13766 B).
`ASSETS20-AUDIT.md` PRESENT at start+end snapshots (12600 B).
`ASSETS19-AUDIT.md` PRESENT at start+end snapshots (11731 B).
`ASSETS18-AUDIT.md` PRESENT at start+end snapshots (11869 B).
`STATUS32-AUDIT.md` PRESENT at start+end snapshots (34982 B).
`STATUS31-AUDIT.md` PRESENT at start+end snapshots (35427 B).
`STATUS30-AUDIT.md` PRESENT at start+end snapshots (31524 B).
`STATUS29-AUDIT.md` PRESENT at start+end snapshots (42577 B).
`STATUS28-AUDIT.md` PRESENT at start+end snapshots (35132 B).
`STATUS27-AUDIT.md` PRESENT at start+end snapshots (34483 B).
`STATUS26-AUDIT.md` PRESENT at start+end snapshots (32013 B).
`TMPIMAGE15-AUDIT.md` PRESENT at start+end snapshots (15451 B).
`TMPIMAGE14-AUDIT.md` PRESENT at start+end snapshots (15282 B).
`TMPIMAGE13-AUDIT.md` PRESENT at start+end snapshots (15224 B).
`TMPIMAGE12-AUDIT.md` PRESENT at start+end snapshots (15546 B).
`TMPIMAGE11-AUDIT.md` PRESENT at start+end snapshots (15724 B).
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B).
`PUSH115-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; HEAD may advance — see §4).
`PUSH114-AUDIT.md` PRESENT at start+end snapshots (6630 B).
`PUSH113-AUDIT.md` PRESENT at start+end snapshots (6639 B).
`PUSH112-AUDIT.md` PRESENT at start+end snapshots (6500 B).
`PUSH111-AUDIT.md` PRESENT at start+end snapshots (6275 B).
`PUSH110-AUDIT.md` PRESENT at start+end snapshots (5932 B).
`PUSH109-AUDIT.md` PRESENT at start+end snapshots (6038 B).
`PUSH108-AUDIT.md` PRESENT at start+end snapshots (6028 B).
`PUSH107-AUDIT.md` PRESENT at start+end snapshots (6085 B).
`PUSH106-AUDIT.md` PRESENT at start+end snapshots (6421 B).
`PUSH105-AUDIT.md` PRESENT at start+end snapshots (5906 B).
`PUSH104-AUDIT.md` PRESENT at start+end snapshots (6267 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS30 recorded `89853522`
  (token 89853522; `89853522153b77d73100e099cfa066f9b43da329` full,
  short 8985352).
- Recorded start snapshot (`logs/phase-assets31-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 8985352, HEAD_FULL
  `89853522153b77d73100e099cfa066f9b43da329`, parent
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (token 379080ff,
  token 379080f, token 379080ff2e25b7c17c1b809ffc3fecaefa3c7af5),
  grandparent
  `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (token 2bc972ca),
  great-grandparent
  `b6042383062a6455b8b85cbc05b0f2b918824f1a` (token b6042383),
  subject
  `work: push113 record, release25 shafix49 g5, health48/49 clean, devsess2 spec-current, assets26`.
  HEAD unchanged vs ASSETS30 (89853522 token as found).
- Recorded end snapshot (`logs/phase-assets31-snapshot-end.log`):
  HEAD_SHORT 8985352, HEAD_FULL
  `89853522153b77d73100e099cfa066f9b43da329`, parent
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (token 379080ff),
  subject
  `work: push113 record, release25 shafix49 g5, health48/49 clean, devsess2 spec-current, assets26`.
- HEAD actual: 8985352 at start and end snapshots —
  unchanged vs ASSETS30;
  `PUSH114-AUDIT.md` itself PRESENT at snapshots, while
  `TMPIMAGE19-AUDIT.md` ABSENT at snapshots and
  `STATUS35-AUDIT.md` PRESENT at snapshots.
- PUSH115 may land note: PUSH115 may land during/after this lane
  and advance HEAD beyond 8985352. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens 379080ff + 379080f +
  379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 +
  8985352 + 89853522 + 89853522153b77d73100e099cfa066f9b43da329 +
  2bc972ca + 2bc972ca1fc2d0df02424020ba29d56ebafee0e0 +
  b6042383 + b6042383062a6455b8b85cbc05b0f2b918824f1a carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  at first harness run HEAD_SHORT_LIVE may advance beyond 8985352
  if PUSH115 lands after the end snapshot; later live HEAD may
  advance further. Start-snapshot tokens above unchanged
  (TMPIMAGE19-AUDIT.md ABSENT, STATUS35-AUDIT.md PRESENT at
  snapshots); live HEAD printed, not hard-asserted.
  PUSH114 may land note + PUSH113 may land note + PUSH112 may land
  note + PUSH111 may land note + PUSH110 may land note +
  PUSH109 may land note + PUSH108 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets31.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8794296320`, ASSETS30 start
8794882048 delta -585728 + arithmetic 8794296320-8794882048=-585728,
ASSETS30 end 8793686016 delta +610304 + arithmetic
8794296320-8793686016=610304, STATUS35 8794652672 delta -356352 +
arithmetic 8794296320-8794652672=-356352 + margin 1352732672,
STATUS34 8488845312 delta +305451008 + arithmetic
8794296320-8488845312=305451008 + margin 1046925312,
gate 7441920000 + margin 1352376320 + gate arithmetic
8794296320-7441920000=1352376320 + PASS, end DF 8793870336 delta
-425984 + arithmetic 8793870336-8794296320=-425984 + end margin
1351950336 + arithmetic 8793870336-7441920000=1351950336 + end vs
ASSETS30 start -1011712 + arithmetic 8793870336-8794882048=-1011712 +
end vs ASSETS30 end +184320 + arithmetic 8793870336-8793686016=184320,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 379080ff HEAD-parent token +
379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 parent full token +
8985352 token + 89853522 token + 89853522153b77d73100e099cfa066f9b43da329 full token +
2bc972ca token + b6042383 token +
PUSH108 may land note + PUSH109 may land note + PUSH110 may land note
+ PUSH111 may land note + PUSH112 may land note + PUSH113 may land note
+ PUSH114 may land note + PUSH115 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE19-AUDIT.md` ABSENT token,
`STATUS35-AUDIT.md` PRESENT token,
`STATUS34-AUDIT.md` PRESENT token + `TMPIMAGE18-AUDIT.md` PRESENT token
+ `TMPIMAGE17-AUDIT.md` PRESENT token + `TMPIMAGE16-AUDIT.md` PRESENT token
+ `STATUS33-AUDIT.md` PRESENT token
+ `TMPIMAGE15-AUDIT.md` PRESENT token + `STATUS32-AUDIT.md` PRESENT token
+ `TMPIMAGE14-AUDIT.md` PRESENT token + `TMPIMAGE13-AUDIT.md` PRESENT token
+ 1366644356 HOLD reclaim token +
crossings + hours 17.780/19.284/17.784 + 17.794/19.298/17.798 +
17.814/19.318/17.818 + 17.746/19.250/17.750 + 17.717/19.221/17.720,
STALE_CANDIDATE_COUNT 0 stale-0 token,
`STATUS31-AUDIT.md` PRESENT token, `STATUS30-AUDIT.md` PRESENT token,
`STATUS29-AUDIT.md` PRESENT token, `STATUS28-AUDIT.md` PRESENT token,
`STATUS27-AUDIT.md` PRESENT token, `STATUS26-AUDIT.md` PRESENT token,
`ASSETS30-AUDIT.md` PRESENT token, `ASSETS29-AUDIT.md` PRESENT token, `ASSETS28-AUDIT.md` PRESENT token,
`ASSETS27-AUDIT.md` PRESENT token, `ASSETS26-AUDIT.md` PRESENT token,
`ASSETS25-AUDIT.md` PRESENT token, `ASSETS24-AUDIT.md` PRESENT token,
`ASSETS23-AUDIT.md` PRESENT token, `ASSETS22-AUDIT.md` PRESENT token,
`ASSETS21-AUDIT.md` PRESENT token, `ASSETS20-AUDIT.md` PRESENT token,
`ASSETS19-AUDIT.md` PRESENT token, `ASSETS18-AUDIT.md` PRESENT token,
`TMPIMAGE12-AUDIT.md` PRESENT token, `TMPIMAGE11-AUDIT.md` PRESENT token,
`TMPIMAGE10-AUDIT.md` PRESENT token,
`PUSH115-AUDIT.md` ABSENT token, `PUSH114-AUDIT.md` PRESENT token, `PUSH113-AUDIT.md` PRESENT token,
`PUSH112-AUDIT.md` PRESENT token,
`PUSH111-AUDIT.md` PRESENT token, `PUSH110-AUDIT.md` PRESENT token,
`PUSH109-AUDIT.md` PRESENT token, `PUSH108-AUDIT.md` PRESENT token,
`PUSH107-AUDIT.md` PRESENT token, `PUSH106-AUDIT.md` PRESENT token,
`PUSH105-AUDIT.md` PRESENT token, `PUSH104-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE19/STATUS35/
STATUS34/PUSH115/PUSH114 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets31-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets31/seed-audit.md`, df
  token flipped `DF_FREE 8794296320`->`DF_FREE 8794296321`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets31-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets31-harness-postclean.log`), seed FAIL
  (`logs/phase-assets31-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets31-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets31.py`,
`logs/phase-assets31-*.log`.
