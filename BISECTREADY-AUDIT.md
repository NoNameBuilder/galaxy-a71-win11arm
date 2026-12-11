# BISECTREADY audit — FD2 bisect boot image integrity (lane BISECTREADY)

Host-only verify, NO flash, no device ops, no git ops. Scratch only
`tmp/phase-bisectready/` (deleted at end, see Cleanup). Bisect order
per `FDMEMMAP-AUDIT.md`: FD2/boot-bisect first. Sources read:
`FDMEMMAP-AUDIT.md`, `FD2-REPORT.md`, `BISECT-AUDIT.md`,
`scripts/test-bisect-pack.py`, `BOOT11-AUDIT.md` (verify pattern).

## Artifact table (live recomputed)

| Artifact / input | Path | Size | sha256 |
|---|---|---|---|
| Boot image (target) | `out/Mu-a71-boot-bisect.img` | 1517568 B | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |
| FD2 (live compare) | `out/SILICIUM_UEFI-windows2.fd` | 3145728 B | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` |
| BootShim (live) | `/home/signalss/a71/uefi/BootShim/BootShim.bin` | 464 B | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` |
| DTB (live) | `/home/signalss/a71/uefi/Resources/DTBs/a71.dtb` | 388050 B | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` |
| ramdisk (live) | `/home/signalss/a71/uefi/Resources/ramdisk` | 5 B | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` |

Present: yes. Whole-file sha == expected `c4ff708b…` (full above,
`BISECT-AUDIT.md` / `FDMEMMAP-AUDIT.md` history), size 1517568 B.
`windows2.fd` present, sha == `FD2-REPORT.md` artifact sha.

| Check | Expected | Observed |
|---|---|---|
| Header | `ANDROID!`, v1, header_size 1648, page_size 2048 | match |
| Addrs | kernel `0x10008000`, ramdisk `0x11000000`, tags `0x10000100` | match |
| second / recovery_dtbo / os_version | 0 / 0 / 0 | match |
| kernel_size | 1513087 = gzip 1125037 + DTB 388050 | 1513087 |
| gzip | mtime 0, decompresses to EOF, consumed 1125037 B | match |
| Decompressed | 3146192 B = BootShim 464 + FD 3145728 | match |
| BootShim prefix | sha `33465060…ce4bfd`, byte-equal live | match |
| DTB after gzip | magic `d00dfeed` at 1125037, 388050 B, byte-equal live + sha | match |
| ramdisk | 5 B, sha + byte-equal live | match |
| File layout | header page + kernel pages + ramdisk page = 1517568 B | match |

## FD-inside prove

Gzip plain[464:] (3145728 B) sha =
`0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f`,
byte-equal to live `out/SILICIUM_UEFI-windows2.fd` (same sha/size
above). Contents = FD2 (`FD2-REPORT.md`: `windows-acpi` →
`moorea-fixed-acpi` only, no memmap patch).

## Heap strings (FD inside, raw count)

| Token | Count |
|---|---|
| `DXE Heap\0` | 2 |
| `DXE Heap Upper` | 0 |
| `DXE Heap` (all) | 3 |

Recorded fact: FD2 predates `memmap-fwregions` rename (FD3+) and
`memmap-heap-fix` rename-back (FD10). 2/0 = pristine pre-fix naming
(SEC lookup literal + descriptor), consistent with
`FDMEMMAP-AUDIT.md` FD2 row (heap0=2 upper=0, 71 desc, pristine heap).

## DSDT (extracted from FD inside)

Method: FV_IMAGE FFS (LZMA GUIDED) → FVMAIN → AcpiTables FFS RAW
sections. Present: yes, FD2-era merged DSDT.

| Table | Size | sha256 |
|---|---|---|
| DSDT | 11250 B | `10b8f8f5c6ffa6466dcc3da9c814fb17e7796a54969b201006d3bdd87b49648b` |
| SSDT | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` |
| APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT | 724/348/276/64/156/1921/414 B | see harness log |
| CSRT / MCFG | absent / absent | moorea-fixed, FD2 stack |

DSDT size+sha match `FD2-REPORT.md` merged candidate (11250 B,
`10b8f8f5…`).

## Harness / seed

`scripts/test-bisectready.py` (stdlib, adapted from
`test-boot11.py`/`test-bisect-pack.py`, embedded-sha fallback for
BootShim/DTB/ramdisk/FD2 when live files absent; live byte-compare
when present): PASS rc0, 41/41 (`logs/phase-bisectready-test.log`).

Seed `--seed` (header_version byte flip at offset 40 in
`tmp/phase-bisectready/seed/` copy): FAIL rc1 expected, header +
whole-sha asserts fail, production untouched
(`logs/phase-bisectready-test-seed.log`,
post-clean `logs/phase-bisectready-test-seed-postclean.log`).

## Verdict

**FLASH-READY (integrity PASS, contents = FD2).** Boot image sha,
header v1/page2048, gzip/DTB/ramdisk layout, BootShim prefix, FD2
inside byte-compare, heap strings 2/0, and DSDT 11250 B all match
FD2-era expectations. No NOT-READY reasons host-side.

Explicit: flashing is a main-agent + user step only, not this lane.
Nothing flashed here. Host-only proof: no claim FD2 boots on device
(`FDMEMMAP-AUDIT.md` order 1: test first on device by main agent/user).

## Cleanup / logs

- `tmp/phase-bisectready/` deleted, verified absent. Post-cleanup
  harness PASS rc0 (`logs/phase-bisectready-test-postclean.log`,
  `logs/phase-bisectready-test-final.log` after final seed-clean).
- Logs: `logs/phase-bisectready-inventory.log`,
  `logs/phase-bisectready-test.log`,
  `logs/phase-bisectready-test-seed.log`,
  `logs/phase-bisectready-test-postclean.log`,
  `logs/phase-bisectready-test-seed-postclean.log`,
  `logs/phase-bisectready-test-final.log`,
  `logs/phase-bisectready-cleanup.log`.
- Deliverables: this audit, `scripts/test-bisectready.py`,
  `logs/phase-bisectready-*.log`. Target image not rebuilt/modified.
