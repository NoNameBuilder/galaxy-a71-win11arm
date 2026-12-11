# SECLOGFD audit — SecLog-restore FD variant + packed boot image (bisect A1-branch asset)

Lane SECLOGFD. Host-only build in own scratch, no flash/device ops,
no git ops on project repo (no commit/checkout/push). Scratch only
`tmp/phase-seclogfd/` (941M build tree, deleted entirely at end,
verified absent). Original Mu tree `/home/signalss/a71/uefi`
read-only (sentinel shas below unchanged before/after). Sources:
`patches/a71pkg-seclog-restore.patch`, `SECLOG-AUDIT.md`,
`acpi/R01TRACE-AUDIT.md`, `scripts/fd-build-windows11.sh`,
`PRISTINEBUILD-AUDIT.md`, `BOOT12PACK-AUDIT.md`, `config/a71.env`
(var names only: `A71_CLANG_BIN`, `A71_STOCK_XBL`, `MU_EDK2_DIR`,
`MU_SILICIUM_SRC`). Logs: `logs/phase-seclogfd-*.log`.

## STATE — branch asset only, not a fix

Prebuilt SecLog-restore variant for the bisect A1 branch. **Flash
gated on photo evidence (FD2 class A1 or FD10 photo showing FB-only
DEBUG).** With the restore, DEBUG reroutes
FrameBufferSerialPortLib -> SecLogSerialPortLib: screen shows only
non-DEBUG ASSERT/console output, GCD DEBUG lines disappear, and
absence of GCD lines on a photo != GCD not reached — sec_log
(`/proc/last_kmsg`) readout required instead. **Kills FB
diagnostics — not a fix.** Nothing flashed in this lane.

## Safety gate (copy semantics decisive, sentinels unchanged)

`scripts/fd-build-windows11.sh` (sha256 `f047066b…5695e`, untouched):

| Line | Semantics |
|---|---|
| 64–65 | `SCRATCH="${FD11_SCRATCH:-$ROOT/tmp/phase-fd11}"`, `UEFI="$SCRATCH/uefi"` |
| 138–139 | `SRC="${MU_SILICIUM_SRC:-$ROOT/tmp/reference/mu-silicium}"` (config: `/home/signalss/a71/uefi`, tree 2.0G) |
| 159 | `rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"` — copies SRC to scratch, never edits SRC |
| 166 | `patch --batch -p1 -d "$UEFI" -i …` — all patches apply to the copy only |

Verdict: script does **not** mutate SRC; safe to run on a scratch
copy. Because the production guard (line 154) whitelists only
`tmp/phase-fd11|phase-fd11prep` and the production script overwrites
`out/SILICIUM_UEFI-windows11.fd`, the build ran a **scratch copy**
`tmp/phase-seclogfd/fd-build-seclog.sh` (deleted at cleanup) with
only these hunks (`logs/phase-seclogfd-variant-diff.log`, `bash -n` OK):
ROOT pinned to project, SCRATCH default `tmp/phase-seclogfd` +
guard whitelist entry, `PATCH_SECLOG` var+check, step **1b**
seclog-restore after step 1 windows-acpi / before step 2
mu-sister-sync (`SECLOG-AUDIT.md` insertion spec), FD output to
`$SCRATCH/SILICIUM_UEFI-seclog.fd`. Everything else verbatim
canonical FD11 (heap-fix + heap2 defaults, merged8 DSDT default).

Sentinel sha256 BEFORE == AFTER (gate + post-cleanup recheck,
`logs/phase-seclogfd-gate.log`, `-sentinel-after.log`, `-cleanup.log`):

| File (under `/home/signalss/a71/uefi/`) | sha256 (unchanged) |
|---|---|
| `Platforms/Samsung/a71Pkg/a71.dsc` | `ed82f9d7…f58cc53` |
| `Platforms/Samsung/a71Pkg/a71.fdf` | `1d943f43…096687f` |
| `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `3f4872e5…bfde99` |
| `BootShim/BootShim.bin` | `33465060…ce4bfd` |
| `Resources/DTBs/a71.dtb` | `451e5946…023c14` |
| `Resources/ramdisk` | `b5a2c962…b558259` |
| `Resources/Scripts/mkbootimg.py` | `55037fd1…0deb004c27d47` |

Canonical `out/SILICIUM_UEFI-windows11.fd` also untouched
(`b6444567…72a82` before and after).

## Build (canonical FD11 stack + seclog-restore 1b)

```bash
env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
    -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
    bash tmp/phase-seclogfd/fd-build-seclog.sh \
    > logs/phase-seclogfd-build.log 2>&1
# rc=0, wall 2026-12-11T23:35:44+02:00 -> 23:41:27+02:00,
# EDK2 "Build total time: 00:00:59", "- Done -"
# (logs/phase-seclogfd-build.log, -build-time.log)
```

Stack evidence (build log lines): `PATCH windows-acpi applied` (5),
`PATCH seclog-restore applied` (8, step 1b), `PATCH mu-sister-sync
applied` (11), then fv-trim-fix, moorea-fixed-acpi, memmap-msa/
fwregions/reserved/reserved2, gic-timer-fix, memmap-modem,
memmap-heap-fix, `memmap-heap2-fix applied` (no `WARN heap2-gate`,
no `FD11_ALLOW_NO_HEAP2` override), xhci-input, dwc3-host — all
applied. DSDT default merged8: `AML Output: …/DSDT.aml - 16357
bytes` (no MERGED*_DSDT env needed/set). Patched copy `a71.dsc`
token exactly once at line 145:
`SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf`.
Build log: `SecLogSerialPortLib` occurrences 19 (incl. `Building …
SecLogSerialPortLib.inf`), `FrameBufferSerialPortLib` occurrences 0.
FV: FVMAIN 99% (6889472 B total, 3312 B free), FVMAIN_COMPACT 47%
(3145728 B total, 1659136 B free).

## FD verify (honest token counts, raw + inner)

FD: `tmp/phase-seclogfd/SILICIUM_UEFI-seclog.fd` (scratch, deleted;
survives embedded in the packed img), **3145728 B**,
sha256 **`79db00735d6b34d4ea35e752cf710f84db3410450dafec3e0a48c00d495818ed`**
(`logs/phase-seclogfd-fdverify.log`; inner FV decompressed 6889480 B).
Inner = FORMAT_ALONE LZMA blob of FV_IMAGE (R01TRACE method).

| Token | SecLog FD raw / inner | Canon FD11 raw / inner (`b6444567…`) |
|---|---|---|
| `SecLogSerialPortLib` literal | **0 / 0** | 0 / 0 |
| `FrameBufferSerialPortLib` literal | **0 / 0** | 0 / 0 |
| `LOGM` | 0 / 0 | 0 / 0 |
| FrameBuffer glyph seq (LE64 pair) | **0 / 0** | 1 / 43 |
| `Display_Reserved` | 1 / **0** | 1 / 43 |
| `Display Reserved` | 2 / **2** | 2 / 87 |
| `DXE Heap\0` | **2** / 1 | 2 / 43 |
| `DXE Heap Upper` | **0** / 0 | 0 / 0 |
| `0xA1600000` LE32 | 0 / 1 | 0 / 1 (recorded; also a descriptor value, not discriminating) |

Honest reading: the DSC path strings (`SecLogSerialPortLib`,
`FrameBufferSerialPortLib`) appear in **neither** FD at either layer
— the DSC override path is not embedded in FD bytes, and `LOGM` is
an immediate constant (split AARCH64 encoding), not a string.
SecLog linkage evidence is therefore: build-log SecLog build +
FrameBuffer absence, plus disappearance of all FrameBuffer
machinery (glyph / `Display_Reserved` / `Display Reserved` inner
counts collapse) in the decompressed inner FV. Heap raw strings
**2/0** as required (`DXE Heap\0` / `DXE Heap Upper`).

## Pack (BOOT11/BOOT12 method, kernel = variant FD)

```bash
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-seclogfd/SILICIUM_UEFI-seclog.fd \
  --out out/Mu-a71-boot-seclog.img \
  --work-dir tmp/phase-seclogfd/work-pack
# rc=0, "pack-bootimg: OK" (logs/phase-seclogfd-pack.log)
```

Inputs: variant FD `79db0073…95818ed` 3145728 B; BootShim
`33465060…ce4bfd` 464 B; DTB `451e5946…023c14` 388050 B; ramdisk
`b5a2c962…b558259` 5 B; mkbootimg `55037fd1…0deb004c27d47`
(all live `/home/signalss/a71/uefi`, read-only, copied to work dir).

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot-seclog.img` | **1542144 B** | **`75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3`** |

Geometry: combined (BootShim+FD) 3146192 B, gzip 1149472 B
(mtime=0), kernel gzip+DTB 1537522 B; header v1, page 2048,
kernel/ramdisk/tags `0x10008000`/`0x11000000`/`0x10000100`.

## Harness (`scripts/test-seclogfd.py`, stdlib)

Mode **SUCCESS-EMBEDDED** (this lane; a FAILURE-AUDIT fallback
branch exists if the img is absent). Asserts live: img sha/size,
header v1 fields, gzip EOF/consumed 1149472, DTB/ramdisk live-equal,
plain = BootShim 464 + FD 3145728, embedded FD sha `79db0073…`
(and byte-equal to standalone scratch FD while it existed),
heap raw 2/0, inner SecLog-effect tokens (glyph 0/0,
`Display_Reserved` inner 0, `Display Reserved` inner 2, literal
path strings 0/0 recorded), build-log SecLog token, patch token,
live `a71.dsc` sentinel sha.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-seclogfd.py` | PASS rc0, 42/42 | `logs/phase-seclogfd-test.log` |
| `python3 scripts/test-seclogfd.py --seed` | FAIL rc1 expected (byte flip @7048 in tmp img copy + `SecLogSerialPortLib->…LiX` token flip; prod untouched) | `logs/phase-seclogfd-test-seed.log` |
| post-cleanup | PASS rc0, 41/41 (standalone-FD check drops out by design) | `logs/phase-seclogfd-test-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected, scratch absent after | `logs/phase-seclogfd-test-seed-postclean.log` |
| final | PASS rc0, 41/41 | `logs/phase-seclogfd-test-final.log` |

## Cleanup / logs

- `tmp/phase-seclogfd/` (941M: uefi copy + Build + work + variant
  script + standalone FD) deleted entirely; verified absent
  (`logs/phase-seclogfd-cleanup.log`), absent again after
  post-cleanup seed and at finish. Sentinels rechecked unchanged
  post-cleanup (cleanup log).
- Logs: `logs/phase-seclogfd-gate.log`, `-variant-diff.log`,
  `-build.log`, `-build-time.log`, `-fdverify.log`, `-pack.log`,
  `-sentinel-after.log`, `-test.log`, `-test-seed.log`,
  `-cleanup.log`, `-test-postclean.log`,
  `-test-seed-postclean.log`, `-test-final.log`.
- Deliverables only: `out/Mu-a71-boot-seclog.img`, this audit,
  `scripts/test-seclogfd.py`, `logs/phase-seclogfd-*.log`.
  (Standalone seclog FD is not a deliverable; it survives only as
  the embedded FD inside the packed image, sha above.)
