# ASSETS9 audit — disk + out/ assets snapshot #9 (report only)

Lane ASSETS9. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets9/` (removed at end, verified absent).
Logs: `logs/phase-assets9-*.log`. Harness: `scripts/test-assets9.py`.

Sources read: `ASSETS8-AUDIT.md` (DF 8948649984 margin +1506729984,
15 imgs, feeds 2 symlink, mu du 356787644), `TMPIMAGE6-AUDIT.md`
(tmp census stale-0: `STALE_CANDIDATE_COUNT 0`,
`PHASE_DIRS_EXCL_OWN 28`, sibling snapshot PRESENT at this lane's
snapshot — see §3), `STATUS13-AUDIT.md` (disk 8946335744,
margin +1504415744).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets9-snapshot.log`, rc0, scratch
`tmp/phase-assets9/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets9-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets9-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only.

## 1. Disk free — now vs ASSETS8/STATUS13; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets9-snapshot.log`):
DF_FREE 8933163008

Arithmetic: 8933163008-8948649984=-15486976
Arithmetic: 8933163008-8946335744=-13172736
Arithmetic: 8933163008-7441920000=1491243008
Arithmetic: 8932745216-8933163008=-417792
Arithmetic: 8932745216-7441920000=1490825216

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS9 now (start snapshot) | 8933163008 | — |
| ASSETS8 baseline | 8948649984 | -15486976 |
| STATUS13 baseline | 8946335744 | -13172736 |
| Build gate | 7441920000 | +1491243008 margin now |

Gate verdict: live free 8933163008 B ≥ 7441920000 B build gate — PASS,
margin +1491243008 B. Vs ASSETS8 8948649984: -15486976 B; vs
STATUS13 8946335744: -13172736 B (volatile band, concurrent lanes;
no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets9-snapshot-end.log`): DF_FREE
8932745216 (start→end -417792 B, still PASS margin +1490825216 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets9-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS8 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS8 (no hash this lane).
- End snapshot: still IMG_COUNT 15, same names, r09rev+boot12+
  boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS8 15,
as expected (15).

## 3. Feeds live + TMPIMAGE6 sibling snapshot-or-absent

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS8).

Live names at start snapshot (exact, `logs/phase-assets9-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS8/STATUS13. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets9-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS8 du 356787644 B: +0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

TMPIMAGE6 sibling (snapshot-or-absent, this lane): 
`TMPIMAGE6-AUDIT.md` PRESENT at start+end snapshots (10120 B,
snapshot log DOC token). Its tmp census stale-0 carried token:
`STALE_CANDIDATE_COUNT 0` (stale-0, `PHASE_DIRS_EXCL_OWN 28`).
No tmp re-census and no deletion this lane (report only; TMPIMAGE6
owns that census, stale 0 there).

## 4. Git HEAD (read-only)

- Lane-start briefed token: PUSH90 `84870d99` (84870d99 token;
  full at first informal check `84870d99ac404bcda847639cff7d57cdd74061c6`).
- Recorded start snapshot (`logs/phase-assets9-snapshot.log`):
  HEAD_SHORT 0953a54, HEAD_FULL
  `0953a546e20ed4baebbedf989f2e6b5441884bfb`, subject
  `0953a54 work: shafix43 safety1 census 200, health22, status13, push90 record`.
- PUSH91 may land note: PUSH91 may land during/after this lane and
  advance HEAD beyond 84870d99 / 0953a54; a new commit in fact
  landed between first check and recorded snapshot
  (84870d99 -> 0953a54, the push90-record commit). Live HEAD is
  printed snapshot-only by the harness, not hard-asserted (volatile
  under concurrent push lanes). Token 84870d99 carried above.

## Harness / seed / cleanup

`scripts/test-assets9.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8933163008`, ASSETS8
8948649984 delta -15486976 + arithmetic 8933163008-8948649984=-15486976,
STATUS13 8946335744 delta -13172736 + arithmetic
8933163008-8946335744=-13172736, gate 7441920000 + margin 1491243008 +
gate arithmetic 8933163008-7441920000=1491243008 + PASS, end DF
8932745216 delta -417792 + arithmetic 8932745216-8933163008=-417792 +
end margin 1490825216, mu du 356787644 delta-0 arithmetic
356787644-356787644=0, 1564672 size token, 84870d99 HEAD token +
0953a54 snapshot HEAD token, 5b82dc20 audit token + boot12-fd12 full
sha, r09rev full sha carried, IMG_COUNT 15, FEEDS_COUNT 2, feed names +
symlink readlink token, each img name, r09rev PRESENT + boot12 PRESENT +
boot12-fd12 PRESENT tokens, `TMPIMAGE6-AUDIT.md` PRESENT token +
STALE_CANDIDATE_COUNT 0 stale-0 token), live checks (live img set ==
snapshot-15, r09rev+boot12+boot12-fd12 stat sizes ==1564672
listdir+stat only, mu dir-not-link, 8f10084c symlink
readlink==mu_basecore-89034cbb, feeds count 2). Live DF and live HEAD
printed snapshot-only (`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not
hard-asserted vs snapshot (both volatile).

- Normal: PASS rc0 (`logs/phase-assets9-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets9/seed-audit.md`, df
  token flipped `DF_FREE 8933163008`->`DF_FREE 8933163009`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets9-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets9-harness-postclean.log`), seed FAIL
  (`logs/phase-assets9-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets9-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets9.py`,
`logs/phase-assets9-*.log`.
