# GUIDE40-AUDIT — WEBPIT3 APPLICABLE-4096 verdict folded into TEST-GUIDE.md

Lane GUIDE40. Minimal apply only: NO emulation/QEMU, NO builds, NO
heimdall execution. Python harness only (`nice -n 10`, ≤60 s).
Only edited doc: `TEST-GUIDE.md`.

## Anchor (exact-match python replace, `logs/phase-guide40-insert.log`)

Before (`TEST-GUIDE.md:527-530`, GUIDE39 both-factor block):

```text
Web PIT (WEBPIT1/WEBPIT2): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).
`FACTOR-CONFLICT` (no pick): 16384×512=8388608 B vs 16384×4096=67108864 B — 512 B Samsung S-LK pit_format.h vs 4096 B DeviceType8 samloader-rs; heimdall/samsung docs state no factor.
All listed thresholds (1488896/1517568/1533952/1542144/1564672) size-GO under BOTH factors — size-GO only, not flash-GO.
Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.
```

After (exact-match replace, 4 lines at `TEST-GUIDE.md:527-530`;
line 530 unchanged verbatim, so `git diff --stat`: 3 insertions /
3 deletions):

```text
Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks (wrong-device SM-A716 excluded).
`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.
BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.
Flash gate STOP pending same-session device print-pit: `heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump.
```

Source: `WEBPIT3-AUDIT.md` (`APPLICABLE-4096`: samloader-rs
type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B
Exynos lk3rd context not SM7150; heimdall libpit no block-size
field; BOOT 16384×4096=67108864 B, rejected 512B=8388608 B;
thresholds GO both; flash STOP pending device dump),
`GUIDE39-AUDIT.md` (anchor block above). No other lines edited.

## Harness results (post-edit, verbatim rc)

- `scripts/test-guide39.py` → **rc1 FAIL (stale both-factor
  tokens, expected)**: 7 failures / 16 checks
  (`FACTOR-CONFLICT`, `16384×512=8388608`, `512 B Samsung S-LK
  pit_format.h`, `4096 B DeviceType8 samloader-rs`,
  `heimdall/samsung docs state no factor`, `size-GO under BOTH
  factors`, web-pit order) (`logs/phase-guide40-guide39.log`).
  NOT edited here.
- `scripts/test-guide38.py` → rc0 PASS, 18 checks
  (`logs/phase-guide40-guide38.log`).
- `scripts/test-webpit3.py` → rc0 PASS, 27 checks
  (`logs/phase-guide40-webpit3.log`).
- `scripts/test-safety1.py` → **rc1 FAIL (stale census,
  expected)**: `total=204` vs expected 205, TEST-GUIDE.md 86 vs
  87 token lines, 7 failures / 43 checks
  (`logs/phase-guide40-safety1.log`). NOT edited here — SHAFIX
  follow-up needed to refresh census (204 / TEST-GUIDE 86).
- `scripts/test-guide40.py` (new) → rc0 PASS, 22 checks
  (`logs/phase-guide40-guide40.log`): tokens `67108864`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, rejected `8388608`,
  type8 UFS sourced, flash-STOP print-pit token,
  order anchor(526) < web-pit(527) < flash-stop(530),
  `FACTOR-CONFLICT` absent from folded block.
- `scripts/test-guide40.py --seed` → rc1 FAIL expected
  (`logs/phase-guide40-seed.log`): tmp copy flips
  `APPLICABLE-4096` → `APPLICABLE-512`, 1 token failure,
  production doc untouched.
- Post-cleanup reruns: `logs/phase-guide40-harness-postclean.log`
  (rc0), `logs/phase-guide40-seed-postclean.log` (rc1 expected).

## Cleanup

Scratch only `tmp/phase-guide40/`, self-cleaned by harness every
exit; verified absent in `logs/phase-guide40-cleanup.log`.
Deliverables only: `TEST-GUIDE.md` (edited), this audit,
`scripts/test-guide40.py`, `logs/phase-guide40-*.log`.
