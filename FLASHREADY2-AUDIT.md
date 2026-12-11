# FLASHREADY2 audit — re-verify FD2 bisect boot image integrity (pre-flash gate)

Lane FLASHREADY2. Host-only sha256/extract/compare in own scratch
`tmp/phase-flashready2/` (deleted at end, see Cleanup). NO heimdall
flash, NO device ops, NO `heimdall detect` in this lane, no git ops.
Sources read: `FLASHREADY-AUDIT.md` (img sha/size, heimdall path/version),
`BISECT-PROTOCOL.md` Stage 1 (same-session print-pit step below),
`BOOT12PACK-AUDIT.md` (extraction method: header v1, gzip kernel
payload decompresses to BootShim 464 B + FD, DTB after gzip).

Recorded-value sourcing note: `FLASHREADY-AUDIT.md` §2 gives the full
img sha/size and cites `BISECTREADY-AUDIT.md` for them; the full
recorded embedded-FD sha is in `BISECTREADY-AUDIT.md` (FD2 live-compare
row) and is used here as the recorded embedded sha, cross-checked live
against `out/SILICIUM_UEFI-windows2.fd` (present, so the live-compare
branch was taken, not the recorded-only fallback).

## Evidence

| Check | Expected (recorded) | Observed (live) | Result |
|---|---|---|---|
| Img sha256 (full) | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | match |
| Img size | 1517568 B | 1517568 B | match |
| Embedded FD sha256 | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` | match |
| Embedded FD size | 3145728 B | 3145728 B | match |
| Embedded FD == live `out/SILICIUM_UEFI-windows2.fd` | byte-equal | `cmp` rc 0; live sha `0c30ac8a…c82f`, 3145728 B | byte-equal yes |
| `DXE Heap\0` count in embedded FD | 2 | 2 | match |
| `DXE Heap Upper` count in embedded FD | 0 | 0 | match |
| heimdall path | `/usr/bin/heimdall` (FLASHREADY) | `shutil.which` = `/usr/bin/heimdall`, executable | match |
| `heimdall version` | `v2.2.2`, rc 0 | `v2.2.2`, rc 0 | match |

Extraction (BOOT12PACK method): Android header v1 (magic `ANDROID!`,
page_size 2048, header_version 1, header_size 1648, kernel_size
1513087 = gzip 1125037 + DTB 388050); gzip stream decompresses to EOF
(consumed 1125037 B, mtime 0), decompressed 3146192 B = BootShim 464 B
+ FD 3145728 B; trailing DTB magic `d00dfeed`, 388050 B. Embedded FD
written to `tmp/phase-flashready2/embedded.fd` for `cmp` against the
live windows2.fd, then deleted with the scratch dir.
Logs: `logs/phase-flashready2-inventory.log`,
`logs/phase-flashready2-extract.log`.

Heap-count note (token definition): the Heap 2/0 figures in
`BOOT12PACK-AUDIT.md` / `FLASHREADY-AUDIT.md` count the
null-terminated token `DXE Heap\0` (= 2) and `DXE Heap Upper` (= 0).
Raw plain-substring count of `DXE Heap` in the embedded FD is 3,
because the third occurrence is inside the quoted string
`Failed to Locate "DXE Heap" Memory Region!` (strings output in
`logs/phase-flashready2-extract.log` lists the three lines). The
harness asserts the `\0`-token definition (2/0) and records the plain
count (3) explicitly; this is the same definition as
`scripts/test-boot12pack.py`.

## heimdall / print-pit gate (not run here)

- This lane ran only `heimdall version` (read-only): binary
  `/usr/bin/heimdall`, output `v2.2.2`, rc 0. No `heimdall detect`,
  no `heimdall flash`, no device ops.
- `heimdall print-pit` was NOT attempted in this lane (no device).
  Per `BISECT-PROTOCOL.md` Stage 1 step 4, print-pit is a
  same-session step at flash time: in the same session as the flash,
  before flashing, capture `heimdall print-pit >
  tmp/phase-flash-pit.txt` and record the BOOT partition size line for
  the report. That step remains with the main agent at flash time and
  is restated here, not performed here.

## Harness / seed

`scripts/test-flashready2.py` (stdlib only): asserts heimdall path +
`version` rc0/`v2.2.2`, img full sha/size, header/gzip/DTB layout,
embedded FD size/sha, embedded == live windows2.fd byte-equal (when
present), Heap token counts above.

- Normal: PASS rc0, 29/29 (`logs/phase-flashready2-test.log`).
- Seed `--seed` (header_version byte flip at offset 40 in a
  `tmp/phase-flashready2/seed/` copy): FAIL rc1 expected — sha prefix
  flips `c4ff708b7f6a` → `0753ffe9d7a1`, sha + header_version asserts
  fail, production untouched (`logs/phase-flashready2-test-seed.log`).
- Post-cleanup: PASS rc0 29/29 (`logs/phase-flashready2-test-postclean.log`),
  seed-postclean FAIL rc1 expected
  (`logs/phase-flashready2-test-seed-postclean.log`), then scratch
  deleted again and final PASS rc0 (`logs/phase-flashready2-test-final.log`).

## Verdict

**FLASH-READY (host-side integrity gate).** Live
`out/Mu-a71-boot-bisect.img` full sha256 + size match the recorded
`c4ff708b…c5c82` / 1517568 B exactly (no mismatch, so no NEGATIVE
stop); embedded FD is 3145728 B, sha `0c30ac8a…c82f`, byte-equal
(`cmp` rc 0) to live `out/SILICIUM_UEFI-windows2.fd`; Heap
`DXE Heap\0` = 2, `DXE Heap Upper` = 0 (plain substring = 3 including
the quoted Failed… string, per note above); heimdall
`/usr/bin/heimdall` `v2.2.2` rc 0. Nothing flashed; print-pit and
detect remain same-session steps at flash time per `BISECT-PROTOCOL.md`
Stage 1. Target image not modified.

## Cleanup / logs

- `tmp/phase-flashready2/` deleted, verified absent (`ls` rc2).
  Post-cleanup harness PASS rc0 (see Harness/seed).
- Logs: `logs/phase-flashready2-inventory.log`,
  `logs/phase-flashready2-extract.log`,
  `logs/phase-flashready2-test.log`,
  `logs/phase-flashready2-test-seed.log`,
  `logs/phase-flashready2-test-postclean.log`,
  `logs/phase-flashready2-test-seed-postclean.log`,
  `logs/phase-flashready2-test-final.log`,
  `logs/phase-flashready2-cleanup.log`.
- Deliverables: this audit, `scripts/test-flashready2.py`,
  `logs/phase-flashready2-*.log`.
