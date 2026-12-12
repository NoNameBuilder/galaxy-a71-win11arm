# ASSETS94 audit — disk + out/ assets snapshot #94 (report only)

Lane ASSETS94. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets94/` (removed at end, verified absent).
Logs: `logs/phase-assets94-*.log`. Harness: `scripts/test-assets94.py`.

Sources read: `ASSETS93-AUDIT.md` (DF 8273739776 start ->
8273690624 end, margin +831819776 start / +831770624 end,
HEAD 32c1a8d8 snapshot, live ee07a9ba PUSH175, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE93-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged via TMPIMAGE92/ASSETS93),
`STATUS83-AUDIT.md` sibling snapshot-or-absent (ABSENT at start
snapshot, PRESENT at end snapshot this lane, 44946 B end;
DF/HEAD tokens in that file not re-asserted here beyond presence).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets94-snapshot.log`, rc0, scratch
`tmp/phase-assets94/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets94-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets94-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:08:49+02:00 start,
2026-12-12T05:08:54+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS93; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets94-snapshot.log`):
DF_FREE 8272089088

Arithmetic: 8272089088-8273739776=-1650688
Arithmetic: 8272089088-8273690624=-1601536
Arithmetic: 8272089088-8288169984=-16080896
Arithmetic: 8272089088-8288092160=-16003072
Arithmetic: 8272089088-8293601280=-21512192
Arithmetic: 8272089088-8260710400=11378688
Arithmetic: 8272089088-8302419968=-30330880
Arithmetic: 8272089088-8302047232=-29958144
Arithmetic: 8272089088-7441920000=830169088
Arithmetic: 8271847424-8272089088=-241664
Arithmetic: 8271847424-7441920000=829927424
Arithmetic: 8271847424-8273739776=-1892352
Arithmetic: 8271847424-8273690624=-1843200
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS94 now (start snapshot) | 8272089088 | — |
| ASSETS93 start baseline | 8273739776 | -1650688 |
| ASSETS93 end baseline | 8273690624 | -1601536 |
| ASSETS92 start baseline | 8288169984 | -16080896 |
| ASSETS92 end baseline | 8288092160 | -16003072 |
| ASSETS91 start baseline | 8293601280 | -21512192 |
| ASSETS91 end baseline | 8260710400 | +11378688 |
| ASSETS90 start baseline | 8302419968 | -30330880 |
| ASSETS90 end baseline | 8302047232 | -29958144 |
| Build gate | 7441920000 | +830169088 margin now |

Gate verdict: live free 8272089088 B ≥ 7441920000 B build gate — PASS,
margin +830169088 B. Vs ASSETS93 start 8273739776: -1650688 B
(margin +831819776 at its start); vs ASSETS93 end 8273690624:
-1601536 B (margin +831770624 at its end); vs ASSETS92 start
8288169984: -16080896 B (margin +846249984 at its start); vs ASSETS92
end 8288092160: -16003072 B (margin +846172160 at its end); vs ASSETS91
end 8260710400: +11378688 B (margin +818790400 at its end — intra-lane
dip, recovered partially by later snapshots).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8272089088 -> 8271847424 -241664 B, still PASS
margin +829927424 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-93 margin series declining down to ~819MB band noted —
margin declining series noted, single snapshots not growth evidence.
Margin ~831MB declining series noted in brief; this lane ~830MB start / ~830MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets94-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS93 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS93 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS93 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE93/STATUS83 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS93).

Live names at start snapshot (exact, `logs/phase-assets94-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS93/TMPIMAGE92. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets94-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS93 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE92,
now (2026-12-12T05:08+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE92/ASSETS93, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At ASSETS93 start 15.314/16.818/15.317h remaining;
at this lane start 15.297/16.801/15.300h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE93 sibling (this lane — absent at start+end):
`TMPIMAGE93-AUDIT.md` ABSENT at start+end snapshots this lane
(in-flight or not yet landed; snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE92.
`TMPIMAGE92-AUDIT.md` PRESENT at start+end snapshots (19809 B).
`TMPIMAGE91-AUDIT.md` PRESENT at start+end snapshots (19521 B).
`TMPIMAGE90-AUDIT.md` PRESENT at start+end snapshots (18328 B).

STATUS83 sibling (this lane — absent start, present end):
`STATUS83-AUDIT.md` ABSENT at start snapshot this lane.
`STATUS83-AUDIT.md` PRESENT at end snapshot this lane (44946 B, completed between snapshots; snapshot-or-absent).
`STATUS82-AUDIT.md` PRESENT at start+end snapshots (43752 B).
`STATUS81-AUDIT.md` PRESENT at start+end snapshots (43854 B).

`ASSETS93-AUDIT.md` PRESENT at start+end snapshots (19038 B, completed).
`ASSETS92-AUDIT.md` PRESENT at start+end snapshots (17905 B).
`PUSH176-AUDIT.md` ABSENT at start+end snapshots.
`PUSH175-AUDIT.md` PRESENT at start+end snapshots (4243 B).
`PUSH174-AUDIT.md` PRESENT at start+end snapshots (4040 B).
`HEALTH103-AUDIT.md` PRESENT at start+end snapshots (15524 B).
`HEALTH102-AUDIT.md` PRESENT at start+end snapshots (16443 B).
`RELEASE75-AUDIT.md` PRESENT at start+end snapshots (28144 B).
`RELEASE74-AUDIT.md` PRESENT at start+end snapshots (28087 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD 32c1a8d8 per ASSETS93 snapshot,
  live ee07a9ba PUSH175 — verified live: HEAD at
  af53e403713e7e749e434890088656a83caba748 at start+end snapshots
  (parent ee07a9ba token ee07a9ba, grandparent 32c1a8d8).
  ee07a9ba is the commit created by the PUSH175 lane
  (`PUSH175-AUDIT.md` PRESENT 4243 B: commit
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`, subject
  `work: push174 record, status81, release74, health101, assets88, tmpimage76`,
  parent `32c1a8d8a76c0588da8f17704df887df88386cb4`);
  HEAD af53e403 subject is `work: push175 record, status82, release76, health102, assets89, tmpimage77`.
- Recorded start snapshot (`logs/phase-assets94-snapshot.log`):
  HEAD_SHORT af53e40, token af53e403, token af53e40, HEAD_FULL
  `af53e403713e7e749e434890088656a83caba748`,
  parent
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token ee07a9ba, short ee07a9b),
  grandparent
  `32c1a8d8a76c0588da8f17704df887df88386cb4` (token 32c1a8d8, short 32c1a8d),
  subject
  `work: push175 record, status82, release76, health102, assets89, tmpimage77`.
  Parent subject
  `work: push174 record, status81, release74, health101, assets88, tmpimage76`.
- Recorded end snapshot (`logs/phase-assets94-snapshot-end.log`):
  HEAD_SHORT af53e40, token af53e403, token af53e40, HEAD_FULL
  `af53e403713e7e749e434890088656a83caba748`,
  parent
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token ee07a9ba),
  grandparent
  `32c1a8d8a76c0588da8f17704df887df88386cb4` (token 32c1a8d8),
  subject
  `work: push175 record, status82, release76, health102, assets89, tmpimage77`.
  HEAD stable between start and end snapshots (af53e403 -> af53e403):
  `PUSH175-AUDIT.md` PRESENT at both snapshots (4243 B),
  `PUSH176-AUDIT.md` ABSENT at both snapshots.
- HEAD actual: af53e40 at start snapshot and af53e40 at end snapshot —
  start full af53e403713e7e749e434890088656a83caba748 verified above;
  end full af53e403713e7e749e434890088656a83caba748 verified above;
  briefed token ee07a9ba verified live as HEAD parent / PUSH175-lane commit (PUSH175 commit at parent, PUSH175 record subject at HEAD);
  tokens af53e403713e7e749e434890088656a83caba748, af53e403, af53e40,
  ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a, ee07a9ba, ee07a9b,
  32c1a8d8a76c0588da8f17704df887df88386cb4, 32c1a8d8, 32c1a8d,
  43107844183c2db253e5dc80dbba13461bbedc7f, 43107844, 4310784,
  d658c63bb6397e1021b272e12fea61d62c19354b, d658c63b, d658c63,
  d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0 carried;
  `PUSH176-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH175-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH174-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE93-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS83-AUDIT.md` ABSENT at start snapshot;
  `STATUS83-AUDIT.md` PRESENT at end snapshot;
  `ASSETS93-AUDIT.md` PRESENT at start+end snapshots.
- PUSH176 may land note: `PUSH176-AUDIT.md` ABSENT at start+end;
  PUSH176 record commit not yet HEAD (PUSH176 may land note);
  PUSH175 record commit is HEAD (af53e403, PUSH175 audit PRESENT,
  parent ee07a9ba PUSH175-lane commit);
  A further bundle may advance HEAD beyond af53e403 (PUSH176 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (af53e403, ee07a9ba, 32c1a8d8, 43107844, d658c63b, d4e3dd06 + full forms).
  PUSH175 may land note carried for continuity (superseded, landed as HEAD af53e403 parent ee07a9ba).
  PUSH174 may land note carried for continuity (superseded, landed as grandparent 32c1a8d8).

## Harness / seed / cleanup

`scripts/test-assets94.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8272089088`, ASSETS93 start
8273739776 delta -1650688 + arithmetic 8272089088-8273739776=-1650688,
ASSETS93 end 8273690624 delta -1601536 + arithmetic 8272089088-8273690624=-1601536,
gate 7441920000 + margin 830169088 + arithmetic
8272089088-7441920000=830169088 + PASS, end DF 8271847424 delta
-241664 + arithmetic 8271847424-8272089088=-241664 + end margin
829927424 + arithmetic 8271847424-7441920000=829927424,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, af53e403713e7e749e434890088656a83caba748 full
HEAD token + af53e403 token + af53e40 token +
ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a full parent/PUSH175 token + ee07a9ba token + ee07a9b token +
32c1a8d8a76c0588da8f17704df887df88386cb4 full grandparent token + 32c1a8d8 token +
43107844183c2db253e5dc80dbba13461bbedc7f full token + 43107844 token,
PUSH176 may land note + PUSH175 may land note + PUSH174 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE93-AUDIT.md` ABSENT token,
`STATUS83-AUDIT.md` ABSENT token at start,
`STATUS83-AUDIT.md` PRESENT token at end,
`ASSETS93-AUDIT.md` PRESENT token,
`PUSH176-AUDIT.md` ABSENT token,
`PUSH175-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.314/16.818/15.317 + 15.297/16.801/15.300,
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

- Normal: PASS rc0 (`logs/phase-assets94-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets94/seed-audit.md`, df
  token flipped `DF_FREE 8272089088`->`DF_FREE 8272089089`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets94-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets94-harness-postclean.log`), seed FAIL
  (`logs/phase-assets94-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets94-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets94.py`,
`logs/phase-assets94-*.log`.
