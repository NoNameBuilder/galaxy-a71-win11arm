# ASSETS5 audit — disk + clone/feed sizes snapshot (report only)

Lane ASSETS5. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets5/` (removed at end, verified absent).
Git read-only `rev-parse` in clones `/home/signalss/a71/UniXNU` and
`/home/signalss/a71/UniXNU-sweet` (recorded below). Logs:
`logs/phase-assets5-*.log`. Harness: `scripts/test-assets5.py`.

Sources read: `ASSETS4-AUDIT.md` (df baseline 8024834048 B
pre-sweet-clone, UniXNU 86142091 B, `out/feeds` absent then, 13 img
names, `Mu-a71-boot-r09rev.img ABSENT`), `TMPRM1-AUDIT.md` (disk
9429254144 B post-phase-image deletion), `FEEDRESTORE4-AUDIT.md`
(sweet clone + ONE fetch rc0, found feed dir `mu_basecore-89034cbb`),
`FEEDRESTORE5-AUDIT.md` sibling snapshot-or-absent (present at first
read this lane: verdict `STOP-NEGATIVE-FETCH-RC1`, fetch rc1).
Per lane spec a refetch may be in flight in a sibling lane, so feed
state below is a live snapshot only, not imported beyond the above,
and may change after this snapshot.

Method order: (1) python `os.listdir` names + `statvfs` snapshot +
read-only git `rev-parse` (`logs/phase-assets5-snapshot.log`, rc0),
(2) ONE `nice -n 10 timeout 60 du -sb` per clone dir
(`logs/phase-assets5-du.log`, rc0 both, timeout not hit). No recursive
python walk beyond depth-1 listdirs. No per-feed-subdir du: feed
subdir count is 9 (>3), so names only (see §2). No hashing this lane;
no `out/` sizes checked (names only, §3).

## 1. Disk free — now vs ASSETS4 and TMPRM1 baselines

Recorded primary token (snapshot `statvfs` on project root,
`logs/phase-assets5-snapshot.log`):
DF_FREE 7835652096

Arithmetic: 7835652096-8024834048=-189181952
Arithmetic: 7835652096-9429254144=-1593602048
Arithmetic (gate margin): 7835652096-7441920000=393732096

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS5 now (snapshot) | 7835652096 | — |
| ASSETS4 baseline | 8024834048 | -189181952 |
| TMPRM1 record | 9429254144 | -1593602048 |
| Build gate | 7441920000 | +393732096 margin now |

Gate verdict: live free 7835652096 B ≥ 7441920000 B build gate — PASS,
margin +393732096 B. Free fell 189181952 B since ASSETS4 record and
1593602048 B since TMPRM1 record (concurrent lanes / sweet clone /
feeds restored account for drift; no per-lane attribution claimed
beyond clone du sizes in §2). Same-script `statvfs` on
`/home/signalss/a71` read 7835643904 B (8192 B less — concurrent
writes between the two calls in the same snapshot script).

## 2. Clones — du sizes / HEADs / feed snapshot

- UniXNU dir `/home/signalss/a71/UniXNU` exists=True (snapshot).
- UNIXNU_DU_SB 769578600 — one run only:
  `769578600<TAB>/home/signalss/a71/UniXNU`, rc=0, timeout 60 not hit
  (`logs/phase-assets5-du.log`). Vs ASSETS4 86142091 B: +683436509 B
  (feeds were absent at ASSETS4, restored since per FEEDRESTORE4;
  snapshot-only attribution).
- Sweet dir `/home/signalss/a71/UniXNU-sweet` exists=True (snapshot).
- SWEET_DU_SB 403224 — one run only:
  `403224<TAB>/home/signalss/a71/UniXNU-sweet`, rc=0, timeout 60 not hit
  (`logs/phase-assets5-du.log`).
- HEAD short UniXNU (read-only `git -C /home/signalss/a71/UniXNU rev-parse --short HEAD`):
  `7b12379` rc0 (`logs/phase-assets5-snapshot.log`).
  HEAD full: `7b1237932be1c66c85b39ddb702e1473deb1cc3b` — matches
  ASSETS4/FEEDRESTORE recorded HEAD.
- HEAD short sweet (read-only `git -C /home/signalss/a71/UniXNU-sweet rev-parse --short HEAD`):
  `d3dd6fd` rc0 (`logs/phase-assets5-snapshot.log`).
  HEAD full: `d3dd6fdf9e889f08b2564d92f7fef5b5c913263e` — matches
  FEEDRESTORE4 recorded sweet HEAD.
- Feed snapshot (listdir names only, snapshot log): `out/feeds`
  exists=True, 9 subdirs (>3, so names only, no per-subdir du).
  Exact names:
  `['AvailabilityVersions-1c8ff76f', 'IOStorageFamily-ad2e13e0', 'UniXNU-sm8550-common-3394c251', 'corecrypto-2023-5ef10490', 'libdispatch-50d3508d', 'libplatform-08d11127', 'libpthread-67dc7894', 'mu_basecore-89034cbb', 'xnu-0b4b910d']`
  Found dir `mu_basecore-89034cbb` PRESENT; expected dir
  `mu_basecore-8f10084c` ABSENT in this snapshot (not in name list
  above). Snapshot-only: sibling refetch in flight may change
  `out/feeds` after this snapshot; no such state claimed here.

## 3. Img census — `out/*.img` names only vs ASSETS4 13

Live `out/` listdir: 25 entries, 13 `.img` names. Count 13 == ASSETS4
13 count. New names: none. Vanished names: none (name-set compare
only; no sizes, no hashing this lane).

Img names (sorted, snapshot):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`,
`Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`,
`Mu-a71-boot-r11rev.img`, `Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`,
`Mu-a71-boot10.img`, `Mu-a71-boot11.img`, `Mu-a71-boot12.img`,
`Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- Mu-a71-boot-r09rev.img ABSENT — absent live, confirms ASSETS4 STOP.

Census verdict: unchanged vs ASSETS4 — 13 names, none new, none
vanished, r09rev absent confirmed.

## Harness / seed / cleanup

`scripts/test-assets5.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found above `DF_FREE 7835652096`, baselines
`8024834048` and `9429254144`, deltas `-189181952` and `-1593602048`,
gate `7441920000`, UniXNU du token `769578600`, sweet du token
`403224`, HEAD shorts `7b12379`/`d3dd6fd` + fulls, each feed dir name,
expected-feed absent token, each img name, r09rev absent token), live
listdir img names == ASSETS4 13 (names only, no hashing, no du
re-run), r09rev absent live, live free gate assert (prints
`DF_FREE_LIVE`). Feed live state printed as snapshot-only
(`UNIXNU_FEED_LIVE`), not asserted equal to audit snapshot (sibling
refetch may change it after snapshot).

- Normal: PASS rc0 (`logs/phase-assets5-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets5/seed-audit.md`, df
  token flipped `7835652096`->`7835652097`, all occurrences in copy):
  FAIL rc1 expected (`logs/phase-assets5-seed.log`); seed copy
  self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-assets5-harness-postclean.log`),
  seed FAIL (`logs/phase-assets5-seed-postclean.log`), scratch absent
  verified (`logs/phase-assets5-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets5.py`,
`logs/phase-assets5-*.log`.
