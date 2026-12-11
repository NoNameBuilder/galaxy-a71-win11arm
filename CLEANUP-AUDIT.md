# CLEANUP-AUDIT — phase-cleanup lane

Host-only. No device ops. No commit/push. Sibling lanes untouched.

## Sizes before / after

Start: 2026-12-11T18:29:13Z (epoch 1797013753.0)

| Measure | Before | After (cleanup run) |
|---|---|---|
| `tmp/` total, `du -sb` bytes | 4126682843 | 4068623442 |
| `tmp/` total, sum of file sizes (walk, test method) | 4126837138 | 4068623442 |
| `tmp/` `du -sh` | 2.7G | see log post-inventory |
| `git status --short` lines | 81 | 77 (post-restore, before this audit + harness were added) |
| `git ls-files --deleted` | 4 | 0 |

Bytes freed by deletions in this lane: **67407978** (dirs 0 + stockxbl intermediates 67407978).
Net `tmp/` walk delta during run: -58213696. Difference (+9194282) is sibling-lane
scratch written between the before/after snapshots (phase-gcd, phase-fd10fv,
phase-muperfect2, phase-ukebuild appeared/grew during the run). Not caused by this lane.

## Before inventory (`du -sb tmp/*`, sorted desc, at start)

| Bytes | Name | Age at start (min) |
|---:|---|---:|
| 2688254090 | phase-prodimg | 42.7 |
| 929689528 | phase-fd10 | 3.1 |
| 430722241 | phase-drivers2 | 83.8 |
| 71603001 | stockxbl | 6.0 |
| 6232587 | phase-pack10 | 2.4 |
| 117808 | phase-ipa | 46.4 |
| 63199 | phase-wimstage | 42.8 |
| 389 | phase-flash-pit.txt | 19.1 |
| 0 | phase-usb-sdc | 124.3 |
| 0 | phase-touch | 39.0 |
| 0 | phase-spkamp | 18.2 |
| 0 | phase-gpio | 122.1 |
| 0 | phase-cleanup | 0.0 |
| 0 | err.txt | 19.3 |

## Deleted scratch dirs

Threshold: mtime older than 90 min at lane start, allowlist only, never sibling-active.

| Dir | Walk bytes freed | Age at start (min) |
|---|---:|---:|
| tmp/phase-gpio | 0 | 122.1 |
| tmp/phase-usb-sdc | 0 | 124.3 |
| **Total dirs** | **0** | |

### stockxbl intermediates deleted (kept `tmp/stockxbl/xbl.elf` and dir)

| Path | Bytes freed |
|---|---:|
| tmp/stockxbl/BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5 | 64655472 |
| tmp/stockxbl/x/ (xbl.elf.lz4) | 2752506 |
| **Total stockxbl** | **67407978** |

`tmp/stockxbl/xbl.elf` kept: 4194304 bytes, exists after. `_FirmwareInfo_Samfw.com.txt` (719 B) untouched.

## Skipped, with reason

Allowlist, present but too new (age at start < 90 min):

| Dir | Walk bytes | Age (min) | Reason |
|---|---:|---:|---|
| phase-prodimg | 2688254090 | 42.7 | too-new |
| phase-fd10 | 929689528 | 3.1 | too-new |
| phase-drivers2 | 430722241 | 83.8 | too-new |
| phase-pack10 | 6232587 | 2.4 | too-new |
| phase-ipa | 117808 | 46.4 | too-new |
| phase-wimstage | 63199 | 42.8 | too-new |
| phase-touch | 0 | 39.0 | too-new |
| phase-spkamp | 0 | 18.2 | too-new |

Allowlist, absent: `phase-bisect`, `phase-pack`, `phase-pack9`.

Sibling-active set, never deleted: `phase-gcd`, `phase-secphit`, `phase-muperfect2`,
`phase-fd10fv`, `phase-boot10`, `phase-camp`, `phase-ukebuild`, `phase-cleanup`.
(phase-secphit, phase-boot10, phase-camp were not present at eval time.)

Other `tmp/phase-*`: no other dirs. File `tmp/phase-flash-pit.txt` skipped (not a dir, 19.1 min).

Never-delete set untouched: `tmp/stockxbl/` dir, `tmp/reference/`, `out/`, `config/`,
`acpi/`, `patches/`, `scripts/`, `logs/` (except restoring tracked files and adding
this lane's own deliverables).

## Restored tracked files (verify)

Restored with `git checkout HEAD -- <path>` for each path from live
`git ls-files --deleted` at start. Verified: exists, `git status --short -- <path>`
empty, working-tree blob (`git hash-object`) == HEAD blob (`git rev-parse HEAD:<path>`).

| Path | HEAD blob | Work blob | Byte-identical |
|---|---|---|---|
| acpi/PWRBTN-AUDIT.md | 841b2e67809a55e5de92ccddc66c733e88f619b5 | 841b2e67809a55e5de92ccddc66c733e88f619b5 | yes |
| acpi/a71.dsl | d1983cf94be2c7d94eb9e7a69584efb895115b09 | d1983cf94be2c7d94eb9e7a69584efb895115b09 | yes |
| patches/moorea-a71-subsys.patch | 5e641ecea110e84872eeb2f1f2919ac8b0a7ebdd | 5e641ecea110e84872eeb2f1f2919ac8b0a7ebdd | yes |
| patches/pwrbtn-complete.patch | 1772cdf11f193d04ff735113be2f0e1519b97d48 | 1772cdf11f193d04ff735113be2f0e1519b97d48 | yes |

Restored count: 4. `git ls-files --deleted` after restore: empty.

## Git status summary

- Before: 81 lines (5 modified, 4 deleted, 72 untracked).
- After restore: 77 lines (5 modified, 0 deleted, 72 untracked). Final recount
  including this lane's 2 new deliverables and any concurrent sibling files is in
  `logs/phase-cleanup-20261211.log`.
- Modified/untracked files of other lanes were not touched.
- No commit, no push.

## Harness

`scripts/test-cleanup.py` (stdlib only): asserts deleted-tracked==0,
`out/SILICIUM_UEFI-windows10.fd` sha256 == 11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd,
`out/Mu-a71-boot10.img` sha256 == ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032,
`tmp/stockxbl/xbl.elf` exists, tmp total (walk) < 4126837138 (embedded before-bytes).

- Normal run: PASS (exit 0).
- Seed run: `CLEANUP_TEST_ROOT=tmp/phase-cleanup/seed-root python3 scripts/test-cleanup.py`
  with seed `out/` copies intact but `tmp/stockxbl/xbl.elf` missing: FAIL (exit 1),
  only the xbl.elf check fails. Seed scratch deleted with `tmp/phase-cleanup/` at end.

## Deliverables

- `CLEANUP-AUDIT.md` (this file)
- `scripts/test-cleanup.py`
- `logs/phase-cleanup-20261211.log`
- `tmp/phase-cleanup/` deleted at end of lane.
