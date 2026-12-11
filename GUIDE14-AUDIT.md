# GUIDE14 audit — r11rev row added to TEST-GUIDE assets table

Lane GUIDE14. Host-only docs edit. CAPS honored: NO EMULATION/QEMU, NO
builds, Python harness only (`nice -n 10`; one `nice sha256sum` of r11rev
img). Scratch only `tmp/phase-guide14/` (seed in tmp copy self-cleaned;
removed, verified absent). No git ops. Only edited file: `TEST-GUIDE.md`.
Logs: `logs/phase-guide14-*.log`.

Snapshot-or-absent at lane start (`logs/phase-guide14-live.log`):
`ASSETS2-AUDIT.md` ABSENT, `GUIDE14-AUDIT.md` ABSENT.

## Live verify — PASS, matches R11FD2 record (`logs/phase-guide14-live.log`)

One `nice -n 10 sha256sum out/Mu-a71-boot-r11rev.img` (rc0):

| Item | R11FD2 record | Live this lane | Verdict |
|---|---|---|---|
| img sha256 | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | match |
| img size | 1564672 B | 1564672 B (`stat`) | match |

No mismatch → edit proceeded (no STOP). Carried from `R11FD2-AUDIT.md`
(not re-derived this lane): FD sha
`001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e`,
86 descriptors (both methods), WLAN 1 Heap 2/0, B1-split gated.
`GUIDE13-AUDIT.md` recorded r11rev unlisted in `test-guide12.py`
(sole fail, extra `Mu-a71-boot-r11rev.img`) — superseded by this row.

## Edit — `TEST-GUIDE.md` ONLY, ONE row added

Inserted in `## Boot image assets` (after `out/Mu-a71-boot-r08rev.img`
row, before `out/a71-winpe.img` carrier row), same format as r08rev row
(full 64-char sha, oversize flag):

```
| `out/Mu-a71-boot-r11rev.img` | 1564672 B ⚠ oversize | `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b` | r11rev `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e` (embedded only) | B1-split R11-only gated-on-photo (V-R11only, NOT a fix) |
```

Oversize footnote unchanged: existing generic class sentence
(`oversize = larger than boot10 1533952 B proven-fit class; BOOT
partition size UNKNOWN (no real print-pit sample), margin uncomputable
— fit not claimed. Same-session print-pit at flash time decides.`)
already covers any row >1533952 B including this 1564672 B row.

## Legacy harnesses post-edit (NOT edited)

- `nice -n 10 python3 scripts/test-guide12.py`
  (`logs/phase-guide14-test-guide12.log`): **PASS rc0, 64/64**.
  No unlisted live img remains; no other unlisted imgs surfaced.

  ```
  RESULT PASS 64/64
  ```

- `nice -n 10 python3 scripts/test-guide13.py`
  (`logs/phase-guide14-test-guide13.log`): **PASS rc0, 15/15**.

  ```
  RESULT PASS 15/15
  ```

## New harness / seed / cleanup

`scripts/test-guide14.py` (stdlib): r11rev row exactly once, name/size/
oversize/sha-prefix+full in guide, FD token, B1-split R11-only
gated-on-photo label, live img size+sha vs guide and vs R11FD2 record,
oversize footnote tokens.

- Normal: PASS rc0, 15/15 (`logs/phase-guide14-harness.log`).
- Seed `--seed` (tmp guide `tmp/phase-guide14/seed-TEST-GUIDE.md`,
  r11rev sha prefix flipped `cacbb7ad→0acbb7ad`): FAIL rc1 required,
  11/15 (`logs/phase-guide14-seed.log`); production guide untouched.
- Post-cleanup rerun: PASS rc0, 15/15
  (`logs/phase-guide14-harness-postclean.log`).
- Scratch `tmp/phase-guide14/` removed, verified absent
  (`logs/phase-guide14-cleanup.log`: `SCRATCH_ABSENT_OK`), absent
  before and after post-cleanup rerun.

Deliverables only: `TEST-GUIDE.md` (edited), `GUIDE14-AUDIT.md`,
`scripts/test-guide14.py`, `logs/phase-guide14-*.log`.
