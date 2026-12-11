# Boot12 pack + verify — `Mu-a71-boot12.img` (rebuilt windows11.fd)

Lane BOOT12PACK. Host-only pack+verify, no flash/device ops, no git ops.
Scratch only `tmp/phase-boot12pack/` (deleted at end, see Cleanup);
`tmp/stockxbl/` untouched. Sources: `FD11BUILD2-AUDIT.md` (new FD),
`BOOT11-AUDIT.md` (pack method), `scripts/test-boot11.py` (harness patterns),
`FLASHREADY-AUDIT.md` + `BISECT-PROTOCOL.md` (flash gate, not run here).

## Pack (BOOT11 method verbatim)

Method source: `BOOT11-AUDIT.md` lines 8–14:

```bash
python3 scripts/pack-bootimg.py \
  --fd out/SILICIUM_UEFI-windows11.fd \
  --out out/Mu-a71-boot11.img \
  --work-dir tmp/phase-boot11/work
# rc=0, log: logs/phase-boot11-pack.log (pack-bootimg: OK)
```

Reused verbatim except output/work-dir names (`scripts/pack-bootimg.py`
lines 6–12 method, 179–195 gzip `mtime=0` + `mkbootimg --header_version 1`
unchanged):

```bash
python3 scripts/pack-bootimg.py \
  --fd out/SILICIUM_UEFI-windows11.fd \
  --out out/Mu-a71-boot12.img \
  --work-dir tmp/phase-boot12pack/work
# rc=0, log: logs/phase-boot12pack-pack.log (pack-bootimg: OK)
```

| Input | Path | sha256 | Size |
|---|---|---|---|
| FD (new) | `out/SILICIUM_UEFI-windows11.fd` | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` | 3145728 B |
| BootShim | `/home/signalss/a71/uefi/BootShim/BootShim.bin` (prebuilt) | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` | 464 B |
| DTB | `/home/signalss/a71/uefi/Resources/DTBs/a71.dtb` | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` | 388050 B |
| ramdisk | `/home/signalss/a71/uefi/Resources/ramdisk` | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` | 5 B |
| mkbootimg | `/home/signalss/a71/uefi/Resources/Scripts/mkbootimg.py` | `55037fd1a6d6cd861add76c2083d5d4321373bf714acae3f6a40deb004c27d47` | — |

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot12.img` | **1564672 B** | **`81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`** |

Pack geometry: combined (BootShim+FD) 3146192 B, gzip 1170907 B
(mtime=0), kernel gzip+DTB 1558957 B. Per `FD11BUILD2-AUDIT.md`:
3145728 B, sha above, DSDT.aml 16357 B sha `76b4f20f…68b`, heap 2/0.

## Verify (`scripts/test-boot12pack.py`, stdlib, adapted from `test-boot11.py`; log `logs/phase-boot12pack-compare.log`)

| Check | Expected | Observed |
|---|---|---|
| Artifact `out/Mu-a71-boot12.img` sha256 / size | `81fbd008…982e3e5` / 1564672 B | match |
| Header magic / version / header_size | `ANDROID!` / 1 / 1648 | match |
| page_size | 2048 | 2048 |
| kernel_addr / ramdisk_addr / tags_addr | `0x10008000` / `0x11000000` / `0x10000100` | match |
| second / recovery_dtbo / os_version | 0 / 0 / 0 | match |
| name / cmdline / extra_cmdline | all zero (512 B cmdline etc.) | match, == boot11 |
| kernel_size | 1558957 = gzip 1170907 + DTB 388050 | 1558957 |
| gzip blob | decompresses to EOF, consumed 1170907 B, mtime 0; decompressed 3146192 B = BootShim 464 + FD 3145728 | match |
| BootShim prefix (first 464 B of plain) | byte-equal to live `BootShim.bin`, sha `33465060…ce4bfd` | match |
| FD inside (plain after BootShim) | **byte-equal to `out/SILICIUM_UEFI-windows11.fd`** | match |
| FD sha inside | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` | match |
| DTB after gzip | magic `d00dfeed` at offset 1170907, 388050 B, byte-equal to live `a71.dtb` | match |
| Ramdisk | 5 B (`dummy`), byte-equal to source | match |
| `DXE Heap\0` / `DXE Heap Upper` in FD inside | 2 / 0 | 2 / 0 |

Harness: PASS rc0, 33/33 (`logs/phase-boot12pack-test.log`).
Seed `--seed` (one byte flip at offset 7048 in the gzip kernel payload /
embedded-FD region of a tmp copy): FAIL rc1 as expected — boot12 sha,
gzip EOF, embedded-FD byte-equal, FD12 sha, and heap asserts fail;
production artifact untouched (`logs/phase-boot12pack-test-seed.log`).
Seed copy self-cleans its `tmp/phase-boot12pack/seed/` dir.

## Boot11 vs boot12 delta (`logs/phase-boot12pack-compare.log`)

| Item | boot11 (prior FD) | boot12 (new FD) | Delta |
|---|---|---|---|
| Artifact size | 1564672 B | 1564672 B | 0 |
| Artifact sha256 | `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5` | differs |
| gzip size | 1171173 B | 1170907 B | -266 B |
| kernel_size | 1559223 B | 1558957 B | -266 B |
| FD size / DTB size | 3145728 / 388050 B | 3145728 / 388050 B | unchanged |
| Header fields | — | — | all SAME except kernel_size (-266, gzip) and `id` (mkbootimg hash over kernel, derived); name/cmdline/extra_cmdline all zero in both |
| Plain payload | BootShim 464 + FD `5989059b…50da1` | BootShim 464 (byte-equal) + FD `b6444567…a82` (byte-equal to live) | only embedded FD region differs |
| DTB / ramdisk | — | — | byte-equal |
| Heap in FD inside | 2 / 0 | 2 / 0 | unchanged |

## 8-byte PcdDxe inner diff note (bounded)

Standalone old FD is **unavailable**: `out/SILICIUM_UEFI-windows11.fd`
was overwritten by FD11BUILD2 with the new `b6444567…` build, and the
scratch copy `tmp/phase-fd11build2/old.fd` was deleted at FD11BUILD2
cleanup (both dirs verified absent,
`logs/phase-boot12pack-innerdiff-note.log`). No old FD was rebuilt
here. Inner diff is therefore taken from the audit record only
(`FD11BUILD2-AUDIT.md` lines 57–63, `logs/phase-fd11build2-compare.log`,
`logs/phase-fd11build2-innerdiff.log`): decompressed inner FV differs
by **8 bytes only**, offsets 247560–247567, inside PcdDxe FFS (off
217440, size 91426); 97 modules identical; compressed FV_IMAGE
1137523 B → 1137306 B (-217 B, LZMA cascade); raw FD diff 1057976
bytes, first at byte 8414 (1-based). Bounded corroboration in this
lane: raw embedded-FD cmp (old FD embedded in boot11 vs new FD
embedded in boot12 / live file) reproduces exactly 1057976 differing
bytes, first at 8414 — inner FV was not re-parsed here.

## NOT a hang-fix — flash gate

**Boot12 is a canonical-defaults repack, functionally the same as
boot11 (heap2 patch present is comment-only, GCD paradox open). It is
NOT a hang-fix.** Do not flash it as a fix. Flash is gated on the
FD2 bisect + photo first per `BISECT-PROTOCOL.md` (Stage 1 FD2
bisect image, photograph, classify; boot11-class image only if FD2
passes DxeCore), with the `FLASHREADY-AUDIT.md` heimdall spec
(`heimdall detect`, then `heimdall flash --BOOT ...`, rc0 +
`BOOT upload successful`) run only by the main agent at flash time.
This lane flashed nothing and ran no device ops.

## Cleanup / logs

- `tmp/phase-boot12pack/` (pack work dir, compare script, seed copies)
  deleted; verified absent. Post-cleanup harness PASS rc0
  (`logs/phase-boot12pack-test-postclean.log`), seed FAIL rc1 expected
  (`logs/phase-boot12pack-test-seed-postclean.log`), final harness
  PASS rc0 after second cleanup (`logs/phase-boot12pack-test-final.log`,
  `logs/phase-boot12pack-cleanup.log`). `tmp/stockxbl/` untouched.
- Logs: `logs/phase-boot12pack-snapshot.log`,
  `logs/phase-boot12pack-pack.log`, `logs/phase-boot12pack-compare.log`,
  `logs/phase-boot12pack-innerdiff-note.log`,
  `logs/phase-boot12pack-test.log`, `logs/phase-boot12pack-test-seed.log`,
  `logs/phase-boot12pack-test-postclean.log`,
  `logs/phase-boot12pack-test-seed-postclean.log`,
  `logs/phase-boot12pack-test-final.log`,
  `logs/phase-boot12pack-cleanup.log`.
- Deliverables: `out/Mu-a71-boot12.img`, this audit,
  `scripts/test-boot12pack.py`, `logs/phase-boot12pack-*.log`.
