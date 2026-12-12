# ASSETS29 audit — disk + out/ assets snapshot #29 (report only)

Lane ASSETS29. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets29/` (removed at end, verified absent).
Logs: `logs/phase-assets29-*.log`. Harness: `scripts/test-assets29.py`.

Sources read: `ASSETS28-AUDIT.md` (DF 8757039104→8740265984 start→end,
HEAD 2bc972c PUSH112, margin +1298345984 end, 15 imgs, feeds 2+symlink,
reclaim trio present HOLD, mu du 356787644),
`TMPIMAGE16-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane —
landed since ASSETS28; HOLD crossings
2026-12-12T20:26:37+02:00 fd10 / 2026-12-12T21:56:52+02:00 drivers2 /
2026-12-12T20:26:51+02:00 pack10, conditional 1366644356 B,
`STALE_CANDIDATE_COUNT 0` stale-0, probe 2026-12-12T02:37:46+02:00
17.814/19.318/17.818h remaining),
`STATUS34-AUDIT.md` sibling snapshot-or-absent (ABSENT this lane at
start+end snapshots; STATUS33 disk 8796659712 carried below).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets29-snapshot.log`, rc0, scratch
`tmp/phase-assets29/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets29-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets29-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk, no >2MB depth1
sample files found this lane).

Snapshot time: 2026-12-12T02:38:58+02:00 start,
2026-12-12T02:39:05+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS28/STATUS33; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets29-snapshot.log`):
DF_FREE 8427274240

Arithmetic: 8427274240-8757039104=-329764864
Arithmetic: 8427274240-8740265984=-312991744
Arithmetic: 8427274240-8818053120=-390778880
Arithmetic: 8427274240-8817434624=-390160384
Arithmetic: 8427274240-8796659712=-369385472
Arithmetic: 8427274240-8818298880=-391024640
Arithmetic: 8427274240-7441920000=985354240
Arithmetic: 8406749184-8427274240=-20525056
Arithmetic: 8406749184-8757039104=-350289920
Arithmetic: 8406749184-8740265984=-333516800
Arithmetic: 8406749184-7441920000=964829184

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS29 now (start snapshot) | 8427274240 | — |
| ASSETS28 start baseline | 8757039104 | -329764864 |
| ASSETS28 end baseline | 8740265984 | -312991744 |
| ASSETS27 start baseline | 8818053120 | -390778880 |
| ASSETS27 end baseline | 8817434624 | -390160384 |
| STATUS33 baseline | 8796659712 | -369385472 |
| STATUS32 baseline | 8818298880 | -391024640 |
| Build gate | 7441920000 | +985354240 margin now |

Gate verdict: live free 8427274240 B ≥ 7441920000 B build gate — PASS,
margin +985354240 B. Vs ASSETS28 start 8757039104: -329764864 B;
vs ASSETS28 end 8740265984: -312991744 B; vs ASSETS27 start
8818053120: -390778880 B; vs ASSETS27 end 8817434624: -390160384 B;
vs STATUS33 8796659712: -369385472 B (margin +1354739712 at its
snapshot); vs STATUS32 8818298880: -391024640 B (margin +1376378880
at its snapshot).

Volatile note: start free is below ASSETS28 end 8740265984 by
312991744 B (>100000000 B flag threshold); end free is below
ASSETS28 end by 333516800 B (numbers only, volatile band,
concurrent lanes; no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets29-snapshot-end.log`): DF_FREE
8406749184 (start→end -20525056 B, still PASS margin +964829184 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets29-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS28 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS28 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS28 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE16/STATUS34 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS28).

Live names at start snapshot (exact, `logs/phase-assets29-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS28/STATUS33. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets29-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS28 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE16,
now (2026-12-12T02:38+02:00) still before every guard crossing, so
HOLD-not-stale timing unchanged. Depth1 sums below are immediate
regular files only — NOT the deep-tree du sizes (1366644356 B
conditional total carried from TMPIMAGE16, not re-measured this lane,
no walk >2MB sample: no depth1 file >2097152 B found).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE16 probe those were 17.814h / 19.318h / 17.818h future;
at ASSETS28 lane they were 17.824h / 19.328h / 17.828h future;
at this lane start 17.794h / 19.298h / 17.798h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE16 sibling (snapshot-or-absent, this lane — landed):
`TMPIMAGE16-AUDIT.md` PRESENT at start+end snapshots (15121 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours remaining at its probe
17.814/19.318/17.818, at this lane 17.794/19.298/17.798,
`STALE_CANDIDATE_COUNT 0` stale-0. No tmp re-census and no deletion
this lane (report only; TMPIMAGE16 lane owns that census).

TMPIMAGE15 sibling:
`TMPIMAGE15-AUDIT.md` PRESENT at start+end snapshots (15451 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above, hours 17.836/19.340/17.840 at its
probe, `STALE_CANDIDATE_COUNT 0` stale-0.

STATUS34 sibling (snapshot-or-absent, this lane — absent):
`STATUS34-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; may land during/after this lane — see §4).
STATUS33 sibling:
`STATUS33-AUDIT.md` PRESENT at start+end snapshots (35978 B,
snapshot log DOC token). Its disk token carried: 8796659712 (margin
+1354739712 vs gate at its snapshot, HEAD 2bc972ca at its freeze).
No STATUS33 re-census this lane beyond listing/stat/readlink tokens above.
STATUS32 sibling:
`STATUS32-AUDIT.md` PRESENT at start+end snapshots (34982 B).
Its disk token carried: 8818298880 (margin +1376378880 vs gate at
its snapshot, HEAD b6042383 at its freeze). No STATUS32 re-census
this lane beyond listing/stat/readlink tokens above.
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
`STATUS31-AUDIT.md` PRESENT at start+end snapshots (35427 B).
`STATUS30-AUDIT.md` PRESENT at start+end snapshots (31524 B).
`STATUS29-AUDIT.md` PRESENT at start+end snapshots (42577 B).
`STATUS28-AUDIT.md` PRESENT at start+end snapshots (35132 B).
`STATUS27-AUDIT.md` PRESENT at start+end snapshots (34483 B).
`STATUS26-AUDIT.md` PRESENT at start+end snapshots (32013 B).
`TMPIMAGE14-AUDIT.md` PRESENT at start+end snapshots (15282 B).
`TMPIMAGE13-AUDIT.md` PRESENT at start+end snapshots (15224 B).
`TMPIMAGE12-AUDIT.md` PRESENT at start+end snapshots (15546 B).
`TMPIMAGE11-AUDIT.md` PRESENT at start+end snapshots (15724 B).
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B).
`PUSH113-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; HEAD may advance — see §4).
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

- Lane-start briefed token: ASSETS28 recorded `2bc972c`
  (token 2bc972ca; `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` full).
- Recorded start snapshot (`logs/phase-assets29-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 379080f, HEAD_FULL
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`, parent
  `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (token 2bc972ca,
  token 2bc972c, token 2bc972ca1fc2d0df02424020ba29d56ebafee0e0),
  grandparent
  `b6042383062a6455b8b85cbc05b0f2b918824f1a` (token b6042383,
  token b604238), great-grandparent
  `d70cea05a5043b663fe39578218da6fc434b43ac` (token d70cea05),
  subject
  `work: push112 record, release24, status32, health47 clean, assets25, tmpimage13`.
  HEAD advanced one commit beyond ASSETS28 HEAD 2bc972ca since that
  snapshot (PUSH112 record in subject); ASSETS28 tokens carried above.
- Recorded end snapshot (`logs/phase-assets29-snapshot-end.log`):
  HEAD_SHORT 379080f, HEAD_FULL
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`, parent
  `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (token 2bc972ca),
  subject
  `work: push112 record, release24, status32, health47 clean, assets25, tmpimage13`.
- HEAD actual: 379080f at start and end snapshots —
  advanced vs ASSETS28 (parent 2bc972ca PUSH112-bundle);
  `PUSH112-AUDIT.md` itself PRESENT at snapshots, while
  `TMPIMAGE16-AUDIT.md` PRESENT this lane (landed, was absent in
  ASSETS28 scope as TMPIMAGE15 was then) and `STATUS34-AUDIT.md`
  ABSENT at snapshots (may land).
- PUSH113 may land note: PUSH113 may land during/after this lane
  and advance HEAD beyond 379080f. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens 2bc972ca + 2bc972c +
  2bc972ca1fc2d0df02424020ba29d56ebafee0e0 + 379080f +
  379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 +
  b6042383 + b604238 + b6042383062a6455b8b85cbc05b0f2b918824f1a +
  d70cea05 + d70cea05a5043b663fe39578218da6fc434b43ac carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  at first harness run HEAD_SHORT_LIVE may advance beyond 379080f
  if PUSH113 lands after the end snapshot; later live HEAD may
  advance further. Start-snapshot tokens above unchanged
  (TMPIMAGE16-AUDIT.md PRESENT, STATUS34-AUDIT.md ABSENT at
  snapshots); live HEAD printed, not hard-asserted.
  PUSH112 may land note + PUSH111 may land note + PUSH110 may land
  note + PUSH109 may land note + PUSH108 may land note carried for
  continuity.

## Harness / seed / cleanup

`scripts/test-assets29.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8427274240`, ASSETS28 start
8757039104 delta -329764864 + arithmetic 8427274240-8757039104=-329764864,
ASSETS28 end 8740265984 delta -312991744 + arithmetic
8427274240-8740265984=-312991744, ASSETS27 start 8818053120 delta
-390778880 + arithmetic 8427274240-8818053120=-390778880, ASSETS27 end
8817434624 delta -390160384 + arithmetic 8427274240-8817434624=-390160384,
STATUS33 8796659712 delta -369385472 + arithmetic
8427274240-8796659712=-369385472 + margin 1354739712, STATUS32
8818298880 delta -391024640 + arithmetic 8427274240-8818298880=-391024640
+ margin 1376378880, gate 7441920000 + margin 985354240 + gate arithmetic
8427274240-7441920000=985354240 + PASS, end DF 8406749184 delta
-20525056 + arithmetic 8406749184-8427274240=-20525056 + end margin
964829184 + arithmetic 8406749184-7441920000=964829184 + end vs ASSETS28
end -333516800 + arithmetic 8406749184-8740265984=-333516800 + volatile
flag 312991744, mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 2bc972ca HEAD-parent token +
2bc972ca1fc2d0df02424020ba29d56ebafee0e0 full token +
379080f token + 379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 full token +
b6042383 token + b604238 token + d70cea05 token +
PUSH108 may land note + PUSH109 may land note + PUSH110 may land note
+ PUSH111 may land note + PUSH112 may land note + PUSH113 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE16-AUDIT.md` PRESENT token, `STATUS34-AUDIT.md` ABSENT token,
`STATUS33-AUDIT.md` PRESENT token + `TMPIMAGE15-AUDIT.md` PRESENT token
+ `STATUS32-AUDIT.md` PRESENT token + `TMPIMAGE14-AUDIT.md` PRESENT token
+ `TMPIMAGE13-AUDIT.md` PRESENT token + 1366644356 HOLD reclaim token +
crossings + hours 17.836/19.340/17.840 + 17.824/19.328/17.828 +
17.814/19.318/17.818 + 17.794/19.298/17.798,
STALE_CANDIDATE_COUNT 0 stale-0 token,
`STATUS31-AUDIT.md` PRESENT token, `STATUS30-AUDIT.md` PRESENT token,
`STATUS29-AUDIT.md` PRESENT token, `STATUS28-AUDIT.md` PRESENT token,
`STATUS27-AUDIT.md` PRESENT token, `STATUS26-AUDIT.md` PRESENT token,
`ASSETS28-AUDIT.md` PRESENT token, `ASSETS27-AUDIT.md` PRESENT token,
`ASSETS26-AUDIT.md` PRESENT token, `ASSETS25-AUDIT.md` PRESENT token,
`ASSETS24-AUDIT.md` PRESENT token, `ASSETS23-AUDIT.md` PRESENT token,
`ASSETS22-AUDIT.md` PRESENT token, `ASSETS21-AUDIT.md` PRESENT token,
`ASSETS20-AUDIT.md` PRESENT token, `ASSETS19-AUDIT.md` PRESENT token,
`ASSETS18-AUDIT.md` PRESENT token, `TMPIMAGE12-AUDIT.md` PRESENT token,
`TMPIMAGE11-AUDIT.md` PRESENT token, `TMPIMAGE10-AUDIT.md` PRESENT token,
`PUSH113-AUDIT.md` ABSENT token, `PUSH112-AUDIT.md` PRESENT token,
`PUSH111-AUDIT.md` PRESENT token, `PUSH110-AUDIT.md` PRESENT token,
`PUSH109-AUDIT.md` PRESENT token, `PUSH108-AUDIT.md` PRESENT token,
`PUSH107-AUDIT.md` PRESENT token, `PUSH106-AUDIT.md` PRESENT token,
`PUSH105-AUDIT.md` PRESENT token, `PUSH104-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE16/STATUS34/
STATUS33/PUSH113/PUSH112 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets29-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets29/seed-audit.md`, df
  token flipped `DF_FREE 8427274240`->`DF_FREE 8427274241`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets29-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets29-harness-postclean.log`), seed FAIL
  (`logs/phase-assets29-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets29-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets29.py`,
`logs/phase-assets29-*.log`.
