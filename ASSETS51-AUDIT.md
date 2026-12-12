# ASSETS51 audit — disk + out/ assets snapshot #51 (report only)

Lane ASSETS51. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets51/` (removed at end, verified absent).
Logs: `logs/phase-assets51-*.log`. Harness: `scripts/test-assets51.py`.

Sources read: `ASSETS50-AUDIT.md` (DF 8995160064 start / 8991375360 end,
margin +1553240064 start / +1549455360 end,
HEAD d49afff7 at its end snapshot, PUSH137 end, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE42-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane; HOLD crossings TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS49-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 43518 B start / 43547 B end; HEAD d49afff7
at its freeze, live DF 8980123648 margin +1538203648 at
2026-12-12T03:32:54+02:00).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets51-snapshot.log`, rc0, scratch
`tmp/phase-assets51/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets51-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets51-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:34:07+02:00 start,
2026-12-12T03:35:03+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS50; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets51-snapshot.log`):
DF_FREE 8976658432

Arithmetic: 8976658432-8995160064=-18501632
Arithmetic: 8976658432-8991375360=-14716928
Arithmetic: 8976658432-8992010240=-15351808
Arithmetic: 8976658432-8991600640=-14942208
Arithmetic: 8976658432-8990584832=-13926400
Arithmetic: 8976658432-8990281728=-13623296
Arithmetic: 8976658432-8995553280=-18894848
Arithmetic: 8976658432-8994402304=-17743872
Arithmetic: 8976658432-8989331456=-12673024
Arithmetic: 8976658432-8993738752=-17080320
Arithmetic: 8976658432-8996335616=-19677184
Arithmetic: 8976658432-8980123648=-3465216
Arithmetic: 8976658432-8961613824=15044608
Arithmetic: 8976658432-7441920000=1534738432
Arithmetic: 8969986048-8976658432=-6672384
Arithmetic: 8969986048-8995160064=-25174016
Arithmetic: 8969986048-8991375360=-21389312
Arithmetic: 8969986048-8992010240=-22024192
Arithmetic: 8969986048-8980123648=-10137600
Arithmetic: 8969986048-7441920000=1528066048
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS51 now (start snapshot) | 8976658432 | — |
| ASSETS50 start baseline | 8995160064 | -18501632 |
| ASSETS50 end baseline | 8991375360 | -14716928 |
| ASSETS49 start baseline | 8992010240 | -15351808 |
| ASSETS49 end baseline | 8991600640 | -14942208 |
| ASSETS48 start baseline | 8990584832 | -13926400 |
| ASSETS48 end baseline | 8990281728 | -13623296 |
| TMPIMAGE41 probe baseline | 8995553280 | -18894848 |
| TMPIMAGE40 probe baseline | 8994402304 | -17743872 |
| TMPIMAGE39 probe baseline | 8989331456 | -12673024 |
| TMPIMAGE38 probe baseline | 8993738752 | -17080320 |
| TMPIMAGE37 probe baseline | 8996335616 | -19677184 |
| STATUS49 live baseline | 8980123648 | -3465216 |
| ASSETS47 end baseline | 8961613824 | +15044608 |
| Build gate | 7441920000 | +1534738432 margin now |

Gate verdict: live free 8976658432 B ≥ 7441920000 B build gate — PASS,
margin +1534738432 B. Vs ASSETS50 start 8995160064: -18501632 B
(margin +1553240064 at its start); vs ASSETS50 end 8991375360:
-14716928 B (margin +1549455360 at its end); vs ASSETS49 start
8992010240: -15351808 B (margin +1550090240 at its start); vs
TMPIMAGE41 probe 8995553280: -18894848 B (margin +1553633280 at its
probe); vs TMPIMAGE39 probe 8989331456: -12673024 B (margin +1547411456
at its probe); vs TMPIMAGE38 probe 8993738752: -17080320 B (margin
+1551818752 at its probe); vs ASSETS48 start 8990584832: -13926400 B
(margin +1548664832 at its start); vs ASSETS48 end 8990281728:
-13623296 B (margin +1548361728 at its end); vs STATUS49 live 8980123648: -3465216 B
(margin +1538203648 at its snapshot); vs ASSETS47 end 8961613824:
+15044608 B (margin +1519693824 at its end).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8976658432 -> 8969986048 -6672384 B, still PASS
margin +1528066048 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip 8999919616->8961613824 then
recovery by TMPIMAGE38 probe 8993738752 / ASSETS48 snapshots; this lane
snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets51-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS50 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS50 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS50 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE42/STATUS49 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS50).

Live names at start snapshot (exact, `logs/phase-assets51-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS50/STATUS49. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets51-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS50 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE41,
now (2026-12-12T03:34+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE41/ASSETS50, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE38 probe those were 17.040/18.544/17.044h remaining;
at ASSETS48 lane they were 17.012/18.516/17.016h remaining;
at TMPIMAGE39 probe 17.006/18.511/17.010h remaining;
at ASSETS49 lane start 16.982/18.486/16.986h remaining;
at ASSETS50 lane start 16.940/18.444/16.944h remaining (TMPIMAGE41
probe drivers2 18.445);
at this lane start 16.875/18.379/16.879h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE42 sibling (this lane — absent at recorded snapshots):
`TMPIMAGE42-AUDIT.md` ABSENT at start snapshot and
`TMPIMAGE42-AUDIT.md` ABSENT at end snapshot.
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0.

TMPIMAGE41 sibling:
`TMPIMAGE41-AUDIT.md` PRESENT at start+end snapshots (18238 B).
Tokens from TMPIMAGE41: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8995553280 margin +1553633280 at
2026-12-12T03:30:11+02:00.

TMPIMAGE40 sibling:
`TMPIMAGE40-AUDIT.md` PRESENT at start+end snapshots (18058 B).

STATUS49 sibling (this lane — present at recorded snapshots):
`STATUS49-AUDIT.md` PRESENT at start snapshot (43518 B) and
`STATUS49-AUDIT.md` PRESENT at end snapshot (43547 B).
Tokens from STATUS49: live DF 8980123648 margin +1538203648,
HEAD d49afff7 at its freeze (carried below).

STATUS48 sibling:
`STATUS48-AUDIT.md` PRESENT at start+end snapshots (42987 B).
Tokens from STATUS48: HEAD c7a74b76 at its freeze (carried below).

`ASSETS50-AUDIT.md` PRESENT at start+end snapshots (19813 B).
`ASSETS49-AUDIT.md` PRESENT at start+end snapshots (17697 B).
`ASSETS48-AUDIT.md` PRESENT at start+end snapshots (16291 B).
`ASSETS47-AUDIT.md` PRESENT at start+end snapshots (15474 B).
`STATUS47-AUDIT.md` PRESENT at start+end snapshots (44673 B).
`STATUS46-AUDIT.md` PRESENT at start+end snapshots (40355 B).
`STATUS45-AUDIT.md` PRESENT at start+end snapshots (39727 B).
`PUSH138-AUDIT.md` ABSENT at start+end snapshots.
`PUSH137-AUDIT.md` PRESENT at start+end snapshots (3762 B).
`PUSH136-AUDIT.md` PRESENT at start+end snapshots (4045 B).
`PUSH135-AUDIT.md` PRESENT at start+end snapshots (3890 B).
`PUSH134-AUDIT.md` PRESENT at start+end snapshots (3953 B).
`PUSH133-AUDIT.md` PRESENT at start+end snapshots (4020 B).
`PUSH132-AUDIT.md` PRESENT at start+end snapshots (3724 B).
`PUSH131-AUDIT.md` PRESENT at start+end snapshots (3711 B).
`PUSH130-AUDIT.md` PRESENT at start+end snapshots (3963 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS50 recorded HEAD d49afff7 at its end
  snapshot (token d49afff7, full
  d49afff77607e5071d812178de04157ae1e52f20); live
  snapshot briefed as PUSH138 may land.
- Recorded start snapshot (`logs/phase-assets51-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT d49afff, token d49afff,
  HEAD_FULL
  `d49afff77607e5071d812178de04157ae1e52f20` (token d49afff7),
  parent
  `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` (token c7a74b76),
  grandparent
  `21f52228c47fe68576884334584304d372cc4968` (token 21f52228),
  subject
  `work: push136 record, status47, health66 clean, devsess5 spec-current, pitgate3 stop, hangsynth41`.
  Attribution verified via log subject: subject contains
  `push136 record`, so d49afff7 is the push136-record commit;
  parent c7a74b76 subject is
  `work: push135 record, release37, health65 clean, assets45, tmpimage35/37`
  (token c7a74b76), so the briefed d49afff7 attribution is
  verified as HEAD (push136 record, PUSH137 lane end per STATUS49),
  unchanged vs ASSETS50 end snapshot (d49afff7 token as found;
  d49afff token actual). Verified d49afff7… prefix matches brief.
- Recorded end snapshot (`logs/phase-assets51-snapshot-end.log`):
  HEAD_SHORT d49afff, token d49afff, HEAD_FULL
  `d49afff77607e5071d812178de04157ae1e52f20` (token d49afff7),
  parent
  `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` (token c7a74b76),
  grandparent
  `21f52228c47fe68576884334584304d372cc4968` (token 21f52228),
  subject
  `work: push136 record, status47, health66 clean, devsess5 spec-current, pitgate3 stop, hangsynth41`.
  HEAD unchanged during lane (d49afff start -> d49afff end):
  no new commit landed between start and end snapshots.
- HEAD actual: d49afff at start snapshot and d49afff at end snapshot —
  verified d49afff77607e5071d812178de04157ae1e52f20 full above at start
  and d49afff77607e5071d812178de04157ae1e52f20 full above at end;
  `PUSH138-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH137-AUDIT.md` PRESENT at start snapshot and
  `PUSH137-AUDIT.md` PRESENT at end snapshot;
  `PUSH136-AUDIT.md` PRESENT at snapshots and in HEAD d49afff7;
  `PUSH135-AUDIT.md` PRESENT at snapshots and in parent c7a74b76;
  `PUSH134-AUDIT.md` PRESENT at snapshots and in grandparent 21f52228;
  `PUSH133-AUDIT.md` PRESENT at snapshots;
  `TMPIMAGE42-AUDIT.md` ABSENT at start+end snapshots and
  `STATUS49-AUDIT.md` PRESENT at start snapshot /
  `STATUS49-AUDIT.md` PRESENT at end snapshot.
- PUSH138 may land note: no commit landed during this lane
  (HEAD d49afff at start+end snapshots, parent c7a74b76); PUSH138 may
  land note — a PUSH138 bundle may land during/after this lane and
  advance HEAD beyond d49afff. Live HEAD is printed snapshot-only
  by the harness, not hard-asserted (volatile under concurrent
  push lanes). Tokens carried above (d49afff7, c7a74b76, 21f52228 +
  full forms, d49afff + full form).
  PUSH137 may land note + PUSH136 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets51.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8976658432`, ASSETS50 start
8995160064 delta -18501632 + arithmetic 8976658432-8995160064=-18501632,
ASSETS50 end 8991375360 delta -14716928 + arithmetic
8976658432-8991375360=-14716928,
ASSETS49 start 8992010240 delta -15351808 + arithmetic
8976658432-8992010240=-15351808,
ASSETS49 end 8991600640 delta -14942208 + arithmetic
8976658432-8991600640=-14942208,
ASSETS48 start 8990584832 delta -13926400 + arithmetic
8976658432-8990584832=-13926400,
ASSETS48 end 8990281728 delta -13623296 + arithmetic
8976658432-8990281728=-13623296,
TMPIMAGE41 probe 8995553280 delta -18894848 + arithmetic
8976658432-8995553280=-18894848 + margin 1553633280,
TMPIMAGE40 probe 8994402304 delta -17743872 + arithmetic
8976658432-8994402304=-17743872 + margin 1552482304,
TMPIMAGE39 probe 8989331456 delta -12673024 + arithmetic
8976658432-8989331456=-12673024 + margin 1547411456,
TMPIMAGE38 probe 8993738752 delta -17080320 + arithmetic
8976658432-8993738752=-17080320 + margin 1551818752,
TMPIMAGE37 probe 8996335616 delta -19677184 + arithmetic
8976658432-8996335616=-19677184 + margin 1554415616,
STATUS49 live 8980123648 delta -3465216 + arithmetic
8976658432-8980123648=-3465216 + margin 1538203648,
ASSETS47 end 8961613824 delta +15044608 + arithmetic
8976658432-8961613824=15044608,
gate 7441920000 + margin 1534738432 + arithmetic
8976658432-7441920000=1534738432 + PASS, end DF 8969986048 delta
-6672384 + arithmetic 8969986048-8976658432=-6672384 + end margin
1528066048 + arithmetic 8969986048-7441920000=1528066048,
end vs ASSETS50 start arithmetic 8969986048-8995160064=-25174016,
end vs ASSETS50 end arithmetic 8969986048-8991375360=-21389312,
end vs ASSETS49 start arithmetic 8969986048-8992010240=-22024192,
end vs STATUS49 arithmetic 8969986048-8980123648=-10137600,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, d49afff77607e5071d812178de04157ae1e52f20 full
HEAD token + d49afff7 token + d49afff token +
c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d full parent token +
c7a74b76 token + 21f52228 token +
21f52228c47fe68576884334584304d372cc4968 full grandparent token +
PUSH138 may land note + PUSH137 may land note + PUSH136 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE42-AUDIT.md` ABSENT token,
`TMPIMAGE41-AUDIT.md` PRESENT token,
`TMPIMAGE40-AUDIT.md` PRESENT token,
`STATUS49-AUDIT.md` PRESENT at start token,
`STATUS49-AUDIT.md` PRESENT at end token,
`STATUS48-AUDIT.md` PRESENT token,
`STATUS47-AUDIT.md` PRESENT token,
`STATUS46-AUDIT.md` PRESENT token,
`STATUS45-AUDIT.md` PRESENT token,
`ASSETS50-AUDIT.md` PRESENT token,
`ASSETS49-AUDIT.md` PRESENT token,
`ASSETS48-AUDIT.md` PRESENT token,
`ASSETS47-AUDIT.md` PRESENT token,
`PUSH138-AUDIT.md` ABSENT token,
`PUSH137-AUDIT.md` PRESENT token,
`PUSH136-AUDIT.md` PRESENT token,
`PUSH135-AUDIT.md` PRESENT token,
`PUSH134-AUDIT.md` PRESENT token,
`PUSH133-AUDIT.md` PRESENT token,
`PUSH132-AUDIT.md` PRESENT token,
`PUSH131-AUDIT.md` PRESENT token,
`PUSH130-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.040/18.544/17.044 +
17.012/18.516/17.016 + 17.006/18.511/17.010 + 16.982/18.486/16.986 +
16.940/18.444/16.944 + 18.445 + 16.875/18.379/16.879,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE42/STATUS49/
PUSH138 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets51-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets51/seed-audit.md`, df
  token flipped `DF_FREE 8976658432`->`DF_FREE 8976658433`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets51-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets51-harness-postclean.log`), seed FAIL
  (`logs/phase-assets51-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets51-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets51.py`,
`logs/phase-assets51-*.log`.
