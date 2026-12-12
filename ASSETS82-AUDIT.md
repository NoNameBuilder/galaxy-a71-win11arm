# ASSETS82 audit — disk + out/ assets snapshot #82 (report only)

Lane ASSETS82. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets82/` (removed at end, verified absent).
Logs: `logs/phase-assets82-*.log`. Harness: `scripts/test-assets82.py`.

Sources read: `ASSETS81-AUDIT.md` (DF 8364392448 start ->
8364212224 end, margin +922472448 start / +922292224 end,
HEAD e2f0f378 PUSH166, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD, TMPIMAGE76 PRESENT-at-ASSETS81,
STATUS73 PRESENT-at-ASSETS81),
`TMPIMAGE78-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS74-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 51181 B; live DF 8364343296 margin
+922423296 at its snapshot 2026-12-12T04:44:08+02:00, HEAD
e2f0f378 there).
`TMPIMAGE77-AUDIT.md` sibling present 20112 B at start+end
snapshots (probe DF 8362643456 at 2026-12-12T04:43:58+02:00,
hours 15.711/17.215/15.715 at its probe, stale-0).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets82-snapshot.log`, rc0, scratch
`tmp/phase-assets82/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets82-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets82-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:45:44+02:00 start,
2026-12-12T04:45:53+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS81; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets82-snapshot.log`):
DF_FREE 8361074688

Arithmetic: 8361074688-8364392448=-3317760
Arithmetic: 8361074688-8364212224=-3137536
Arithmetic: 8361074688-8369537024=-8462336
Arithmetic: 8361074688-8369258496=-8183808
Arithmetic: 8361074688-8362643456=-1568768
Arithmetic: 8361074688-8373923840=-12849152
Arithmetic: 8361074688-8364343296=-3268608
Arithmetic: 8361074688-8369938432=-8863744
Arithmetic: 8361074688-7441920000=919154688
Arithmetic: 8359256064-8361074688=-1818624
Arithmetic: 8359256064-7441920000=917336064
Arithmetic: 8359256064-8364392448=-5136384
Arithmetic: 8359256064-8364212224=-4956160
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS82 now (start snapshot) | 8361074688 | — |
| ASSETS81 start baseline | 8364392448 | -3317760 |
| ASSETS81 end baseline | 8364212224 | -3137536 |
| ASSETS80 start baseline | 8369537024 | -8462336 |
| ASSETS80 end baseline | 8369258496 | -8183808 |
| TMPIMAGE77 probe baseline | 8362643456 | -1568768 |
| TMPIMAGE76 probe baseline | 8373923840 | -12849152 |
| STATUS74 live baseline | 8364343296 | -3268608 |
| STATUS73 live baseline | 8369938432 | -8863744 |
| Build gate | 7441920000 | +919154688 margin now |

Gate verdict: live free 8361074688 B ≥ 7441920000 B build gate — PASS,
margin +919154688 B. Vs ASSETS81 start 8364392448: -3317760 B
(margin +922472448 at its start); vs ASSETS81 end 8364212224:
-3137536 B (margin +922292224 at its end); vs ASSETS80 start
8369537024: -8462336 B (margin +927617024 at its start); vs
TMPIMAGE77 probe 8362643456: -1568768 B (margin +920723456 at its
probe); vs TMPIMAGE76 probe 8373923840: -12849152 B
(margin +932003840 at its probe); vs STATUS74 live 8364343296:
-3268608 B (margin +922423296 at its snapshot); vs STATUS73 live
8369938432: -8863744 B (margin +928018432 at its snapshot);
older margins: ASSETS80 end +927338496.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8361074688 -> 8359256064 -1818624 B, still PASS
margin +917336064 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-81 margin series declining down to ~922MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~922MB at ASSETS81 start/end,
now ~919MB at start, ~917MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets82-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS81 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS81 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS81 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE78/STATUS74 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS81).

Live names at start snapshot (exact, `logs/phase-assets82-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS81/TMPIMAGE77. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets82-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS81 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE77,
now (2026-12-12T04:45+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE77/ASSETS81, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE77 probe 15.711/17.215/15.715h remaining;
at TMPIMAGE76 probe 15.740/17.244/15.744h remaining;
at ASSETS81 start 15.714/17.218/15.718h remaining;
at this lane start 15.681/17.185/15.685h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE78 sibling (this lane — absent at start+end):
`TMPIMAGE78-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE77.
`TMPIMAGE77-AUDIT.md` PRESENT at start+end snapshots (20112 B).
`TMPIMAGE76-AUDIT.md` PRESENT at start+end snapshots (19839 B).
`TMPIMAGE75-AUDIT.md` PRESENT at start+end snapshots (19291 B).

STATUS74 sibling (this lane — present at start+end):
`STATUS74-AUDIT.md` PRESENT at start+end snapshots this lane
(51181 B at both snapshots).
`STATUS73-AUDIT.md` PRESENT at start+end snapshots (49606 B).
`STATUS72-AUDIT.md` PRESENT at start+end snapshots (44959 B).
`STATUS71-AUDIT.md` PRESENT at start+end snapshots (44685 B).
Tokens carried: DF live 8364343296 margin +922423296 at STATUS74 snapshot,
HEAD e2f0f378 there (full e2f0f378e48cb02227fdeff5a667e41b9a825358 there);
DF live 8369938432 margin +928018432 at STATUS73 snapshot,
HEAD 091054c9 there (full 091054c9523f6d7ae5a0162f50cc8c838f351d98 there).

`ASSETS81-AUDIT.md` PRESENT at start+end snapshots (18089 B).
`ASSETS80-AUDIT.md` PRESENT at start+end snapshots (18169 B).
`PUSH167-AUDIT.md` PRESENT at start+end snapshots (3877 B).
`PUSH166-AUDIT.md` PRESENT at start+end snapshots (4494 B).
`PUSH165-AUDIT.md` PRESENT at start+end snapshots (3886 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD e2f0f378 PUSH166 — superseded live:
  HEAD advanced to push166-record commit 833de04f at start snapshot
  verified live (parent e2f0f378 token e2f0f378, grandparent 091054c9).
- Recorded start snapshot (`logs/phase-assets82-snapshot.log`):
  HEAD_SHORT 833de04, token 833de04f, token 833de04, HEAD_FULL
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`,
  parent
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token e2f0f378, short e2f0f37),
  grandparent
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token 091054c9, short 091054c),
  great-grandparent
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (token 36cbb963, short 36cbb96),
  subject
  `work: push166 record, status73, release64, health92, assets80, tmpimage68`.
  Parent subject
  `work: push165 record, status72, release64, health91, assets79, tmpimage67`.
- Recorded end snapshot (`logs/phase-assets82-snapshot-end.log`):
  HEAD_SHORT 833de04, token 833de04f, token 833de04, HEAD_FULL
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`,
  parent
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token e2f0f378),
  grandparent
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token 091054c9),
  subject
  `work: push166 record, status73, release64, health92, assets80, tmpimage68`.
  HEAD stable between start and end snapshots (833de04 -> 833de04):
  `PUSH167-AUDIT.md` PRESENT at both snapshots (3877 B, audit file
  present, record commit is HEAD at snapshots).
- HEAD actual: 833de04 at start snapshot and 833de04 at end snapshot —
  start full 833de04f4028ba68b1c5e0a9177dd7489f63cb5b verified above;
  end full 833de04f4028ba68b1c5e0a9177dd7489f63cb5b verified above;
  briefed token e2f0f378 verified live as parent (PUSH165-record commit,
  subject push165 record above, PUSH166-AUDIT.md PRESENT at start+end);
  briefed ASSETS81 HEAD token e2f0f378 now parent (verified);
  tokens 833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04,
  e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c,
  36cbb9636f2256aaafe85f37249f2a323549e95e, 36cbb963, 36cbb96,
  9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b carried;
  `PUSH167-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH166-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH165-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE78-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE77-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS74-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS73-AUDIT.md` PRESENT at start+end snapshots.
- PUSH168 may land note: HEAD at push166-record commit 833de04f at
  start snapshot (e2f0f378 parent verified, PUSH167 audit 3877 B PRESENT
  at start+end);
  PUSH167 record commit landed as 833de04f (PUSH167 may land note,
  superseded, landed);
  A further bundle may advance HEAD beyond 833de04f (PUSH168 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (833de04f, e2f0f378, 091054c9, 36cbb963, 9c3d5ffa, cc38b5bb + full forms).
  PUSH167 may land note carried for continuity (superseded, landed).
  PUSH166 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets82.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8361074688`, ASSETS81 start
8364392448 delta -3317760 + arithmetic 8361074688-8364392448=-3317760,
ASSETS81 end 8364212224 delta -3137536 + arithmetic
8361074688-8364212224=-3137536,
gate 7441920000 + margin 919154688 + arithmetic
8361074688-7441920000=919154688 + PASS, end DF 8359256064 delta
-1818624 + arithmetic 8359256064-8361074688=-1818624 + end margin
917336064 + arithmetic 8359256064-7441920000=917336064,
TMPIMAGE77 probe 8362643456 delta -1568768 + margin 920723456 + arithmetic 8361074688-8362643456=-1568768,
TMPIMAGE76 probe 8373923840 delta -12849152 + margin 932003840 + arithmetic 8361074688-8373923840=-12849152,
STATUS74 live 8364343296 delta -3268608 + margin 922423296 + arithmetic 8361074688-8364343296=-3268608,
STATUS73 live 8369938432 delta -8863744 + margin 928018432 + arithmetic 8361074688-8369938432=-8863744,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 833de04f4028ba68b1c5e0a9177dd7489f63cb5b full
HEAD token + 833de04f token + 833de04 token +
e2f0f378e48cb02227fdeff5a667e41b9a825358 full parent token + e2f0f378 token + e2f0f37 token +
091054c9523f6d7ae5a0162f50cc8c838f351d98 full grandparent token + 091054c9 token + 091054c token +
36cbb9636f2256aaafe85f37249f2a323549e95e full token + 36cbb963 token + 36cbb96 token +
9c3d5ffa410b84f2a90885fe2502bff4c666758b full token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full token + cc38b5bb token + cc38b5b token +
PUSH168 may land note + PUSH167 may land note + PUSH166 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE78-AUDIT.md` ABSENT token,
`TMPIMAGE77-AUDIT.md` PRESENT token,
`TMPIMAGE76-AUDIT.md` PRESENT token,
`STATUS74-AUDIT.md` PRESENT token,
`STATUS73-AUDIT.md` PRESENT token,
`ASSETS81-AUDIT.md` PRESENT token,
`ASSETS80-AUDIT.md` PRESENT token,
`PUSH167-AUDIT.md` PRESENT token,
`PUSH166-AUDIT.md` PRESENT token,
`PUSH165-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.740/17.244/15.744 + 15.711/17.215/15.715 +
15.714/17.218/15.718 + 15.681/17.185/15.685,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE78/TMPIMAGE77/TMPIMAGE76/STATUS74/STATUS73/
PUSH167/PUSH166/PUSH165 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets82-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets82/seed-audit.md`, df
  token flipped `DF_FREE 8361074688`->`DF_FREE 8361074689`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets82-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets82-harness-postclean.log`), seed FAIL
  (`logs/phase-assets82-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets82-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets82.py`,
`logs/phase-assets82-*.log`.
