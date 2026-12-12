# ASSETS81 audit — disk + out/ assets snapshot #81 (report only)

Lane ASSETS81. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets81/` (removed at end, verified absent).
Logs: `logs/phase-assets81-*.log`. Harness: `scripts/test-assets81.py`.

Sources read: `ASSETS80-AUDIT.md` (DF 8369537024 start ->
8369258496 end, margin +927617024 start / +927338496 end,
HEAD 091054c9 PUSH165, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD, TMPIMAGE75 PRESENT-at-ASSETS80,
STATUS73 ABSENT-at-ASSETS80),
`TMPIMAGE76-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 19839 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8373923840
at 2026-12-12T04:42:12+02:00, hours 15.740/17.244/15.744 at its probe),
`STATUS73-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 49606 B; live DF 8369938432 margin
+928018432 at its snapshot 2026-12-12T04:41:45+02:00, HEAD
091054c9 there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets81-snapshot.log`, rc0, scratch
`tmp/phase-assets81/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets81-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets81-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:43:46+02:00 start,
2026-12-12T04:43:51+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS80; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets81-snapshot.log`):
DF_FREE 8364392448

Arithmetic: 8364392448-8369537024=-5144576
Arithmetic: 8364392448-8369258496=-4866048
Arithmetic: 8364392448-8383721472=-19329024
Arithmetic: 8364392448-8383574016=-19181568
Arithmetic: 8364392448-8373923840=-9531392
Arithmetic: 8364392448-8371216384=-6823936
Arithmetic: 8364392448-8383438848=-19046400
Arithmetic: 8364392448-8388829184=-24436736
Arithmetic: 8364392448-8369938432=-5545984
Arithmetic: 8364392448-8375595008=-11202560
Arithmetic: 8364392448-8388202496=-23810048
Arithmetic: 8364392448-7441920000=922472448
Arithmetic: 8364212224-8364392448=-180224
Arithmetic: 8364212224-7441920000=922292224
Arithmetic: 8364212224-8369537024=-5324800
Arithmetic: 8364212224-8369258496=-5046272
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS81 now (start snapshot) | 8364392448 | — |
| ASSETS80 start baseline | 8369537024 | -5144576 |
| ASSETS80 end baseline | 8369258496 | -4866048 |
| ASSETS79 start baseline | 8383721472 | -19329024 |
| ASSETS79 end baseline | 8383574016 | -19181568 |
| TMPIMAGE76 probe baseline | 8373923840 | -9531392 |
| TMPIMAGE75 probe baseline | 8371216384 | -6823936 |
| TMPIMAGE74 probe baseline | 8383438848 | -19046400 |
| TMPIMAGE73 probe baseline | 8388829184 | -24436736 |
| STATUS73 live baseline | 8369938432 | -5545984 |
| STATUS72 live baseline | 8375595008 | -11202560 |
| STATUS71 live baseline | 8388202496 | -23810048 |
| Build gate | 7441920000 | +922472448 margin now |

Gate verdict: live free 8364392448 B ≥ 7441920000 B build gate — PASS,
margin +922472448 B. Vs ASSETS80 start 8369537024: -5144576 B
(margin +927617024 at its start); vs ASSETS80 end 8369258496:
-4866048 B (margin +927338496 at its end); vs ASSETS79 start
8383721472: -19329024 B (margin +941801472 at its start); vs
TMPIMAGE76 probe 8373923840: -9531392 B (margin +932003840 at its
probe); vs TMPIMAGE75 probe 8371216384: -6823936 B
(margin +929296384 at its probe); vs TMPIMAGE74 probe 8383438848:
-19046400 B (margin +941518848 at its probe); vs TMPIMAGE73 probe
8388829184: -24436736 B (margin +946909184 at its probe); vs
STATUS73 live 8369938432: -5545984 B (margin +928018432 at its
snapshot); vs STATUS72 live 8375595008: -11202560 B
(margin +933675008 at its snapshot); vs STATUS71 live 8388202496:
-23810048 B (margin +946282496); older margins: ASSETS79 end
+941654016, TMPIMAGE72 probe +952668160.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8364392448 -> 8364212224 -180224 B, still PASS
margin +922292224 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-80 margin series declining down to ~927MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~927MB at ASSETS80 start/end,
now ~922MB at start, ~922MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets81-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS80 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS80 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS80 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE76/STATUS73 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS80).

Live names at start snapshot (exact, `logs/phase-assets81-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS80/TMPIMAGE76. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets81-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS80 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE76,
now (2026-12-12T04:43+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE76/ASSETS80, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE76 probe 15.740/17.244/15.744h remaining;
at TMPIMAGE75 probe 15.763/17.267/15.767h remaining;
at ASSETS80 start 15.746/17.250/15.750h remaining;
at this lane start 15.714/17.218/15.718h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE76 sibling (this lane — present at start+end):
`TMPIMAGE76-AUDIT.md` PRESENT at start+end snapshots this lane
(19839 B at both snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE76, DF probe 8373923840 at its probe,
hours 15.740/17.244/15.744 at its probe.
`TMPIMAGE75-AUDIT.md` PRESENT at start+end snapshots (19291 B).
`TMPIMAGE74-AUDIT.md` PRESENT at start+end snapshots (20409 B).
`TMPIMAGE73-AUDIT.md` PRESENT at start+end snapshots (19211 B).

STATUS73 sibling (this lane — present at start+end):
`STATUS73-AUDIT.md` PRESENT at start+end snapshots this lane
(49606 B at both snapshots; was ABSENT at ASSETS80, now present).
`STATUS72-AUDIT.md` PRESENT at start+end snapshots (44959 B).
`STATUS71-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS70-AUDIT.md` PRESENT at start+end snapshots (51587 B).
Tokens carried: DF live 8369938432 margin +928018432 at STATUS73 snapshot,
HEAD 091054c9523f6d7ae5a0162f50cc8c838f351d98 token 091054c9 there;
DF live 8375595008 margin +933675008 at STATUS72 snapshot,
HEAD 36cbb963 there (full 36cbb9636f2256aaafe85f37249f2a323549e95e there).

`ASSETS80-AUDIT.md` PRESENT at start+end snapshots (18169 B).
`ASSETS79-AUDIT.md` PRESENT at start+end snapshots (19838 B).
`ASSETS78-AUDIT.md` PRESENT at start+end snapshots (19099 B).
`PUSH166-AUDIT.md` PRESENT at start+end snapshots (4494 B).
`PUSH165-AUDIT.md` PRESENT at start+end snapshots (3886 B).
`PUSH164-AUDIT.md` PRESENT at start+end snapshots (3784 B).
`PUSH163-AUDIT.md` PRESENT at start+end snapshots (4090 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 091054c9 PUSH165 — superseded live:
  HEAD advanced to push165-record commit e2f0f378 at start snapshot
  verified live (parent 091054c9 token 091054c9, grandparent 36cbb963).
- Recorded start snapshot (`logs/phase-assets81-snapshot.log`):
  HEAD_SHORT e2f0f37, token e2f0f378, token e2f0f37, HEAD_FULL
  `e2f0f378e48cb02227fdeff5a667e41b9a825358`,
  parent
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token 091054c9, short 091054c),
  grandparent
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (token 36cbb963, short 36cbb96),
  great-grandparent
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token 9c3d5ffa, short 9c3d5ff),
  subject
  `work: push165 record, status72, release64, health91, assets79, tmpimage67`.
  Parent subject
  `work: push164 record, status71, release63, health90, assets78, tmpimage66`.
- Recorded end snapshot (`logs/phase-assets81-snapshot-end.log`):
  HEAD_SHORT e2f0f37, token e2f0f378, token e2f0f37, HEAD_FULL
  `e2f0f378e48cb02227fdeff5a667e41b9a825358`,
  parent
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token 091054c9),
  grandparent
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (token 36cbb963),
  subject
  `work: push165 record, status72, release64, health91, assets79, tmpimage67`.
  HEAD stable between start and end snapshots (e2f0f37 -> e2f0f37):
  `PUSH166-AUDIT.md` PRESENT at both snapshots (4494 B, audit file
  present, record commit not yet HEAD at snapshots).
- HEAD actual: e2f0f37 at start snapshot and e2f0f37 at end snapshot —
  start full e2f0f378e48cb02227fdeff5a667e41b9a825358 verified above;
  end full e2f0f378e48cb02227fdeff5a667e41b9a825358 verified above;
  briefed token 091054c9 verified live as parent (PUSH164-record commit,
  subject push164 record above, PUSH165-AUDIT.md PRESENT at start+end);
  briefed ASSETS80 HEAD token 091054c9 now parent (verified);
  tokens e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c,
  36cbb9636f2256aaafe85f37249f2a323549e95e, 36cbb963, 36cbb96,
  9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b,
  d8f87e528cec20dd158bd5cbac672e2c0bd57567, d8f87e52, d8f87e5 carried;
  `PUSH166-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH165-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH164-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH163-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE76-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS73-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS72-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS71-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS70-AUDIT.md` PRESENT at start+end snapshots.
- PUSH166 may land note: HEAD at push165-record commit e2f0f378 at
  start snapshot (091054c9 parent verified, PUSH166 audit 4494 B PRESENT
  at start+end);
  PUSH166 record commit may land beyond e2f0f378.
  A further bundle may advance HEAD beyond e2f0f378 (PUSH166 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (e2f0f378, 091054c9, 36cbb963, 9c3d5ffa, cc38b5bb, d8f87e52 + full forms).
  PUSH165 may land note carried for continuity (superseded, landed).
  PUSH164 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets81.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8364392448`, ASSETS80 start
8369537024 delta -5144576 + arithmetic 8364392448-8369537024=-5144576,
ASSETS80 end 8369258496 delta -4866048 + arithmetic
8364392448-8369258496=-4866048,
gate 7441920000 + margin 922472448 + arithmetic
8364392448-7441920000=922472448 + PASS, end DF 8364212224 delta
-180224 + arithmetic 8364212224-8364392448=-180224 + end margin
922292224 + arithmetic 8364212224-7441920000=922292224,
TMPIMAGE76 probe 8373923840 delta -9531392 + margin 932003840 + arithmetic 8364392448-8373923840=-9531392,
TMPIMAGE75 probe 8371216384 delta -6823936 + margin 929296384 + arithmetic 8364392448-8371216384=-6823936,
TMPIMAGE73 probe 8388829184 delta -24436736 + margin 946909184 + arithmetic 8364392448-8388829184=-24436736,
STATUS73 live 8369938432 delta -5545984 + margin 928018432 + arithmetic 8364392448-8369938432=-5545984,
STATUS72 live 8375595008 delta -11202560 + margin 933675008 + arithmetic 8364392448-8375595008=-11202560,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, e2f0f378e48cb02227fdeff5a667e41b9a825358 full
HEAD token + e2f0f378 token + e2f0f37 token +
091054c9523f6d7ae5a0162f50cc8c838f351d98 full parent token + 091054c9 token + 091054c token +
36cbb9636f2256aaafe85f37249f2a323549e95e full grandparent token + 36cbb963 token + 36cbb96 token +
9c3d5ffa410b84f2a90885fe2502bff4c666758b full token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full token + cc38b5bb token + cc38b5b token +
d8f87e528cec20dd158bd5cbac672e2c0bd57567 full token + d8f87e52 token + d8f87e5 token +
PUSH166 may land note + PUSH165 may land note + PUSH164 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE76-AUDIT.md` PRESENT token,
`STATUS73-AUDIT.md` PRESENT token,
`STATUS72-AUDIT.md` PRESENT token,
`STATUS71-AUDIT.md` PRESENT token,
`STATUS70-AUDIT.md` PRESENT token,
`TMPIMAGE75-AUDIT.md` PRESENT token,
`TMPIMAGE74-AUDIT.md` PRESENT token,
`TMPIMAGE73-AUDIT.md` PRESENT token,
`ASSETS80-AUDIT.md` PRESENT token,
`ASSETS79-AUDIT.md` PRESENT token,
`ASSETS78-AUDIT.md` PRESENT token,
`PUSH166-AUDIT.md` PRESENT token,
`PUSH165-AUDIT.md` PRESENT token,
`PUSH164-AUDIT.md` PRESENT token,
`PUSH163-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.740/17.244/15.744 + 15.763/17.267/15.767 +
15.746/17.250/15.750 + 15.714/17.218/15.718,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE76/STATUS73/STATUS72/STATUS71/STATUS70/TMPIMAGE75/TMPIMAGE74/TMPIMAGE73/
PUSH166/PUSH165/PUSH164/PUSH163 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets81-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets81/seed-audit.md`, df
  token flipped `DF_FREE 8364392448`->`DF_FREE 8364392449`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets81-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets81-harness-postclean.log`), seed FAIL
  (`logs/phase-assets81-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets81-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets81.py`,
`logs/phase-assets81-*.log`.
