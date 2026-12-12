# ASSETS80 audit — disk + out/ assets snapshot #80 (report only)

Lane ASSETS80. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets80/` (removed at end, verified absent).
Logs: `logs/phase-assets80-*.log`. Harness: `scripts/test-assets80.py`.

Sources read: `ASSETS79-AUDIT.md` (DF 8383721472 start ->
8383574016 end, margin +941801472 start / +941654016 end,
HEAD 9c3d5ffa snapshot live 36cbb963 PUSH164,
15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD,
TMPIMAGE73/STATUS71 PRESENT-at-ASSETS79),
`TMPIMAGE75-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 19291 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8371216384
at 2026-12-12T04:40:51+02:00, hours 15.763/17.267/15.767 at its probe),
`STATUS73-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; `STATUS72-AUDIT.md` PRESENT
44959 B as context, live DF 8375595008 margin +933675008 at its
snapshot 2026-12-12T04:39:19+02:00, HEAD 36cbb963 there).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets80-snapshot.log`, rc0, scratch
`tmp/phase-assets80/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets80-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets80-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:41:50+02:00 start,
2026-12-12T04:41:53+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS79; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets80-snapshot.log`):
DF_FREE 8369537024

Arithmetic: 8369537024-8383721472=-14184448
Arithmetic: 8369537024-8383574016=-14036992
Arithmetic: 8369537024-8385081344=-15544320
Arithmetic: 8369537024-8383643648=-14106624
Arithmetic: 8369537024-8371216384=-1679360
Arithmetic: 8369537024-8383438848=-13901824
Arithmetic: 8369537024-8388829184=-19292160
Arithmetic: 8369537024-8394588160=-25051136
Arithmetic: 8369537024-8388202496=-18665472
Arithmetic: 8369537024-8396296192=-26759168
Arithmetic: 8369537024-8375595008=-6057984
Arithmetic: 8369537024-7441920000=927617024
Arithmetic: 8369258496-8369537024=-278528
Arithmetic: 8369258496-7441920000=927338496
Arithmetic: 8369258496-8383721472=-14462976
Arithmetic: 8369258496-8383574016=-14315520
Arithmetic: 8369258496-8371216384=-1957888
Arithmetic: 8369258496-8388829184=-19570688
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS80 now (start snapshot) | 8369537024 | — |
| ASSETS79 start baseline | 8383721472 | -14184448 |
| ASSETS79 end baseline | 8383574016 | -14036992 |
| ASSETS78 start baseline | 8385081344 | -15544320 |
| ASSETS78 end baseline | 8383643648 | -14106624 |
| TMPIMAGE75 probe baseline | 8371216384 | -1679360 |
| TMPIMAGE74 probe baseline | 8383438848 | -13901824 |
| TMPIMAGE73 probe baseline | 8388829184 | -19292160 |
| TMPIMAGE72 probe baseline | 8394588160 | -25051136 |
| STATUS72 live baseline | 8375595008 | -6057984 |
| STATUS71 live baseline | 8388202496 | -18665472 |
| STATUS70 live baseline | 8396296192 | -26759168 |
| Build gate | 7441920000 | +927617024 margin now |

Gate verdict: live free 8369537024 B ≥ 7441920000 B build gate — PASS,
margin +927617024 B. Vs ASSETS79 start 8383721472: -14184448 B
(margin +941801472 at its start); vs ASSETS79 end 8383574016:
-14036992 B (margin +941654016 at its end); vs ASSETS78 start
8385081344: -15544320 B (margin +943161344 at its start); vs
TMPIMAGE75 probe 8371216384: -1679360 B (margin +929296384 at its
probe); vs TMPIMAGE74 probe 8383438848: -13901824 B
(margin +941518848 at its probe); vs TMPIMAGE73 probe 8388829184:
-19292160 B (margin +946909184 at its probe); vs STATUS72 live
8375595008: -6057984 B (margin +933675008 at its snapshot);
vs STATUS71 live 8388202496: -18665472 B (margin +946282496);
vs STATUS70 live 8396296192: -26759168 B (margin +954376192);
older margins: ASSETS78 end +941723648, TMPIMAGE72 probe +952668160.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8369537024 -> 8369258496 -278528 B, still PASS
margin +927338496 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-79 margin series declining down to ~941MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~941MB at ASSETS79 start/end,
now ~928MB at start, ~927MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets80-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS79 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS79 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS79 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE75/STATUS73 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS79).

Live names at start snapshot (exact, `logs/phase-assets80-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS79/TMPIMAGE75. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets80-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS79 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE75,
now (2026-12-12T04:41+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE75/ASSETS79, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE75 probe 15.763/17.267/15.767h remaining;
at TMPIMAGE74 probe 15.798/17.302/15.802h remaining;
at ASSETS79 start 15.799/17.303/15.803h remaining;
at this lane start 15.746/17.250/15.750h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE75 sibling (this lane — present at start+end):
`TMPIMAGE75-AUDIT.md` PRESENT at start+end snapshots this lane
(19291 B at both snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE75, DF probe 8371216384 at its probe,
hours 15.763/17.267/15.767 at its probe.
`TMPIMAGE74-AUDIT.md` PRESENT at start+end snapshots (20409 B).
`TMPIMAGE73-AUDIT.md` PRESENT at start+end snapshots (19211 B).

STATUS73 sibling (this lane — absent at start+end):
`STATUS73-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent).
`STATUS72-AUDIT.md` PRESENT at start+end snapshots (44959 B).
`STATUS71-AUDIT.md` PRESENT at start+end snapshots (44685 B).
`STATUS70-AUDIT.md` PRESENT at start+end snapshots (51587 B).
Tokens carried: DF live 8375595008 margin +933675008 at STATUS72 snapshot,
HEAD 36cbb963 at its snapshot (full 36cbb9636f2256aaafe85f37249f2a323549e95e there);
DF live 8388202496 margin +946282496 at STATUS71 snapshot,
HEAD 9c3d5ff at its snapshot (full 9c3d5ffa410b84f2a90885fe2502bff4c666758b there).

`ASSETS79-AUDIT.md` PRESENT at start+end snapshots (19838 B).
`ASSETS78-AUDIT.md` PRESENT at start+end snapshots (19099 B).
`PUSH165-AUDIT.md` PRESENT at start+end snapshots (3886 B).
`PUSH164-AUDIT.md` PRESENT at start+end snapshots (3784 B).
`PUSH163-AUDIT.md` PRESENT at start+end snapshots (4090 B).
`PUSH162-AUDIT.md` PRESENT at start+end snapshots (4101 B).
`PUSH161-AUDIT.md` PRESENT at start+end snapshots (3862 B).
`PUSH160-AUDIT.md` PRESENT at start+end snapshots (3790 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 9c3d5ffa snapshot live 36cbb963
  PUSH164 — superseded live: HEAD advanced to push164-record commit
  091054c9 at start snapshot verified live (parent 36cbb963 token
  36cbb963, grandparent 9c3d5ffa).
- Recorded start snapshot (`logs/phase-assets80-snapshot.log`):
  HEAD_SHORT 091054c, token 091054c9, token 091054c, HEAD_FULL
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`,
  parent
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (token 36cbb963, short 36cbb96),
  grandparent
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token 9c3d5ffa, short 9c3d5ff),
  great-grandparent
  `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token cc38b5bb, short cc38b5b),
  subject
  `work: push164 record, status71, release63, health90, assets78, tmpimage66`.
  Parent subject
  `work: push163 record, status71, release63, health90, assets77, tmpimage65`.
- Recorded end snapshot (`logs/phase-assets80-snapshot-end.log`):
  HEAD_SHORT 091054c, token 091054c9, token 091054c, HEAD_FULL
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`,
  parent
  `36cbb9636f2256aaafe85f37249f2a323549e95e` (token 36cbb963),
  grandparent
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` (token 9c3d5ffa),
  subject
  `work: push164 record, status71, release63, health90, assets78, tmpimage66`.
  HEAD stable between start and end snapshots (091054c -> 091054c):
  `PUSH165-AUDIT.md` PRESENT at both snapshots (3886 B, audit file
  present, record commit not yet HEAD at snapshots).
- HEAD actual: 091054c at start snapshot and 091054c at end snapshot —
  start full 091054c9523f6d7ae5a0162f50cc8c838f351d98 verified above;
  end full 091054c9523f6d7ae5a0162f50cc8c838f351d98 verified above;
  briefed token 36cbb963 verified live as parent (PUSH163-record commit,
  subject push163 record above, PUSH164-AUDIT.md PRESENT at start+end);
  briefed ASSETS79 token 9c3d5ffa now grandparent (verified);
  tokens 091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c,
  36cbb9636f2256aaafe85f37249f2a323549e95e, 36cbb963, 36cbb96,
  9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b,
  d8f87e528cec20dd158bd5cbac672e2c0bd57567, d8f87e52, d8f87e5,
  cfdbd53255a7923924e467483b7e52ccb9d1950f, cfdbd532, cfdbd53,
  88539c51d96bc075d0d8d3593b4fab2a32d5b63c, 88539c51, 88539c5 carried;
  `PUSH165-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH164-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH163-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE75-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS73-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS72-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS71-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS70-AUDIT.md` PRESENT at start+end snapshots.
- PUSH165 may land note: HEAD at push164-record commit 091054c9 at
  start snapshot (36cbb963 parent verified, PUSH165 audit 3886 B PRESENT
  at start+end);
  PUSH165 record commit may land beyond 091054c9.
  A further bundle may advance HEAD beyond 091054c9 (PUSH165 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (091054c9, 36cbb963, 9c3d5ffa, cc38b5bb, d8f87e52, cfdbd532, 88539c51 + full forms).
  PUSH164 may land note carried for continuity (superseded, landed).
  PUSH163 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets80.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8369537024`, ASSETS79 start
8383721472 delta -14184448 + arithmetic 8369537024-8383721472=-14184448,
ASSETS79 end 8383574016 delta -14036992 + arithmetic
8369537024-8383574016=-14036992,
gate 7441920000 + margin 927617024 + arithmetic
8369537024-7441920000=927617024 + PASS, end DF 8369258496 delta
-278528 + arithmetic 8369258496-8369537024=-278528 + end margin
927338496 + arithmetic 8369258496-7441920000=927338496,
TMPIMAGE75 probe 8371216384 delta -1679360 + margin 929296384 + arithmetic 8369537024-8371216384=-1679360,
TMPIMAGE73 probe 8388829184 delta -19292160 + margin 946909184 + arithmetic 8369537024-8388829184=-19292160,
STATUS72 live 8375595008 delta -6057984 + margin 933675008 + arithmetic 8369537024-8375595008=-6057984,
STATUS71 live 8388202496 delta -18665472 + margin 946282496 + arithmetic 8369537024-8388202496=-18665472,
STATUS70 live 8396296192 delta -26759168 + margin 954376192 + arithmetic 8369537024-8396296192=-26759168,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 091054c9523f6d7ae5a0162f50cc8c838f351d98 full
HEAD token + 091054c9 token + 091054c token +
36cbb9636f2256aaafe85f37249f2a323549e95e full parent token + 36cbb963 token + 36cbb96 token +
9c3d5ffa410b84f2a90885fe2502bff4c666758b full grandparent token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full token + cc38b5bb token + cc38b5b token +
d8f87e528cec20dd158bd5cbac672e2c0bd57567 full token + d8f87e52 token + d8f87e5 token +
cfdbd53255a7923924e467483b7e52ccb9d1950f full token + cfdbd532 token + cfdbd53 token +
88539c51d96bc075d0d8d3593b4fab2a32d5b63c full token + 88539c51 token + 88539c5 token +
PUSH165 may land note + PUSH164 may land note + PUSH163 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE75-AUDIT.md` PRESENT token,
`STATUS73-AUDIT.md` ABSENT token,
`STATUS72-AUDIT.md` PRESENT token,
`STATUS71-AUDIT.md` PRESENT token,
`STATUS70-AUDIT.md` PRESENT token,
`TMPIMAGE74-AUDIT.md` PRESENT token,
`TMPIMAGE73-AUDIT.md` PRESENT token,
`ASSETS79-AUDIT.md` PRESENT token,
`ASSETS78-AUDIT.md` PRESENT token,
`PUSH165-AUDIT.md` PRESENT token,
`PUSH164-AUDIT.md` PRESENT token,
`PUSH163-AUDIT.md` PRESENT token,
`PUSH162-AUDIT.md` PRESENT token,
`PUSH161-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.763/17.267/15.767 + 15.799/17.303/15.803 +
15.746/17.250/15.750,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE75/STATUS73/STATUS72/STATUS71/STATUS70/TMPIMAGE74/TMPIMAGE73/
PUSH165/PUSH164/PUSH163 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets80-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets80/seed-audit.md`, df
  token flipped `DF_FREE 8369537024`->`DF_FREE 8369537025`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets80-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets80-harness-postclean.log`), seed FAIL
  (`logs/phase-assets80-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets80-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets80.py`,
`logs/phase-assets80-*.log`.
