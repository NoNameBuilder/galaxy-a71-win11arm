# ASSETS10 audit — disk + out/ assets snapshot #10 (report only)

Lane ASSETS10. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets10/` (removed at end, verified absent).
Logs: `logs/phase-assets10-*.log`. Harness: `scripts/test-assets10.py`.

Sources read: `ASSETS9-AUDIT.md` (DF 8933163008 margin +1491243008,
15 imgs, feeds symlink, HEAD 84870d99→0953a54 snapshot),
`TMPIMAGE7-AUDIT.md` (tmp census stale-0: `STALE_CANDIDATE_COUNT 0`,
`PHASE_DIRS_EXCL_OWN 28`, sibling snapshot PRESENT at this lane's
snapshot — see §3), `STATUS15-AUDIT.md` (disk 8928215040,
margin +1486295040, sibling snapshot PRESENT — see §3).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets10-snapshot.log`, rc0, scratch
`tmp/phase-assets10/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets10-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets10-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only.

## 1. Disk free — now vs ASSETS9/STATUS15; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets10-snapshot.log`):
DF_FREE 8556138496

Arithmetic: 8556138496-8933163008=-377024512
Arithmetic: 8556138496-8928215040=-372076544
Arithmetic: 8556138496-7441920000=1114218496
Arithmetic: 8554717184-8556138496=-1421312
Arithmetic: 8554717184-7441920000=1112797184

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS10 now (start snapshot) | 8556138496 | — |
| ASSETS9 baseline | 8933163008 | -377024512 |
| STATUS15 baseline | 8928215040 | -372076544 |
| Build gate | 7441920000 | +1114218496 margin now |

Gate verdict: live free 8556138496 B ≥ 7441920000 B build gate — PASS,
margin +1114218496 B. Vs ASSETS9 8933163008: -377024512 B; vs
STATUS15 8928215040: -372076544 B (volatile band, concurrent lanes;
no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets10-snapshot-end.log`): DF_FREE
8554717184 (start→end -1421312 B, still PASS margin +1112797184 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets10-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS9 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS9 (no hash this lane).
- End snapshot: still IMG_COUNT 15, same names, r09rev+boot12+
  boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS9 15,
as expected (15).

## 3. Feeds live + TMPIMAGE7/STATUS15 sibling snapshot-or-absent

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS9).

Live names at start snapshot (exact, `logs/phase-assets10-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS9/STATUS15. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets10-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS9 du 356787644 B: +0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

TMPIMAGE7 sibling (snapshot-or-absent, this lane):
`TMPIMAGE7-AUDIT.md` PRESENT at start+end snapshots (10299 B,
snapshot log DOC token). Its tmp census stale-0 carried token:
`STALE_CANDIDATE_COUNT 0` (stale-0, `PHASE_DIRS_EXCL_OWN 28`).
No tmp re-census and no deletion this lane (report only; TMPIMAGE7
owns that census, stale 0 there).

STATUS15 sibling (snapshot-or-absent, this lane):
`STATUS15-AUDIT.md` PRESENT at start+end snapshots (23515 B,
snapshot log DOC token). Its disk token carried: 8928215040
(margin +1486295040 vs gate at its snapshot). No STATUS15 re-census
this lane beyond listing/stat/readlink tokens above.

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH92 `f64ad2cf` (f64ad2cf token;
  full `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`).
- Recorded start snapshot (`logs/phase-assets10-snapshot.log`):
  HEAD_SHORT 240ce00, HEAD_FULL
  `240ce0004e26efe61e7883767b38ca3c11e7f55e`, subject
  `work: guide38 PIT gate in TEST-GUIDE, shafix45 census202, health24, assets9, push92 record`.
- PUSH93 may land note: PUSH93 may land during/after this lane and
  advance HEAD beyond f64ad2cf; a new commit in fact
  landed between brief and recorded snapshot
  (f64ad2cf -> 240ce00, the push93-record commit). Live HEAD is
  printed snapshot-only by the harness, not hard-asserted (volatile
  under concurrent push lanes). Token f64ad2cf carried above.

## Harness / seed / cleanup

`scripts/test-assets10.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8556138496`, ASSETS9
8933163008 delta -377024512 + arithmetic 8556138496-8933163008=-377024512,
STATUS15 8928215040 delta -372076544 + arithmetic
8556138496-8928215040=-372076544, gate 7441920000 + margin 1114218496 +
gate arithmetic 8556138496-7441920000=1114218496 + PASS, end DF
8554717184 delta -1421312 + arithmetic 8554717184-8556138496=-1421312 +
end margin 1112797184, mu du 356787644 delta-0 arithmetic
356787644-356787644=0, 1564672 size token, f64ad2cf HEAD token +
240ce00 snapshot HEAD token, 5b82dc20 audit token + boot12-fd12 full
sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names +
symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT +
boot12-fd12 PRESENT tokens, `TMPIMAGE7-AUDIT.md` PRESENT token +
STALE_CANDIDATE_COUNT 0 stale-0 token, `STATUS15-AUDIT.md` PRESENT token),
live checks (live img set ==
snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672
listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2). Live DF and live HEAD
printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not
hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets10-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets10/seed-audit.md`, df
  token flipped `DF_FREE 8556138496`->`DF_FREE 8556138497`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets10-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets10-harness-postclean.log`), seed FAIL
  (`logs/phase-assets10-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets10-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets10.py`,
`logs/phase-assets10-*.log`.
