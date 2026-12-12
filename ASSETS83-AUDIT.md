# ASSETS83 audit — disk + out/ assets snapshot #83 (report only)

Lane ASSETS83. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets83/` (removed at end, verified absent).
Logs: `logs/phase-assets83-*.log`. Harness: `scripts/test-assets83.py`.

Sources read: `ASSETS82-AUDIT.md` (DF 8361074688 start ->
8359256064 end, margin +919154688 start / +917336064 end,
HEAD 833de04f PUSH167 briefed, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD, TMPIMAGE78 ABSENT-at-ASSETS82,
STATUS74 PRESENT-at-ASSETS82),
`TMPIMAGE79-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS75-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane).
`TMPIMAGE78-AUDIT.md` sibling present 17961 B at start+end
snapshots this lane (ABSENT at ASSETS82; now present).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets83-snapshot.log`, rc0, scratch
`tmp/phase-assets83/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets83-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets83-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:47:01+02:00 start,
2026-12-12T04:47:05+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS82; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets83-snapshot.log`):
DF_FREE 8352276480

Arithmetic: 8352276480-8361074688=-8798208
Arithmetic: 8352276480-8359256064=-6979584
Arithmetic: 8352276480-8364392448=-12115968
Arithmetic: 8352276480-8364212224=-11935744
Arithmetic: 8352276480-8369537024=-17260544
Arithmetic: 8352276480-8369258496=-16982016
Arithmetic: 8352276480-8362643456=-10366976
Arithmetic: 8352276480-8373923840=-21647360
Arithmetic: 8352276480-8364343296=-12066816
Arithmetic: 8352276480-8369938432=-17661952
Arithmetic: 8352276480-7441920000=910356480
Arithmetic: 8352006144-8352276480=-270336
Arithmetic: 8352006144-7441920000=910086144
Arithmetic: 8352006144-8361074688=-9068544
Arithmetic: 8352006144-8359256064=-7249920
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS83 now (start snapshot) | 8352276480 | — |
| ASSETS82 start baseline | 8361074688 | -8798208 |
| ASSETS82 end baseline | 8359256064 | -6979584 |
| ASSETS81 start baseline | 8364392448 | -12115968 |
| ASSETS81 end baseline | 8364212224 | -11935744 |
| ASSETS80 start baseline | 8369537024 | -17260544 |
| ASSETS80 end baseline | 8369258496 | -16982016 |
| TMPIMAGE77 probe baseline | 8362643456 | -10366976 |
| TMPIMAGE76 probe baseline | 8373923840 | -21647360 |
| STATUS74 live baseline | 8364343296 | -12066816 |
| STATUS73 live baseline | 8369938432 | -17661952 |
| Build gate | 7441920000 | +910356480 margin now |

Gate verdict: live free 8352276480 B ≥ 7441920000 B build gate — PASS,
margin +910356480 B. Vs ASSETS82 start 8361074688: -8798208 B
(margin +919154688 at its start); vs ASSETS82 end 8359256064:
-6979584 B (margin +917336064 at its end); vs ASSETS81 start
8364392448: -12115968 B (margin +922472448 at its start); vs
ASSETS81 end 8364212224: -11935744 B (margin +922292224 at its end); vs
ASSETS80 start 8369537024: -17260544 B (margin +927617024 at its start); vs
TMPIMAGE77 probe 8362643456: -10366976 B (margin +920723456 at its
probe); vs TMPIMAGE76 probe 8373923840: -21647360 B
(margin +932003840 at its probe); vs STATUS74 live 8364343296:
-12066816 B (margin +922423296 at its snapshot); vs STATUS73 live
8369938432: -17661952 B (margin +928018432 at its snapshot);
older margins: ASSETS80 end +927338496.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8352276480 -> 8352006144 -270336 B, still PASS
margin +910086144 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-82 margin series declining down to ~917MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~917MB at ASSETS82 end,
now ~910MB at start, ~910MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets83-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS82 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS82 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS82 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE79/STATUS75 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS82).

Live names at start snapshot (exact, `logs/phase-assets83-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS82/TMPIMAGE78. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets83-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS82 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE78,
now (2026-12-12T04:47+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE78/ASSETS82, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE77 probe 15.711/17.215/15.715h remaining;
at TMPIMAGE76 probe 15.740/17.244/15.744h remaining;
at ASSETS82 start 15.681/17.185/15.685h remaining;
at this lane start 15.660/17.164/15.664h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE79 sibling (this lane — absent at start+end):
`TMPIMAGE79-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE78.
`TMPIMAGE78-AUDIT.md` PRESENT at start+end snapshots (17961 B).
`TMPIMAGE77-AUDIT.md` PRESENT at start+end snapshots (20112 B).
`TMPIMAGE76-AUDIT.md` PRESENT at start+end snapshots (19839 B).

STATUS75 sibling (this lane — absent at start+end):
`STATUS75-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent).
`STATUS74-AUDIT.md` PRESENT at start+end snapshots (51181 B).
`STATUS73-AUDIT.md` PRESENT at start+end snapshots (49606 B).
Tokens carried: DF live 8364343296 margin +922423296 at STATUS74 snapshot,
HEAD e2f0f378 there (full e2f0f378e48cb02227fdeff5a667e41b9a825358 there);
DF live 8369938432 margin +928018432 at STATUS73 snapshot,
HEAD 091054c9 there (full 091054c9523f6d7ae5a0162f50cc8c838f351d98 there).

`ASSETS82-AUDIT.md` PRESENT at start+end snapshots (16996 B).
`ASSETS81-AUDIT.md` PRESENT at start+end snapshots (18089 B).
`PUSH168-AUDIT.md` PRESENT at start+end snapshots (3938 B).
`PUSH167-AUDIT.md` PRESENT at start+end snapshots (3877 B).
`PUSH166-AUDIT.md` PRESENT at start+end snapshots (4494 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 833de04f PUSH167 — superseded live:
  HEAD advanced to push167-record commit be06d14c at start snapshot
  verified live (parent 833de04f token 833de04f, grandparent e2f0f378).
- Recorded start snapshot (`logs/phase-assets83-snapshot.log`):
  HEAD_SHORT be06d14, token be06d14c, token be06d14, HEAD_FULL
  `be06d14c86055b5476bb9d2747a003d036633f9b`,
  parent
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token 833de04f, short 833de04),
  grandparent
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token e2f0f378, short e2f0f37),
  great-grandparent
  `091054c9523f6d7ae5a0162f50cc8c838f351d98` (token 091054c9, short 091054c),
  subject
  `work: push167 record, status74, release65, health92, assets81, tmpimage69`.
  Parent subject
  `work: push166 record, status73, release64, health92, assets80, tmpimage68`.
- Recorded end snapshot (`logs/phase-assets83-snapshot-end.log`):
  HEAD_SHORT be06d14, token be06d14c, token be06d14, HEAD_FULL
  `be06d14c86055b5476bb9d2747a003d036633f9b`,
  parent
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (token 833de04f),
  grandparent
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` (token e2f0f378),
  subject
  `work: push167 record, status74, release65, health92, assets81, tmpimage69`.
  HEAD stable between start and end snapshots (be06d14 -> be06d14):
  `PUSH168-AUDIT.md` PRESENT at both snapshots (3938 B, audit file
  present, record commit is HEAD at snapshots).
- HEAD actual: be06d14 at start snapshot and be06d14 at end snapshot —
  start full be06d14c86055b5476bb9d2747a003d036633f9b verified above;
  end full be06d14c86055b5476bb9d2747a003d036633f9b verified above;
  briefed token 833de04f verified live as parent (PUSH166-record commit,
  subject push166 record above, PUSH168-AUDIT.md PRESENT at start+end);
  briefed ASSETS82 HEAD token 833de04f now parent (verified);
  tokens be06d14c86055b5476bb9d2747a003d036633f9b, be06d14c, be06d14,
  833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04,
  e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c,
  36cbb9636f2256aaafe85f37249f2a323549e95e, 36cbb963, 36cbb96,
  9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b carried;
  `PUSH168-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH167-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH166-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE79-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE78-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS75-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS74-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS73-AUDIT.md` PRESENT at start+end snapshots.
- PUSH169 may land note: HEAD at push167-record commit be06d14c at
  start snapshot (833de04f parent verified, PUSH168 audit 3938 B PRESENT
  at start+end);
  PUSH168 record commit landed as be06d14c (PUSH168 may land note,
  superseded, landed);
  A further bundle may advance HEAD beyond be06d14c (PUSH169 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (be06d14c, 833de04f, e2f0f378, 091054c9, 36cbb963, 9c3d5ffa, cc38b5bb + full forms).
  PUSH168 may land note carried for continuity (superseded, landed).
  PUSH167 may land note carried for continuity.
  PUSH166 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets83.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8352276480`, ASSETS82 start
8361074688 delta -8798208 + arithmetic 8352276480-8361074688=-8798208,
ASSETS82 end 8359256064 delta -6979584 + arithmetic
8352276480-8359256064=-6979584,
gate 7441920000 + margin 910356480 + arithmetic
8352276480-7441920000=910356480 + PASS, end DF 8352006144 delta
-270336 + arithmetic 8352006144-8352276480=-270336 + end margin
910086144 + arithmetic 8352006144-7441920000=910086144,
TMPIMAGE77 probe 8362643456 delta -10366976 + margin 920723456 + arithmetic 8352276480-8362643456=-10366976,
TMPIMAGE76 probe 8373923840 delta -21647360 + margin 932003840 + arithmetic 8352276480-8373923840=-21647360,
STATUS74 live 8364343296 delta -12066816 + margin 922423296 + arithmetic 8352276480-8364343296=-12066816,
STATUS73 live 8369938432 delta -17661952 + margin 928018432 + arithmetic 8352276480-8369938432=-17661952,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, be06d14c86055b5476bb9d2747a003d036633f9b full
HEAD token + be06d14c token + be06d14 token +
833de04f4028ba68b1c5e0a9177dd7489f63cb5b full parent token + 833de04f token + 833de04 token +
e2f0f378e48cb02227fdeff5a667e41b9a825358 full grandparent token + e2f0f378 token + e2f0f37 token +
091054c9523f6d7ae5a0162f50cc8c838f351d98 full token + 091054c9 token + 091054c token +
36cbb9636f2256aaafe85f37249f2a323549e95e full token + 36cbb963 token + 36cbb96 token +
9c3d5ffa410b84f2a90885fe2502bff4c666758b full token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full token + cc38b5bb token + cc38b5b token +
PUSH169 may land note + PUSH168 may land note + PUSH167 may land note + PUSH166 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE79-AUDIT.md` ABSENT token,
`TMPIMAGE78-AUDIT.md` PRESENT token,
`TMPIMAGE77-AUDIT.md` PRESENT token,
`TMPIMAGE76-AUDIT.md` PRESENT token,
`STATUS75-AUDIT.md` ABSENT token,
`STATUS74-AUDIT.md` PRESENT token,
`STATUS73-AUDIT.md` PRESENT token,
`ASSETS82-AUDIT.md` PRESENT token,
`ASSETS81-AUDIT.md` PRESENT token,
`PUSH168-AUDIT.md` PRESENT token,
`PUSH167-AUDIT.md` PRESENT token,
`PUSH166-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.740/17.244/15.744 + 15.711/17.215/15.715 +
15.681/17.185/15.685 + 15.660/17.164/15.664,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE79/TMPIMAGE78/TMPIMAGE77/TMPIMAGE76/STATUS75/STATUS74/STATUS73/
PUSH168/PUSH167/PUSH166 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets83-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets83/seed-audit.md`, df
  token flipped `DF_FREE 8352276480`->`DF_FREE 8352276481`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets83-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets83-harness-postclean.log`), seed FAIL
  (`logs/phase-assets83-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets83-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets83.py`,
`logs/phase-assets83-*.log`.
