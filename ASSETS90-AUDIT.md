# ASSETS90 audit — disk + out/ assets snapshot #90 (report only)

Lane ASSETS90. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets90/` (removed at end, verified absent).
Logs: `logs/phase-assets90-*.log`. Harness: `scripts/test-assets90.py`.

Sources read: `ASSETS89-AUDIT.md` (DF 8309833728 start ->
8309653504 end, margin +867913728 start / +867733504 end,
HEAD d4e3dd06 PUSH171 snapshot live d658c63 PUSH172, 15 imgs,
feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD),
`TMPIMAGE86-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS79-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets90-snapshot.log`, rc0, scratch
`tmp/phase-assets90/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets90-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets90-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:58:50+02:00 start,
2026-12-12T04:58:56+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS89; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets90-snapshot.log`):
DF_FREE 8302419968

Arithmetic: 8302419968-8309833728=-7413760
Arithmetic: 8302419968-8309653504=-7233536
Arithmetic: 8302419968-8318758912=-16338944
Arithmetic: 8302419968-8316108800=-13688832
Arithmetic: 8302419968-8316583936=-14163968
Arithmetic: 8302419968-8316366848=-13946880
Arithmetic: 8302419968-8320053248=-17633280
Arithmetic: 8302419968-8316026880=-13606912
Arithmetic: 8302419968-8315568128=-13148160
Arithmetic: 8302419968-8309407744=-6987776
Arithmetic: 8302419968-8324988928=-22568960
Arithmetic: 8302419968-8324661248=-22241280
Arithmetic: 8302419968-7441920000=860499968
Arithmetic: 8302047232-8302419968=-372736
Arithmetic: 8302047232-7441920000=860127232
Arithmetic: 8302047232-8309833728=-7786496
Arithmetic: 8302047232-8309653504=-7606272
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS90 now (start snapshot) | 8302419968 | — |
| ASSETS89 start baseline | 8309833728 | -7413760 |
| ASSETS89 end baseline | 8309653504 | -7233536 |
| ASSETS88 start baseline | 8318758912 | -16338944 |
| ASSETS88 end baseline | 8316108800 | -13688832 |
| ASSETS87 start baseline | 8316583936 | -14163968 |
| ASSETS87 end baseline | 8316366848 | -13946880 |
| STATUS79 live baseline | 8316026880 | -13606912 |
| STATUS79 end baseline | 8315568128 | -13148160 |
| STATUS78 live baseline | 8320053248 | -17633280 |
| TMPIMAGE86 probe baseline | 8309407744 | -6987776 |
| ASSETS86 start baseline | 8324988928 | -22568960 |
| ASSETS86 end baseline | 8324661248 | -22241280 |
| Build gate | 7441920000 | +860499968 margin now |

Gate verdict: live free 8302419968 B ≥ 7441920000 B build gate — PASS,
margin +860499968 B. Vs ASSETS89 start 8309833728: -7413760 B
(margin +867913728 at its start); vs ASSETS89 end 8309653504:
-7233536 B (margin +867733504 at its end); vs ASSETS88 start
8318758912: -16338944 B (margin +876838912 at its start); vs
STATUS79 live 8316026880: -13606912 B (margin +874106880 at its snapshot);
vs STATUS78 live 8320053248: -17633280 B (margin +878133248 at its snapshot);
vs TMPIMAGE86 probe 8309407744: -6987776 B (margin +867487744 at its probe);
vs ASSETS87 start 8316583936 margin +874663936; vs STATUS79 end
8315568128 margin +873648128; vs ASSETS86 start 8324988928 margin +883068928;
older margins: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8302419968 -> 8302047232 -372736 B, still PASS
margin +860127232 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-89 margin series declining down to ~868MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~868MB at ASSETS89 end,
now ~860MB at start, ~860MB at end — single snapshots not growth evidence.
Margin ~867MB declining series noted in brief; this lane ~860MB start / ~860MB end.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets90-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS89 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS89 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS89 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE86/STATUS79 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS89).

Live names at start snapshot (exact, `logs/phase-assets90-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS89/TMPIMAGE86. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets90-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS89 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE86,
now (2026-12-12T04:58+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE86/ASSETS89, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE86 probe 15.484/16.988/15.488h remaining;
at ASSETS89 start 15.487/16.991/15.491h remaining;
at this lane start 15.463/16.967/15.467h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE86 sibling (this lane — present at start+end):
`TMPIMAGE86-AUDIT.md` PRESENT at start+end snapshots this lane
(20348 B; completed since ASSETS89 where it was ABSENT).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE86.
`TMPIMAGE85-AUDIT.md` PRESENT at start+end snapshots (20609 B).
`TMPIMAGE84-AUDIT.md` PRESENT at start+end snapshots (20120 B).
`TMPIMAGE83-AUDIT.md` PRESENT at start+end snapshots (19764 B).
`TMPIMAGE82-AUDIT.md` PRESENT at start+end snapshots (19737 B).

STATUS79 sibling (this lane — present at start+end):
`STATUS79-AUDIT.md` PRESENT at start+end snapshots this lane
(47997 B; completed since ASSETS89 where it was ABSENT).
`STATUS78-AUDIT.md` PRESENT at start+end snapshots (44977 B).
`STATUS77-AUDIT.md` PRESENT at start+end snapshots (46408 B).
`STATUS76-AUDIT.md` PRESENT at start+end snapshots (43125 B).
`STATUS75-AUDIT.md` PRESENT at start+end snapshots (49778 B).
Tokens carried: DF live 8316026880 margin +874106880 at STATUS79 snapshot,
HEAD d4e3dd06 there (full d4e3dd061f59b11c9003feb315d0917d55b0ca76 there);
DF live 8320053248 margin +878133248 at STATUS78 snapshot,
HEAD d6082534 there (full d6082534691f6b80a3ef6f6f07087d28ff6b56cb there).

`ASSETS89-AUDIT.md` PRESENT at start+end snapshots (22993 B, completed).
`ASSETS88-AUDIT.md` PRESENT at start+end snapshots (21616 B).
`ASSETS87-AUDIT.md` PRESENT at start+end snapshots (21319 B).
`ASSETS86-AUDIT.md` PRESENT at start+end snapshots (19994 B).
`PUSH173-AUDIT.md` ABSENT at start+end snapshots.
`PUSH172-AUDIT.md` PRESENT at start+end snapshots (3845 B).
`PUSH171-AUDIT.md` PRESENT at start+end snapshots (4423 B).
`PUSH170-AUDIT.md` PRESENT at start+end snapshots (4088 B).
`HEALTH99-AUDIT.md` PRESENT at start+end snapshots (16171 B).
`HEALTH98-AUDIT.md` PRESENT at start+end snapshots (16405 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD d4e3dd06 PUSH171 per ASSETS89 —
  verified live: HEAD at push171-record commit d658c63 at start+end
  snapshots (parent d4e3dd06 token d4e3dd06, grandparent d6082534).
  PUSH172 landed since ASSETS89 (HEAD moved d4e3dd06 -> d658c63).
- Recorded start snapshot (`logs/phase-assets90-snapshot.log`):
  HEAD_SHORT d658c63, token d658c63b, token d658c63, HEAD_FULL
  `d658c63bb6397e1021b272e12fea61d62c19354b`,
  parent
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token d4e3dd06, short d4e3dd0),
  grandparent
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token d6082534, short d608253),
  great-grandparent
  `093a3aec29c966d0f660da13fcca2df228e27078` (token 093a3aec, short 093a3ae),
  subject
  `work: push171 record, status78, release71, health98, assets85, tmpimage73`.
  Parent subject
  `work: push170 record, status77, release70, health97, assets84, tmpimage72`.
- Recorded end snapshot (`logs/phase-assets90-snapshot-end.log`):
  HEAD_SHORT d658c63, token d658c63b, token d658c63, HEAD_FULL
  `d658c63bb6397e1021b272e12fea61d62c19354b`,
  parent
  `d4e3dd061f59b11c9003feb315d0917d55b0ca76` (token d4e3dd06),
  grandparent
  `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` (token d6082534),
  subject
  `work: push171 record, status78, release71, health98, assets85, tmpimage73`.
  HEAD stable between start and end snapshots (d658c63b -> d658c63b):
  `PUSH172-AUDIT.md` PRESENT at both snapshots (3845 B, audit file
  present, record commit is HEAD at snapshots).
- HEAD actual: d658c63 at start snapshot and d658c63 at end snapshot —
  start full d658c63bb6397e1021b272e12fea61d62c19354b verified above;
  end full d658c63bb6397e1021b272e12fea61d62c19354b verified above;
  briefed token d4e3dd06 verified live as parent (PUSH171 HEAD at ASSETS89);
  tokens d658c63bb6397e1021b272e12fea61d62c19354b, d658c63b, d658c63,
  d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0,
  d6082534691f6b80a3ef6f6f07087d28ff6b56cb, d6082534, d608253,
  093a3aec29c966d0f660da13fcca2df228e27078, 093a3aec, 093a3ae,
  be06d14c86055b5476bb9d2747a003d036633f9b, be06d14c, be06d14,
  833de04f4028ba68b1c5e0a9177dd7489f63cb5b, 833de04f, 833de04,
  e2f0f378e48cb02227fdeff5a667e41b9a825358, e2f0f378, e2f0f37,
  091054c9523f6d7ae5a0162f50cc8c838f351d98, 091054c9, 091054c carried;
  `PUSH173-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH172-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH171-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE86-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS79-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS89-AUDIT.md` PRESENT at start+end snapshots.
- PUSH173 may land note: `PUSH173-AUDIT.md` ABSENT at start+end;
  PUSH173 record commit not yet HEAD (PUSH173 may land note);
  PUSH172 record commit is HEAD (d658c63b, PUSH172 audit PRESENT);
  A further bundle may advance HEAD beyond d658c63b (PUSH173 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (d658c63b, d4e3dd06, d6082534, 093a3aec, be06d14c, 833de04f, e2f0f378, 091054c9 + full forms).
  PUSH172 may land note carried for continuity (superseded, landed as HEAD d658c63b).
  PUSH171 may land note carried for continuity (superseded, landed as HEAD d4e3dd06 parent).
  PUSH170 may land note carried for continuity (superseded, landed).

## Harness / seed / cleanup

`scripts/test-assets90.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8302419968`, ASSETS89 start
8309833728 delta -7413760 + arithmetic 8302419968-8309833728=-7413760,
ASSETS89 end 8309653504 delta -7233536 + arithmetic 8302419968-8309653504=-7233536,
gate 7441920000 + margin 860499968 + arithmetic
8302419968-7441920000=860499968 + PASS, end DF 8302047232 delta
-372736 + arithmetic 8302047232-8302419968=-372736 + end margin
860127232 + arithmetic 8302047232-7441920000=860127232,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, d658c63bb6397e1021b272e12fea61d62c19354b full
HEAD token + d658c63b token + d658c63 token +
d4e3dd061f59b11c9003feb315d0917d55b0ca76 full parent token + d4e3dd06 token + d4e3dd0 token +
d6082534691f6b80a3ef6f6f07087d28ff6b56cb full grandparent token + d6082534 token +
093a3aec29c966d0f660da13fcca2df228e27078 full token + 093a3aec token,
PUSH173 may land note + PUSH172 may land note + PUSH171 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE86-AUDIT.md` PRESENT token,
`STATUS79-AUDIT.md` PRESENT token,
`ASSETS89-AUDIT.md` PRESENT token,
`PUSH173-AUDIT.md` ABSENT token,
`PUSH172-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.484/16.988/15.488 + 15.463/16.967/15.467,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; siblings live presence
printed snapshot-only, not hard-asserted). Live DF and live HEAD
printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not
hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets90-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets90/seed-audit.md`, df
  token flipped `DF_FREE 8302419968`->`DF_FREE 8302419969`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets90-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets90-harness-postclean.log`), seed FAIL
  (`logs/phase-assets90-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets90-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets90.py`,
`logs/phase-assets90-*.log`.
