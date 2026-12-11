# GUIDE13 audit — r08rev row added to TEST-GUIDE assets table

Lane GUIDE13. Host-only docs edit. CAPS honored: NO EMULATION/QEMU, NO
builds, Python harness only (`nice -n 10`; one `nice sha256sum` of r08rev
img). Scratch only `tmp/phase-guide13/` (seed in tmp copy self-cleaned;
removed, verified absent). No git ops. Only edited file: `TEST-GUIDE.md`.
Logs: `logs/phase-guide13-*.log`.

## Live verify — PASS, matches R08FD2 record (`logs/phase-guide13-live.log`)

One `nice -n 10 sha256sum out/Mu-a71-boot-r08rev.img` (rc0):

| Item | R08FD2 record | Live this lane | Verdict |
|---|---|---|---|
| img sha256 | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | match |
| img size | 1564672 B | 1564672 B (`stat`) | match |

No mismatch → edit proceeded (no STOP). Carried from `R08FD2-AUDIT.md`
(not re-derived this lane): FD sha
`676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3`,
counts 88/88, WLAN 0 Heap 2/0, B1-split gated. `R08DELTA-AUDIT.md` live
verify PASS agrees. `GUIDE12-AUDIT.md` recorded r08rev ABSENT then
(10/10 rows match, no row added) — superseded for r08rev by R08FD2 landing.

## Edit — `TEST-GUIDE.md` ONLY, ONE row added

Inserted in `## Boot image assets` (before `out/a71-winpe.img` carrier row),
same format as existing rows (full 64-char sha, oversize flag):

```
| `out/Mu-a71-boot-r08rev.img` | 1564672 B ⚠ oversize | `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb` | r08rev `676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3` (embedded only) | B1-split R08-only gated-on-photo (V-R08only, NOT a fix) |
```

Oversize footnote: existing wording is the generic class sentence
(`oversize = larger than boot10 1533952 B proven-fit class; BOOT
partition size UNKNOWN (no real print-pit sample), margin uncomputable
— fit not claimed. Same-session print-pit at flash time decides.`),
identical to `ASSETS-AUDIT.md` §4, with no enumerated img list. It
already covers any row >1533952 B including this 1564672 B row — no
footnote extension needed, footnote unchanged.

## Legacy harness — `test-guide12.py` post-edit rc1 (NOT edited)

`nice -n 10 python3 scripts/test-guide12.py`
(`logs/phase-guide13-test-guide12.log`): **FAIL rc1, 58/59**. All 11
guide rows pass (incl. new r08rev sha-prefix/full/size/oversize-flag).
Sole failure, verbatim:

```
FAIL no unlisted live img (missing-row candidate) :: extra=['Mu-a71-boot-r11rev.img']
```

Cause: `out/Mu-a71-boot-r11rev.img` landed live after GUIDE12 and is
not a guide row. Out of scope for GUIDE13 (r08rev row only); old
harness NOT edited per caps. PASS was expected absent that new img.

## New harness / seed / cleanup

`scripts/test-guide13.py` (stdlib): r08rev row exactly once, name/size/
oversize/sha-prefix+full in guide, FD token, B1-split R08-only
gated-on-photo label, live img size+sha vs guide and vs R08FD2 record,
oversize footnote tokens.

- Normal: PASS rc0, 15/15 (`logs/phase-guide13-harness.log`).
- Seed `--seed` (tmp guide `tmp/phase-guide13/seed-TEST-GUIDE.md`,
  r08rev sha prefix flipped `7518706f→0518706f`): FAIL rc1 required,
  11/15 (`logs/phase-guide13-seed.log`); production guide untouched.
- Post-cleanup rerun: PASS rc0, 15/15
  (`logs/phase-guide13-harness-postclean.log`).
- Scratch `tmp/phase-guide13/` removed, verified absent
  (`logs/phase-guide13-cleanup.log`: `SCRATCH_ABSENT_OK`), absent
  before and after post-cleanup rerun.

Deliverables only: `TEST-GUIDE.md` (edited), `GUIDE13-AUDIT.md`,
`scripts/test-guide13.py`, `logs/phase-guide13-*.log`.
