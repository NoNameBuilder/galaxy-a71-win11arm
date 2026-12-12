# ASSETS66 audit — disk + out/ assets snapshot #66 (report only)

Lane ASSETS66. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets66/` (removed at end, verified absent).
Logs: `logs/phase-assets66-*.log`. Harness: `scripts/test-assets66.py`.

Sources read: `ASSETS65-AUDIT.md` (DF 8477016064 start ->
8476454912 end, margin +1035096064 start / +1034534912 end,
HEAD f729b9ca at its snapshots, parent 81c31db6,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
PUSH149 absent then, PUSH148 PRESENT then),
`TMPIMAGE58-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane — landed between pre-lane check (absent) and start
snapshot; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8473686016),
`STATUS60-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane — landed since ASSETS65 absent snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets66-snapshot.log`, rc0, scratch
`tmp/phase-assets66/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets66-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets66-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:08:09+02:00 start,
2026-12-12T04:08:55+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS65; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets66-snapshot.log`):
DF_FREE 8472178688

Arithmetic: 8472178688-8477016064=-4837376
Arithmetic: 8472178688-8476454912=-4276224
Arithmetic: 8472178688-8485138432=-12959744
Arithmetic: 8472178688-8452988928=19189760
Arithmetic: 8472178688-8473686016=-1507328
Arithmetic: 8472178688-7441920000=1030258688
Arithmetic: 8467398656-8472178688=-4780032
Arithmetic: 8467398656-7441920000=1025478656
Arithmetic: 8467398656-8477016064=-9617408
Arithmetic: 8467398656-8476454912=-9056256
Arithmetic: 8467398656-8473686016=-6287360
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS66 now (start snapshot) | 8472178688 | — |
| ASSETS65 start baseline | 8477016064 | -4837376 |
| ASSETS65 end baseline | 8476454912 | -4276224 |
| ASSETS64 start baseline | 8485138432 | -12959744 |
| ASSETS64 end baseline | 8452988928 | 19189760 |
| TMPIMAGE58 probe baseline | 8473686016 | -1507328 |
| Build gate | 7441920000 | +1030258688 margin now |

Gate verdict: live free 8472178688 B ≥ 7441920000 B build gate — PASS,
margin +1030258688 B. Vs ASSETS65 start 8477016064: -4837376 B
(margin +1035096064 at its start); vs ASSETS65 end 8476454912:
-4276224 B (margin +1034534912 at its end); vs ASSETS64 start
8485138432: -12959744 B (margin +1043218432 at its start); vs
ASSETS64 end 8452988928: 19189760 B (margin +1011068928 at its end);
vs TMPIMAGE58 probe 8473686016: -1507328 B (margin +1031766016 at its probe).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8472178688 -> 8467398656 -4780032 B, still PASS
margin +1025478656 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS65-66 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets66-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS65 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS65 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS65 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE58/STATUS60 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS65).

Live names at start snapshot (exact, `logs/phase-assets66-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS65/TMPIMAGE58. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets66-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS65 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE58,
now (2026-12-12T04:08+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE58/ASSETS65, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE58 probe 16.321/17.825h remaining (fd10/drivers2 carried);
at ASSETS65 start 16.339/17.843/16.343h remaining;
at this lane start 16.308/17.812/16.312h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE58 sibling (this lane — present at start+end):
`TMPIMAGE58-AUDIT.md` PRESENT at start+end snapshots (18601 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8473686016 margin +1031766016.

STATUS60 sibling (this lane — present at start+end):
`STATUS60-AUDIT.md` PRESENT at start+end snapshots (41550 B stat).
Tokens carried: sibling landed since ASSETS65 snapshots (present this
lane); no DF/HEAD tokens carried from STATUS60 beyond presence.

`ASSETS65-AUDIT.md` PRESENT at start+end snapshots (16397 B).
`PUSH150-AUDIT.md` ABSENT at start snapshot /
`PUSH150-AUDIT.md` PRESENT at end snapshot (4005 B).
`PUSH149-AUDIT.md` PRESENT at start+end snapshots (4012 B).
`PUSH148-AUDIT.md` PRESENT at start+end snapshots (4046 B).
`PUSH147-AUDIT.md` PRESENT at start+end snapshots (3831 B).
`PUSH146-AUDIT.md` PRESENT at start+end snapshots (3718 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS65 HEAD f729b9ca PUSH148; verified
  PUSH149 landed before lane start — expected HEAD 5697ab05 token
  5697ab05 (PUSH149 commit `5697ab052c771dddb8291590d781476292344283`,
  parent `f729b9ca40d202533dd0dbd9f7f6de445833b8fd`).
- Recorded start snapshot (`logs/phase-assets66-snapshot.log`):
  HEAD_SHORT 5697ab0, token 5697ab0, HEAD_FULL
  `5697ab052c771dddb8291590d781476292344283` (token 5697ab05),
  parent
  `f729b9ca40d202533dd0dbd9f7f6de445833b8fd` (token f729b9ca),
  grandparent
  `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (token 81c31db6),
  subject
  `work: push148 record, status59, release50, health77, assets62, tmpimage50`.
- Recorded end snapshot (`logs/phase-assets66-snapshot-end.log`):
  HEAD_SHORT 3188f0d, token 3188f0d, HEAD_FULL
  `3188f0d043262e27b0ffe9d49d43cc076e34fbf2` (token 3188f0d0),
  parent
  `5697ab052c771dddb8291590d781476292344283` (token 5697ab05),
  grandparent
  `f729b9ca40d202533dd0dbd9f7f6de445833b8fd` (token f729b9ca),
  subject
  `work: push149 record, status60, release51, health78, assets63, tmpimage51`.
  HEAD advanced between start and end snapshots (5697ab0 -> 3188f0d):
  PUSH150 landed during this lane (volatile, concurrent push lane).
- HEAD actual: 5697ab0 at start snapshot and 3188f0d at end snapshot —
  start full 5697ab052c771dddb8291590d781476292344283 verified above;
  end full 3188f0d043262e27b0ffe9d49d43cc076e34fbf2 verified above;
  briefed token 5697ab05 verified as HEAD at start snapshot
  (token 5697ab05, HEADshort-as-found token 5697ab0);
  tokens 5697ab052c771dddb8291590d781476292344283, 5697ab0, 5697ab05,
  3188f0d043262e27b0ffe9d49d43cc076e34fbf2, 3188f0d, 3188f0d0,
  f729b9ca40d202533dd0dbd9f7f6de445833b8fd, f729b9ca,
  81c31db69e1547977e41dd4fb9ef935fbd3b32f3, 81c31db6 carried;
  `PUSH150-AUDIT.md` ABSENT at start snapshot /
  `PUSH150-AUDIT.md` PRESENT at end snapshot (uncommitted at end HEAD 3188f0d);
  `PUSH149-AUDIT.md` PRESENT at start+end snapshots (committed at end HEAD 3188f0d);
  `PUSH148-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE58-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS60-AUDIT.md` PRESENT at start+end snapshots.
- PUSH150 may land note: HEAD advanced during snapshots (5697ab0 ->
  3188f0d); PUSH150 may land note — a PUSH149 audit (4012 B PRESENT,
  uncommitted at start HEAD 5697ab0, committed at end HEAD 3188f0d)
  landed as a PUSH150 bundle during this lane and advanced HEAD beyond
  5697ab0; a PUSH151 bundle may land thereafter.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (5697ab0, 3188f0d, f729b9ca, 81c31db6 + full forms).
  PUSH149 may land note carried for continuity (PUSH149 audit PRESENT,
  uncommitted at start HEAD 5697ab0).
  PUSH148 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets66.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8472178688`, ASSETS65 start
8477016064 delta -4837376 + arithmetic 8472178688-8477016064=-4837376,
ASSETS65 end 8476454912 delta -4276224 + arithmetic
8472178688-8476454912=-4276224,
gate 7441920000 + margin 1030258688 + arithmetic
8472178688-7441920000=1030258688 + PASS, end DF 8467398656 delta
-4780032 + arithmetic 8467398656-8472178688=-4780032 + end margin
1025478656 + arithmetic 8467398656-7441920000=1025478656,
TMPIMAGE58 probe 8473686016 delta -1507328 + margin 1031766016 + arithmetic 8472178688-8473686016=-1507328,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 5697ab052c771dddb8291590d781476292344283 full
HEAD token + 5697ab0 token + 5697ab05 token +
3188f0d043262e27b0ffe9d49d43cc076e34fbf2 full end HEAD token + 3188f0d token +
f729b9ca40d202533dd0dbd9f7f6de445833b8fd full parent token + f729b9ca token +
81c31db6 token +
PUSH150 may land note + PUSH149 may land note + PUSH148 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE58-AUDIT.md` PRESENT token,
`STATUS60-AUDIT.md` PRESENT token,
`ASSETS65-AUDIT.md` PRESENT token,
`PUSH150-AUDIT.md` PRESENT token,
`PUSH149-AUDIT.md` PRESENT token,
`PUSH148-AUDIT.md` PRESENT token,
`PUSH147-AUDIT.md` PRESENT token,
`PUSH146-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.339/17.843/16.343 +
16.308/17.812/16.312,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE58/STATUS60/
PUSH150/PUSH149 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets66-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets66/seed-audit.md`, df
  token flipped `DF_FREE 8472178688`->`DF_FREE 8472178689`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets66-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets66-harness-postclean.log`), seed FAIL
  (`logs/phase-assets66-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets66-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets66.py`,
`logs/phase-assets66-*.log`.
