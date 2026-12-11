# Pre-memmap bisect bootimg — `Mu-a71-boot-bisect.img` (FD2, stage pre-memmap)

Host-only lane EC (+ stage-0 scope addition). No device ops, no flashing
executed anywhere in this lane; flashing decisions are the user's.
Original Mu tree `/home/signalss/a71/uefi` read-only (all builds/packs
worked on copies under `tmp/phase-bisect/`, removed at end of lane).

## Result

| Item | Value |
|---|---|
| Bisect artifact | `out/Mu-a71-boot-bisect.img` |
| sha256 | `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` |
| Size | 1517568 B (header page 2048 + kernel 740 pages + ramdisk 1 page) |
| FD source | `out/SILICIUM_UEFI-windows2.fd` — **REUSED, not rebuilt** (see §FD2 verification) |
| FD sha256 (inside payload, verified) | `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` (3145728 B) |
| Harness | **PASS** exit 0 (`logs/phase-bisect-test-fd2.log`, post-clean re-run `logs/phase-bisect-test-postclean.log`) |
| Harness seed | **FAIL** exit 1, expected — header byte flip detected (`logs/phase-bisect-test-seed-head.log`) |
| Stage-0 pristine hakios0 | **Unavailable** — host build fails, exact reasons in §Stage-0. No `out/Mu-a71-boot-hakios0.img` produced; FD2 candidate kept as-is. |

## FD2 verification — existing artifact reused, no rebuild

Verified before packing (`logs/phase-bisect-inventory.log`):

- `out/SILICIUM_UEFI-windows2.fd` present, 3145728 B,
  sha256 `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f`
  — **byte-identical to the sha256 in FD2-REPORT.md**. Path taken:
  **reuse** (pack only, no rebuild). `out/SILICIUM_UEFI-windows2.fd`
  was not modified by this lane.
- Snapshot notes: `scripts/fd-build-windows2.sh`, `scripts/fd-build-windows3.sh`,
  `scripts/test-fd2.py` are **absent from the sparse working tree** at
  lane time (EA lane, `acpi/HANG-AUDIT.md` §Scope, records the same
  sparse-tree condition for `patches/a71pkg-*.patch`: tracked in git,
  absent on disk, recovered read-only via `git show HEAD:` when needed).
  Had a rebuild been needed, the plan was to adapt the windows3 script
  minus memmap patches in a tmp copy only; it was not needed.
- `acpi/HANG-AUDIT.md` (EA lane) was **absent at lane start and present
  by lane end** (landed mid-run). Its verdict aligns with this bisect
  target (below); per snapshot rule the build target remained
  pre-memmap regardless.

## Stack definition — what FD2 is, what is absent vs FD9

FD2 stack (`FD2-REPORT.md` §Stack order, steps 1–8): source config →
fresh tree copy → `a71pkg-windows-acpi.patch` → `a71pkg-moorea-fixed-acpi.patch`
→ copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml`, delete
`CSRT.aml`/`MCFG.aml` → `iasl` merged DSDT (11250 B) → v1 EDK2 tail build.
**No memmap patch of any kind is in FD2.** FD3-REPORT.md is the boundary
record: FD3 = FD2 stack + `memmap-msa` + `memmap-fwregions` (+ comment-only
`memmap-modem`), descriptor count 71 → 75.

Absent from this bisect candidate vs the FD9 11-patch stack
(`FD9-REPORT.md` §Stack): `memmap-msa`, `memmap-fwregions`,
`memmap-reserved`, `memmap-reserved2`, `memmap-modem`, `gic-timer-fix`,
`mu-sister-sync`, `fv-trim`, `xhci-input` (and no stackfix, none existed).

EA alignment (`acpi/HANG-AUDIT.md`, landed mid-run): verdict is
**first divergence = `a71pkg-memmap-fwregions`** — SEC looks the heap up
by the exact descriptor name `DXE Heap`; fwregions replaces it with
`PIL CDSP Heap Tail`/`PIL ADSP`/`WLAN MSA`/`PIL NPU`/`DXE Heap Upper`,
so SEC fails to locate the region and hangs after the DXE Heap console
message. EA's FD2 witness row: FD2 SEC FFS contains `DXE Heap\0` twice
(lookup literal + descriptor), `DXE Heap Upper` zero times. FD2 is
therefore the last stage known-good-side of that rename, which is
exactly this bisect candidate. (EA also records, from the hakios
author via the user, that pristine hakios a71Pkg does not hang at
DXE Heap on device — see interpretation table caveat in §Stage-0.)

## Descriptor stage proof (harness)

`scripts/test-bisect-pack.py` parses pristine `MemoryMapLib.c`
`gMemoryDescriptor[]` from the Mu source (read-only):

- descriptor count == **71** (pre-memmap number: FD3-REPORT records
  71 → 75 for FD2 → FD3; pristine source measured independently in
  this lane, 71 entries);
- single `DXE Heap` descriptor `0x97700000+0x4500000`,
  `AddMem/SYS_MEM/Conv` — heap unsplit;
- no `WLAN MSA` descriptor, no `DXE Heap Upper` descriptor.

Honest scope of this proof: descriptors are parsed from the pristine
*source* (the stage FD2 builds from, unchanged by the FD2 stack which
touches no memmap file), and the FD identity itself is tied by
sha256 == FD2-REPORT artifact sha. FD bytes are not descriptor-parsed
(`scripts/test-fd2.py` is absent from the sparse tree; EA's SEC-string
witness above is the FD-byte-side corroboration).

## Pack inputs and command

Packer `scripts/pack-bootimg.py` executed read-only (sha256
`78f6d0199c06514cceedef00e6f5f7f8368bcdf3798587391a74f54a60a236c1`),
same interface/method as BOOTIMG9-AUDIT.md:

```bash
python3 scripts/pack-bootimg.py --fd out/SILICIUM_UEFI-windows2.fd \
  --out out/Mu-a71-boot-bisect.img --work-dir tmp/phase-bisect/work-fd2
# -> logs/phase-bisect-pack-fd2.log (rc=0)
```

| Input | Size | sha256 |
|---|---|---|
| FD2 `out/SILICIUM_UEFI-windows2.fd` | 3145728 | `0c30ac8a…` (full above) |
| `BootShim.bin` (Mu prebuilt) | 464 | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` |
| `a71.dtb` | 388050 | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` |
| ramdisk (`dummy`) | 5 | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` |
| `mkbootimg.py` / `a71.toml` (copied by packer) | — | `55037fd1…` / `3633c4b4…` |

Pack steps: `BootShim.bin + FD2` (3146192 B) → gzip `mtime=0` (1125037 B)
→ append DTB → kernel 1513087 B → mkbootimg header v1. BootShim
kernel-header check passed (`text_offset=0x9fc00000`, `image_size=0x300000`).

Header v1 dump (harness): magic `ANDROID!`, kernel_size 1513087,
kernel_addr `0x10008000`, ramdisk_size 5, ramdisk_addr `0x11000000`,
second 0/0, tags_addr `0x10000100`, **page_size 2048**, header_version 1,
os_version 0, recovery_dtbo 0/0, header_size 1648. Payload layout:
gzip consumed 1125037 B → BootShim prefix byte-equal + FD2 (payload
sha256 == FD2 sha, byte-equal to `out/SILICIUM_UEFI-windows2.fd`, and
≠ FD9 `4a52da9a…`, ≠ FD3 `e5c80aaf…`); DTB magic `0xd00dfeed` at gzip-end
offset, trailing bytes byte-equal to source `a71.dtb`.

## Harness: `scripts/test-bisect-pack.py`

Stdlib only, adapted from `scripts/test-pack9.py` (read-only). Defaults
verify the bisect img against FD2; `--expect-fd-sha256` generalises to
another stage. Asserts: chosen-FD sha recomputed == expected stage sha,
header v1 fields above, gzip/DTB/ramdisk layout, BootShim prefix,
payload FD bytes + sha == FD2, ≠ FD9, ≠ FD3, descriptor stage proof
above. Exit 0 PASS / 1 FAIL / 2 BLOCKED.

- Normal: **PASS** exit 0 (`logs/phase-bisect-test-fd2.log`; post-clean
  re-run PASS, `logs/phase-bisect-test-postclean.log`).
- Seed (`--seed-head`): copies bootimg to `tmp/phase-bisect/seed/`,
  flips header byte at offset 40 (header_version LSB, `^0xFF`), verifies
  the copy → **FAIL** exit 1 with exactly the `header_version == 1`
  assert failing, all other asserts PASS, production img sha unchanged
  (`logs/phase-bisect-test-seed-head.log`).

## Stage-0 pristine hakios — attempted, unavailable (exact failures)

Added per user correction (hakios a71Pkg port is ongoing WIP; pristine
itself might hang at DXE Heap, which would make FD2 hang without
isolating our patches). Attempted in tmp copy `tmp/phase-bisect/uefi0`
(rsync of Mu tree, `Build`/`.git` excluded, source never modified);
**zero our-stack patches** in the copy (pristine `a71.dsc` still has
`PcdPlatformBootTimeOut|0` and commented-out `a71/AcpiTables.inf`).

1. **Tree's own wrapper** `python3 build_uefi.py -d a71` in the copy:
   BootShim compiled, then stuart invocable failed —
   `ERROR - Error when trying to resolve Binaries` /
   `ERROR - Invalid Git Repository at Binaries` / `ERROR - Error`, rc=1
   (`logs/phase-bisect-hakios0-builduefi-probe.log`). Cause: the lane's
   copy rules exclude `.git`, and `build_uefi.py`'s environment setup
   needs git submodule resolution to run DeviceBuild.py/stuart.
2. **Direct EDK2 tail** (the host build invocation used by FD9/FD10:
   `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b DEBUG
   -t CLANGPDB`, BootShim make, copy's PACKAGES_PATH): fails in the
   metadata/FV-packing stage within ~2–5 s, before module compilation.
   Verbose log tail (`logs/phase-bisect-hakios0-build3-verbose.log`):
   `File Type 'PE32' of File ScmDxe.efi in
   Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with
   file type 'DXE_DEPEX' from Rule in FDF`, then `- Failed -`,
   `BUILD_RC=1`. No `SILICIUM_UEFI.fd` produced.
   - Variant attempts, same failure: with the v1 stock-driver extraction
     step restored into the tmp copy only (script recovered read-only
     from git HEAD to scratch; source `tmp/stockxbl/xbl.elf` sha256
     `abd42e71…`, 42 drivers extracted, `ScmDxeLA.inf` byte-identical
     after extraction — `logs/phase-bisect-hakios0-extract.log`,
     build4 log); and with `MU_EDK2_DIR` pointed at the copy's own
     `Mu_Basecore` instead of the source tree's (build5 log).
   - Context: `config/a71.env` is absent and `MU_SILICIUM_SRC` /
     `MU_EDK2_DIR` / `A71_CLANG_BIN` / `A71_STOCK_XBL` are unset in the
     lane shell (sparse tree, see §FD2 verification), so the exact
     FD9/FD10 build environment could not be reproduced either.

Conclusion: stage-0 pristine candidate is **unavailable in this lane**
(host-side build failure, reasons above — this is build-environment
evidence only, not device evidence about pristine runtime behaviour).
`out/Mu-a71-boot-hakios0.img` was therefore not packed (no pristine FD
exists to pack). The FD2 bisect candidate is kept as-is. Note EA's
recorded author statement (above) that pristine hakios does not hang
at DXE Heap on device; if that holds, a future stage-0 build on a
correctly provisioned host would be expected to boot past memory init.

## Interpretation table (device outcome → culprit stage)

| Outcome | Interpretation |
|---|---|
| Pristine hakios0 hangs at DXE Heap | Hakios WIP base bug — FD2 hanging would prove nothing about our patches. (Candidate unavailable this lane; EA records author evidence pristine does **not** hang.) |
| Pristine boots, FD2 hangs at DXE Heap | `windows-acpi` + `moorea-fixed` patch stack (FD2 delta vs pristine: those patches + merged DSDT copy). |
| **FD2 boots past DXE Heap, FD9 hangs** | **Later stack is the culprit** — memmap stack (`memmap-msa`→`fwregions`→`reserved`→`reserved2`), `mu-sync`/`gic`/`fv-trim`/`xhci` also absent from FD2 but EA narrows first divergence to `memmap-fwregions`. Original lane hypothesis confirmed at FD2 boundary. |
| FD2 hangs at the same DXE Heap message | Ambiguous without stage-0: pristine WIP **or** windows-acpi patch. Build stage-0 on a provisioned host to split. (EA's FD2 SEC-string witness argues FD2 should *not* hang this way.) |
| FD2 boots, FD9 boots | Hang is not reproduced by either image as flashed (check flash/image identity first — payload sha must be `0c30ac8a…` for bisect, `4a52da9a…` for FD9). |

## Flash instructions pointer (NOT executed by this lane)

User owns flashing decisions. Recovery + safe path per `TEST-GUIDE.md`
Step 1: temporary boot writes nothing — in fastboot mode,
`fastboot boot out/Mu-a71-boot-bisect.img`; hung screen recovery is
Volume Down + Power held 10–20 s (phone force-reboots to stock).
Heimdall spec for a Download-Mode write of the BOOT partition
(**spec only, not executed**; this writes the partition, unlike
`fastboot boot`):

```bash
heimdall flash --BOOT out/Mu-a71-boot-bisect.img
# verify first: sha256sum out/Mu-a71-boot-bisect.img
#   == c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82
```

## Files and logs

Produced by this lane (only):

- `out/Mu-a71-boot-bisect.img` — bisect artifact (sha/size above)
- `scripts/test-bisect-pack.py` — stdlib harness (PASS / seed-head FAIL)
- `BISECT-AUDIT.md` — this file
- `logs/phase-bisect-inventory.log`, `logs/phase-bisect-pack-fd2.log`,
  `logs/phase-bisect-test-fd2.log`, `logs/phase-bisect-test-seed-head.log`,
  `logs/phase-bisect-test-postclean.log`,
  `logs/phase-bisect-hakios0-rsync.log`,
  `logs/phase-bisect-hakios0-builduefi-probe.log`,
  `logs/phase-bisect-hakios0-build.log`,
  `logs/phase-bisect-hakios0-build2.log`,
  `logs/phase-bisect-hakios0-build3-verbose.log`,
  `logs/phase-bisect-hakios0-build4.log`,
  `logs/phase-bisect-hakios0-build5.log`,
  `logs/phase-bisect-hakios0-extract.log`

Not produced: `out/Mu-a71-boot-hakios0.img` (stage-0 build failure,
above); no rebuilt FD (`out/SILICIUM_UEFI-windows2.fd` reused untouched).

Scratch `tmp/phase-bisect/` (pack work dir, seed copy, pristine tree
copy + build dirs) removed at end of lane; harness re-run post-clean
passes from `out/` + Mu source inputs only.

## Residuals

- No device proof: host-only pack + byte-level verification. Whether
  FD2 boots on device is the user's test (table above).
- Descriptor proof is source-stage + FD-sha identity, not an FD-byte
  descriptor parse (EA's SEC-string witness covers the FD-byte side).
- FD2's DSDT is the old merged candidate (11250 B) — fine for a
  pre-memmap bisect, not a Windows-readiness claim.
- Stage-0 remains open: reproducible host build of pristine hakios
  needs the full FD9/FD10 environment (`config/a71.env` values,
  stock-extraction inputs) or a `.git`-bearing copy for `build_uefi.py`.
