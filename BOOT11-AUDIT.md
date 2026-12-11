# Boot11 pack + verify — `Mu-a71-boot11.img` (FD11)

Lane BOOT11. Host-only pack/verify, no device ops, no flash, no git
ops. Scratch only `tmp/phase-boot11/` (deleted at end, see Cleanup).

## Pack

```bash
python3 scripts/pack-bootimg.py \
  --fd out/SILICIUM_UEFI-windows11.fd \
  --out out/Mu-a71-boot11.img \
  --work-dir tmp/phase-boot11/work
# rc=0, log: logs/phase-boot11-pack.log (pack-bootimg: OK)
```

| Input | Path | sha256 | Size |
|---|---|---|---|
| FD | `out/SILICIUM_UEFI-windows11.fd` | `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` | 3145728 B |
| BootShim | `/home/signalss/a71/uefi/BootShim/BootShim.bin` (prebuilt) | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` | 464 B |
| DTB | `/home/signalss/a71/uefi/Resources/DTBs/a71.dtb` | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` | 388050 B |
| ramdisk | `/home/signalss/a71/uefi/Resources/ramdisk` | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` | 5 B |
| mkbootimg | `/home/signalss/a71/uefi/Resources/Scripts/mkbootimg.py` | `55037fd1a6d6cd861add76c2083d5d4321373bf714acae3f6a40deb004c27d47` | — |

Pack geometry: combined (BootShim+FD) 3146192 B, gzip 1171173 B
(mtime=0), kernel gzip+DTB 1559223 B. FD11 per `FD11IASL-AUDIT.md`:
3145728 B, sha above, DWC3 in FV, DSDT merged8.

## Verify (`scripts/test-boot11.py`, stdlib, adapted from `test-boot10.py`)

| Check | Expected | Observed |
|---|---|---|
| Artifact `out/Mu-a71-boot11.img` sha256 / size | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` / 1564672 B | match |
| Header magic / version / header_size | `ANDROID!` / 1 / 1648 | match |
| page_size | 2048 | 2048 |
| kernel_addr / ramdisk_addr / tags_addr | `0x10008000` / `0x11000000` / `0x10000100` | match |
| second / recovery_dtbo / os_version | 0 / 0 / 0 | match |
| kernel_size | 1559223 = gzip 1171173 + DTB 388050 | 1559223 |
| gzip blob | decompresses to EOF, consumed 1171173 B, mtime 0; decompressed 3146192 B = BootShim 464 + FD 3145728 | match |
| BootShim prefix (first 464 B of plain) | byte-equal to live `BootShim.bin`, sha `33465060…ce4bfd` (embedded fallback if absent) | match |
| FD inside (plain after BootShim) | byte-equal to `out/SILICIUM_UEFI-windows11.fd`, sha `5989059b…50da1` (embedded fallback) | match |
| DTB after gzip | magic `d00dfeed` at offset 1171173, 388050 B, byte-equal to live `a71.dtb` | match |
| Ramdisk | 5 B, byte-equal to source | match |
| `DXE Heap\0` / `DXE Heap Upper` in FD inside | 2 / 0 | 2 / 0 |

Harness: PASS rc0, 32/32 (`logs/phase-boot11-test.log`).
Seed `--seed` (page_size LSB flip at header offset 36 in tmp copy):
FAIL rc1 as expected, production artifact untouched
(`logs/phase-boot11-test-seed.log`).

## Boot10 vs boot11 delta

| Item | boot10 (FD10) | boot11 (FD11) | Delta |
|---|---|---|---|
| Artifact size | 1533952 B | 1564672 B | +30720 B |
| Artifact sha256 | `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | differs |
| gzip size | 1141217 B | 1171173 B | +29956 B |
| kernel_size | 1529267 B | 1559223 B | +29956 B |
| FD size / DTB size | 3145728 / 388050 B | 3145728 / 388050 B | unchanged |

## FLASH-GATE

**Artifact ready only — do not flash as a fix.** FD11 was built
without heap2 (`patches/memmap-heap2-fix.patch` absent at pack time,
rechecked absent in cleanup log); same GCD assert expected on device.
Heap2 pending GCD lane. Host-only lane: nothing flashed.

## Cleanup / logs

- `tmp/phase-boot11/` (incl. pack work dir + seed copy) deleted;
  verified absent. Post-cleanup harness PASS rc0
  (`logs/phase-boot11-test-postclean.log`,
  `logs/phase-boot11-test-final.log`), seed FAIL rc1 expected
  (`logs/phase-boot11-test-seed-postclean.log`).
- Logs: `logs/phase-boot11-pack.log`, `logs/phase-boot11-test.log`,
  `logs/phase-boot11-test-seed.log`,
  `logs/phase-boot11-test-postclean.log`,
  `logs/phase-boot11-test-seed-postclean.log`,
  `logs/phase-boot11-test-final.log`,
  `logs/phase-boot11-cleanup.log`.
- Deliverables: `out/Mu-a71-boot11.img`, this audit,
  `scripts/test-boot11.py`, `logs/phase-boot11-*.log`.
