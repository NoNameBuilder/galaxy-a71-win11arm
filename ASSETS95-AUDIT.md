# ASSETS95 audit — disk + out/ assets snapshot #95 (report only)

Lane ASSETS95. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets95/` (removed at end, verified absent).
Logs: `logs/phase-assets95-*.log`. Harness: `scripts/test-assets95.py`.

Sources read: `ASSETS94-AUDIT.md` (DF 8272089088 start ->
8271847424 end, margin +830169088 start / +829927424 end,
HEAD af53e403713e7e749e434890088656a83caba748 PUSH176 briefed,
15 imgs, feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE93-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 19754 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged via TMPIMAGE93),
`STATUS83-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 45084 B;
DF/HEAD tokens in that file not re-asserted here beyond presence).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets95-snapshot.log`, rc0, scratch
`tmp/phase-assets95/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets95-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets95-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T05:10:02+02:00 start,
2026-12-12T05:10:06+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS94; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets95-snapshot.log`):
DF_FREE 8267870208

Arithmetic: 8267870208-8272089088=-4218880
Arithmetic: 8267870208-8271847424=-3977216
Arithmetic: 8267870208-8273739776=-5869568
Arithmetic: 8267870208-8273690624=-5820416
Arithmetic: 8267870208-8288169984=-20299776
Arithmetic: 8267870208-8288092160=-20221952
Arithmetic: 8267870208-8293601280=-25731072
Arithmetic: 8267870208-8260710400=7159808
Arithmetic: 8267870208-7441920000=825950208
Arithmetic: 8267149312-8267870208=-720896
Arithmetic: 8267149312-7441920000=825229312
Arithmetic: 8267149312-8272089088=-4939776
Arithmetic: 8267149312-8271847424=-4698112
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS95 now (start snapshot) | 8267870208 | — |
| ASSETS94 start baseline | 8272089088 | -4218880 |
| ASSETS94 end baseline | 8271847424 | -3977216 |
| ASSETS93 start baseline | 8273739776 | -5869568 |
| ASSETS93 end baseline | 8273690624 | -5820416 |
| ASSETS92 start baseline | 8288169984 | -20299776 |
| ASSETS92 end baseline | 8288092160 | -20221952 |
| ASSETS91 start baseline | 8293601280 | -25731072 |
| ASSETS91 end baseline | 8260710400 | +7159808 |
| Build gate | 7441920000 | +825950208 margin now |

Gate verdict: live free 8267870208 B ≥ 7441920000 B build gate — PASS,
margin +825950208 B. Vs ASSETS94 start 8272089088: -4218880 B
(margin +830169088 at its start); vs ASSETS94 end 8271847424:
-3977216 B (margin +829927424 at its end); vs ASSETS93 start
8273739776: -5869568 B (margin +831819776 at its start); vs ASSETS93
end 8273690624: -5820416 B (margin +831770624 at its end); vs ASSETS92 start
8288169984: -20299776 B (margin +846249984 at its start); vs ASSETS92
end 8288092160: -20221952 B (margin +846172160 at its end); vs ASSETS91
end 8260710400: +7159808 B (margin +818790400 at its end — intra-lane
dip, recovered partially by later snapshots).
Older margins carried: ASSETS83 end +910086144,
ASSETS84 end +898416640, ASSETS85 end +889061376,
ASSETS86 end +882741248, ASSETS87 end +874446848, ASSETS88 end +874188800,
ASSETS89 end +867733504, ASSETS90 end +860127232, ASSETS91 end +818790400,
ASSETS92 end +846172160, ASSETS93 end +831770624, ASSETS94 end +829927424.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8267870208 -> 8267149312 -720896 B, still PASS
margin +825229312 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-94 margin series declining down to ~819MB band noted —
margin declining series noted, single snapshots not growth evidence.
Margin ~829MB declining series noted in brief carried from ASSETS94;
this lane ~826MB start / ~825MB end, watch gate.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets95-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS94 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS94 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS94 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE93/STATUS83 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS94).

Live names at start snapshot (exact, `logs/phase-assets95-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS94/TMPIMAGE93. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets95-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS94 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE93,
now (2026-12-12T05:10+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE93/ASSETS94, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE93 probe 15.298/16.802/15.302h remaining;
at ASSETS94 start 15.297/16.801/15.300h remaining;
at this lane start 15.276/16.780/15.280h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE93 sibling (this lane — present at start+end):
`TMPIMAGE93-AUDIT.md` PRESENT at start+end snapshots this lane
(19754 B; was ABSENT at ASSETS94 start+end, snapshot-or-absent).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE93.
`TMPIMAGE92-AUDIT.md` PRESENT at start+end snapshots (19809 B).
`TMPIMAGE91-AUDIT.md` PRESENT at start+end snapshots (19521 B).
`TMPIMAGE90-AUDIT.md` PRESENT at start+end snapshots (18328 B).

STATUS83 sibling (this lane — present at start+end):
`STATUS83-AUDIT.md` PRESENT at start+end snapshots this lane (45084 B; was ABSENT at ASSETS94 start / PRESENT at ASSETS94 end, snapshot-or-absent).
`STATUS82-AUDIT.md` PRESENT at start+end snapshots (43752 B).
`STATUS81-AUDIT.md` PRESENT at start+end snapshots (43854 B).

`ASSETS94-AUDIT.md` PRESENT at start+end snapshots (16253 B, completed).
`ASSETS93-AUDIT.md` PRESENT at start+end snapshots (19038 B).
`ASSETS92-AUDIT.md` PRESENT at start+end snapshots (17905 B).
`PUSH177-AUDIT.md` ABSENT at start+end snapshots.
`PUSH176-AUDIT.md` PRESENT at start+end snapshots (4086 B).
`PUSH175-AUDIT.md` PRESENT at start+end snapshots (4243 B).
`PUSH174-AUDIT.md` PRESENT at start+end snapshots (4040 B).
`HEALTH105-AUDIT.md` PRESENT at start+end snapshots (16369 B).
`HEALTH104-AUDIT.md` PRESENT at start+end snapshots (16768 B).
`HEALTH103-AUDIT.md` PRESENT at start+end snapshots (15524 B).
`RELEASE77-AUDIT.md` PRESENT at start+end snapshots (29643 B start, 29675 B end, grew between snapshots).
`RELEASE76-AUDIT.md` PRESENT at start+end snapshots (28114 B).
`RELEASE75-AUDIT.md` PRESENT at start+end snapshots (28144 B).
`RELEASE74-AUDIT.md` PRESENT at start+end snapshots (28087 B).

## 4. Git HEAD (read-only)

- Lane-start briefed tokens: HEAD af53e403 per ASSETS94 snapshot —
  verified live: HEAD at
  af53e403713e7e749e434890088656a83caba748 at start+end snapshots
  (parent ee07a9ba token ee07a9ba, grandparent 32c1a8d8).
  ee07a9ba is the commit created by the PUSH175 lane
  (`PUSH175-AUDIT.md` PRESENT 4243 B: commit
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`, subject
  `work: push174 record, status81, release74, health101, assets88, tmpimage76`,
  parent `32c1a8d8a76c0588da8f17704df887df88386cb4`);
  HEAD af53e403 subject is `work: push175 record, status82, release76, health102, assets89, tmpimage77`.
- Recorded start snapshot (`logs/phase-assets95-snapshot.log`):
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
- Recorded end snapshot (`logs/phase-assets95-snapshot-end.log`):
  HEAD_SHORT af53e40, token af53e403, token af53e40, HEAD_FULL
  `af53e403713e7e749e434890088656a83caba748`,
  parent
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (token ee07a9ba),
  grandparent
  `32c1a8d8a76c0588da8f17704df887df88386cb4` (token 32c1a8d8),
  subject
  `work: push175 record, status82, release76, health102, assets89, tmpimage77`.
  HEAD stable between start and end snapshots (af53e403 -> af53e403):
  `PUSH176-AUDIT.md` PRESENT at both snapshots (4086 B),
  `PUSH177-AUDIT.md` ABSENT at both snapshots.
- HEAD actual: af53e40 at start snapshot and af53e40 at end snapshot —
  start full af53e403713e7e749e434890088656a83caba748 verified above;
  end full af53e403713e7e749e434890088656a83caba748 verified above;
  briefed token af53e403 verified live as HEAD / PUSH176-lane commit (PUSH175 record subject at HEAD);
  tokens af53e403713e7e749e434890088656a83caba748, af53e403, af53e40,
  ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a, ee07a9ba, ee07a9b,
  32c1a8d8a76c0588da8f17704df887df88386cb4, 32c1a8d8, 32c1a8d,
  43107844183c2db253e5dc80dbba13461bbedc7f, 43107844, 4310784,
  d658c63bb6397e1021b272e12fea61d62c19354b, d658c63b, d658c63,
  d4e3dd061f59b11c9003feb315d0917d55b0ca76, d4e3dd06, d4e3dd0 carried;
  `PUSH177-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH176-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH175-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH174-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE93-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS83-AUDIT.md` PRESENT at start+end snapshots;
  `ASSETS94-AUDIT.md` PRESENT at start+end snapshots.
- PUSH177 may land note: `PUSH177-AUDIT.md` ABSENT at start+end;
  PUSH177 record commit not yet HEAD (PUSH177 may land note);
  PUSH176 record commit not yet HEAD (af53e403 still HEAD, PUSH176 audit PRESENT,
  parent ee07a9ba PUSH175-lane commit);
  A further bundle may advance HEAD beyond af53e403 (PUSH177 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (af53e403, ee07a9ba, 32c1a8d8, 43107844, d658c63b, d4e3dd06 + full forms).
  PUSH176 may land note carried for continuity (audit PRESENT, commit not yet HEAD).
  PUSH175 may land note carried for continuity (superseded, landed as HEAD af53e403 parent ee07a9ba).

## Harness / seed / cleanup

`scripts/test-assets95.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8267870208`, ASSETS94 start
8272089088 delta -4218880 + arithmetic 8267870208-8272089088=-4218880,
ASSETS94 end 8271847424 delta -3977216 + arithmetic 8267870208-8271847424=-3977216,
gate 7441920000 + margin 825950208 + arithmetic
8267870208-7441920000=825950208 + PASS, end DF 8267149312 delta
-720896 + arithmetic 8267149312-8267870208=-720896 + end margin
825229312 + arithmetic 8267149312-7441920000=825229312,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, af53e403713e7e749e434890088656a83caba748 full
HEAD token + af53e403 token + af53e40 token +
ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a full parent/PUSH175 token + ee07a9ba token + ee07a9b token +
32c1a8d8a76c0588da8f17704df887df88386cb4 full grandparent token + 32c1a8d8 token +
43107844183c2db253e5dc80dbba13461bbedc7f full token + 43107844 token,
PUSH177 may land note + PUSH176 may land note + PUSH175 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE93-AUDIT.md` PRESENT token,
`STATUS83-AUDIT.md` PRESENT token,
`ASSETS94-AUDIT.md` PRESENT token,
`PUSH177-AUDIT.md` ABSENT token,
`PUSH176-AUDIT.md` PRESENT token,
`PUSH175-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.298/16.802/15.302 + 15.297/16.801/15.300 + 15.276/16.780/15.280,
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

- Normal: PASS rc0 (`logs/phase-assets95-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets95/seed-audit.md`, df
  token flipped `DF_FREE 8267870208`->`DF_FREE 8267870209`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets95-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets95-harness-postclean.log`), seed FAIL
  (`logs/phase-assets95-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets95-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets95.py`,
`logs/phase-assets95-*.log`.
