# ASSETS11 audit — disk + out/ assets snapshot #11 (report only)

Lane ASSETS11. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets11/` (removed at end, verified absent).
Logs: `logs/phase-assets11-*.log`. Harness: `scripts/test-assets11.py`.

Sources read: `ASSETS10-AUDIT.md` (DF 8556138496 transient-dip era,
margin +1114218496, 15 imgs, feeds symlink),
`DISKGROWTH1-AUDIT.md` (probe1 8914292736 rebound +358154240,
transient verdict, residual vs ASSETS9 18870272),
`TMPIMAGE8-AUDIT.md` (sibling snapshot-or-absent: PRESENT this lane,
HOLD reclaim 1366644356 B, crossings 2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00, stale-0 — see §3),
`STATUS20-AUDIT.md` (sibling snapshot-or-absent: PRESENT this lane,
disk 8908914688 margin +1466994688 — see §3).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets11-snapshot.log`, rc0, scratch
`tmp/phase-assets11/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets11-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets11-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only.

## 1. Disk free — now vs ASSETS10/DISKGROWTH1/STATUS20; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets11-snapshot.log`):
DF_FREE 8904695808

Arithmetic: 8904695808-8556138496=348557312
Arithmetic: 8914292736-8556138496=358154240
Arithmetic: 8904695808-8914292736=-9596928
Arithmetic: 8904695808-8908914688=-4218880
Arithmetic: 8904695808-7441920000=1462775808
Arithmetic: 8907722752-8904695808=3026944
Arithmetic: 8907722752-7441920000=1465802752

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS11 now (start snapshot) | 8904695808 | — |
| ASSETS10 baseline (transient-dip era) | 8556138496 | +348557312 |
| DISKGROWTH1 probe1 baseline (rebound) | 8914292736 | -9596928 |
| STATUS20 baseline | 8908914688 | -4218880 |
| Build gate | 7441920000 | +1462775808 margin now |

Gate verdict: live free 8904695808 B ≥ 7441920000 B build gate — PASS,
margin +1462775808 B. Vs ASSETS10 8556138496: +348557312 B (the dip
DISKGROWTH1 classed transient: probe1 rebound arithmetic
8914292736-8556138496=358154240, residual only 18870272 B vs ASSETS9;
this lane sits -9596928 B vs probe1, inside that volatile band);
vs STATUS20 8908914688: -4218880 B (volatile band, concurrent lanes;
no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets11-snapshot-end.log`): DF_FREE
8907722752 (start→end +3026944 B, still PASS margin +1465802752 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets11-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS10 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS10 (no hash this lane).
- End snapshot: still IMG_COUNT 15, same names, r09rev+boot12+
  boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS10 15,
as expected (15).

## 3. Feeds live + TMPIMAGE8/STATUS20 sibling snapshot-or-absent

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS10).

Live names at start snapshot (exact, `logs/phase-assets11-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS10/STATUS20. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets11-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS10 du 356787644 B: +0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

TMPIMAGE8 sibling (snapshot-or-absent, this lane):
`TMPIMAGE8-AUDIT.md` PRESENT at start+end snapshots (13213 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings 2026-12-12T20:26:37+02:00 (fd10) /
2026-12-12T21:56:52+02:00 (drivers2) / 2026-12-12T20:26:51+02:00
(pack10), `STALE_CANDIDATE_COUNT 0` stale-0. No tmp re-census and
no deletion this lane (report only; TMPIMAGE8 owns that census).

STATUS20 sibling (snapshot-or-absent, this lane):
`STATUS20-AUDIT.md` PRESENT at start+end snapshots (27916 B,
snapshot log DOC token). Its disk token carried: 8908914688
(margin +1466994688 vs gate at its snapshot 2026-12-12T01:59:12+02:00).
No STATUS20 re-census this lane beyond listing/stat/readlink tokens above.

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH96 `c674b55f` (c674b55f token;
  short `c674b55`, full `c674b55fb20da3011b0b362d5526584d2ff22cdb`).
- Recorded start snapshot (`logs/phase-assets11-snapshot.log`):
  HEAD_SHORT 166e9b1, HEAD_FULL
  `166e9b1681b4465e3e829619feb18c0c58c8a820`, subject
  `work: status18, health28 clean, release15/16, diskgrowth1 transient, webpit1 16384 blocks, hangsynth18, push96 record`.
- PUSH97 may land note: PUSH97 may land during/after this lane and
  advance HEAD beyond c674b55; a new commit in fact
  landed between brief and recorded snapshot
  (c674b55f -> 166e9b1, the push96-record commit). Live HEAD is
  printed snapshot-only by the harness, not hard-asserted (volatile
  under concurrent push lanes). Token c674b55f carried above.

## Harness / seed / cleanup

`scripts/test-assets11.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8904695808`, ASSETS10
8556138496 delta +348557312 + arithmetic 8904695808-8556138496=348557312,
DISKGROWTH1 probe1 8914292736 delta -9596928 + arithmetic
8904695808-8914292736=-9596928 + rebound arithmetic
8914292736-8556138496=358154240, STATUS20 8908914688 delta -4218880 +
arithmetic 8904695808-8908914688=-4218880, gate 7441920000 + margin
1462775808 + gate arithmetic 8904695808-7441920000=1462775808 + PASS,
end DF 8907722752 delta +3026944 + arithmetic 8907722752-8904695808=3026944 +
end margin 1465802752, mu du 356787644 delta-0 arithmetic
356787644-356787644=0, 1564672 size token, c674b55f HEAD token +
166e9b1 snapshot HEAD token, 5b82dc20 audit token + boot12-fd12 full
sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names +
symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT +
boot12-fd12 PRESENT tokens, `TMPIMAGE8-AUDIT.md` PRESENT token +
1366644356 HOLD reclaim token + crossings, STALE_CANDIDATE_COUNT 0
stale-0 token, `STATUS20-AUDIT.md` PRESENT token + 8908914688 token),
live checks (live img set ==
snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672
listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2). Live DF and live HEAD
printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not
hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets11-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets11/seed-audit.md`, df
  token flipped `DF_FREE 8904695808`->`DF_FREE 8904695809`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets11-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets11-harness-postclean.log`), seed FAIL
  (`logs/phase-assets11-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets11-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets11.py`,
`logs/phase-assets11-*.log`.
