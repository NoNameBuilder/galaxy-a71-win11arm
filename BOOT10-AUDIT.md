# Boot10 verification + docs status — `Mu-a71-boot10.img` (FD10)

Lane BOOT10. Host-only: no device ops, no flashing, no adb/fastboot
writes, no git commit/push by this lane. Scratch only
`tmp/phase-boot10/` (removed at end of lane, see Logs).

## Result

| Item | Value |
|---|---|
| Artifact | `out/Mu-a71-boot10.img` |
| sha256 | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` |
| Size | 1533952 B |
| Harness | `scripts/test-boot10.py` **PASS** exit 0, 32/32 checks (`logs/phase-boot10-test.log`) |
| Harness `--seed` | **FAIL** exit 1, expected — header byte flip in tmp copy detected, production artifact untouched (`logs/phase-boot10-test-seed.log`) |
| Doc harnesses | `test-readme-status.py` + `test-testguide.py` (normal mode) **PASS** (`logs/phase-boot10-doc-test.log`) |

Method adapted from `scripts/test-pack9.py` (see `BOOTIMG9-AUDIT.md`);
`scripts/test-pack-bootimg.py` does not exist in this tree (checked at
lane start). Stdlib only.

## Verification table (FD10 artefact, parsed by harness)

| Check | Expected | Observed |
|---|---|---|
| boot10 sha256 | `ccc3478c…abc032` | match |
| Header magic / version / size | `ANDROID!` / 1 / 1648 | match |
| page_size | 2048 | 2048 |
| kernel_addr / ramdisk_addr / tags_addr | `0x10008000` / `0x11000000` / `0x10000100` | match |
| second / recovery_dtbo / os_version field | 0 / 0 / 0 | match |
| kernel_size | 1529267 = gzip 1141217 + DTB 388050 | 1529267 |
| gzip stream consumed (derived by decompressing to EOF) | 1141217 | 1141217; decompressed 3146192 B = BootShim 464 + FD 3145728 |
| DTB after gzip stream | magic `d00dfeed` at offset 1141217, 388050 B, byte-equal to live `a71.dtb` | match |
| BootShim prefix (first 464 B of plain) | byte-equal to live `/home/signalss/a71/uefi/BootShim/BootShim.bin`, sha256 `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` (embedded-sha fallback if live file absent) | match |
| FD inside (plain after BootShim prefix) | byte-equal to `out/SILICIUM_UEFI-windows10.fd`, sha256 `11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd` | match |
| Ramdisk | 5 B, byte-equal to source (`dummy`) | match |
| `DXE Heap\0` count in FD inside | 2 | 2 (SEC lookup string + descriptor) |
| `DXE Heap Upper` count in FD inside | 0 | 0 |

Note on counts: a third bare `DXE Heap` substring exists inside a
quoted failure message (`Failed to Locate "DXE Heap" Memory Region!`);
the asserted counts are the NUL-terminated descriptor/lookup form.

## Seed

`python3 scripts/test-boot10.py --seed` copies the image to
`tmp/phase-boot10/seed/`, flips the page_size LSB at header offset 36
(2048 → 2303), verifies the copy: `page_size == 2048` FAILs (plus
layout knock-on failures from the wrong page size), exit 1 as
expected. Production `out/Mu-a71-boot10.img` sha256 checked
before/after and unchanged.

## Device facts recorded (not re-tested by this lane)

Per `FD10-REPORT.md`: FD10 flashed via `heimdall flash --BOOT
out/Mu-a71-boot10.img` rc=0. FD9 hang cause proven — the
`a71pkg-memmap-fwregions` patch renamed `DXE Heap` → `DXE Heap Upper`
and the exact-name SEC lookup failed; FD10 renames it back. Phone
passes memory init / the DXE Heap line, then hangs at a DxeCore
ASSERT Length. `Gcd.c:2518` is the suspect line; the GCD cause is
under investigation, not proven beyond the assert text (separate GCD
lane). Docs therefore say do-not-flash `Mu-a71-boot10.img` expecting
a boot until a GCD fix lands.

Discrepancy noted: `FD10-REPORT.md` cites `logs/phase-flash10.log`,
which was not present in this tree at lane start (checked). This lane
made no device ops and did not recreate it; the rc=0 flash fact rests
on `FD10-REPORT.md`.

## Doc diffs (this lane, surgical)

- `README.md` — "Device test status" section only: heading + body
  replaced with FD9 proven cause (fwregions rename), FD10 fix flashed
  (sizes/shas), passes-memory-init-then-DxeCore-Length-assert result,
  GCD under investigation, do-not-flash boot10 until GCD fix,
  FD8-not-device-tested note kept, recovery pointer unchanged
  (force-reboot → Samsung Download Mode + stock boot reflash, see
  `TEST-GUIDE.md` troubleshooting).
- `TEST-GUIDE.md` — one troubleshooting row added after the DXE Heap
  row: "DxeCore assert / Length hang" — hold Volume Down + Power
  ~10 s to power off / force-reboot, do not repeatedly flash the same
  image, recover via Download Mode + exact-variant stock boot reflash.
- No other sections edited by this lane. Both files already carried
  uncommitted FD9-status edits from an earlier lane at lane start;
  this lane edited on top and committed nothing.

## Uncommitted confirmation (read-only)

`git status --short -- README.md TEST-GUIDE.md scripts/test-boot10.py BOOT10-AUDIT.md`
(post-lane output captured in `logs/phase-boot10-final.log`):

```
 M README.md
 M TEST-GUIDE.md
?? scripts/test-boot10.py
?? BOOT10-AUDIT.md
```

No git commit or push performed by this lane.

## Logs

- `logs/phase-boot10-test.log` — harness PASS (exit 0)
- `logs/phase-boot10-test-seed.log` — harness `--seed` FAIL expected (exit 1)
- `logs/phase-boot10-doc-test.log` — `test-readme-status.py` + `test-testguide.py` PASS (their `--seed` modes write outside this lane's scratch dir, so normal mode only)
- `logs/phase-boot10-final.log` — post-cleanup harness re-run, shas, git status, scratch check

Scratch `tmp/phase-boot10/` removed at end of lane (verified in final log).
