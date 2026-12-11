# GENFW3 audit — BaseTools C tools (GenFw) compiled in feed mu_basecore via documented make

GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0
MAKE_RC=0
GENFW_SIZE=335784

Lane GENFW3, SOLE compile lane. Coordinator approval: run make in
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C`
(symlink target of `mu_basecore-8f10084c`) to produce `bin/GenFw`, caps
`MAKEFLAGS=-j2` + `nice -n 10`. NO FD/edk2 build, NO config edits, NO
emulation/QEMU ever. Shell timeout ≤1500s (one make invocation, timeout
1500s applied). `/home/signalss/a71/uefi` COPY-ONLY sentinel untouched.
Scratch ONLY `tmp/phase-genfw3/`, cleaned and verified absent.
Deliver ONLY: this audit, `scripts/test-genfw3.py`, `logs/phase-genfw3-*.log`.
Project `/home/signalss/galaxy-a71-win11arm/`.

Read first: `GENFW2-AUDIT.md` (production spec: Unix make in
`BaseTools/Source/C` → `Source/C/bin/GenFw`, Makefile/GNUmakefile present,
wrapper 43B present, SCMDIAG interaction), `FEEDRESTORE7-AUDIT.md`
(sibling snapshot: symlink `8f10084c`→`89034cbb` + board revert — re-verified
live below), `DISKGUARD2-AUDIT.md` (disk margin volatile, concurrent
TMPRM4 deletions of other feeds may run — df rechecked live before make),
`SCMDIAG-AUDIT.md` (feed GenFds present context).

## Gates G1–G5 (all PASS before compile; any fail = STOP, compile NOTHING)

Log: `logs/phase-genfw3-gates.log`.

### G1 expected path resolves to 89034cbb @ cfb93724 — PASS

- Expected `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`:
  `lexists=True`, `exists=True`, `islink=True`,
  `readlink=mu_basecore-89034cbb`,
  `realpath=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`.
- HEAD (read-only `git -C <expected> rev-parse HEAD` via expected path):
  `cfb93724a06ff86ff5ba971413368a7809ee42a5` rc0 (`.git/HEAD` same).
- Board live (sibling revert re-verify): `/home/signalss/a71/UniXNU-sweet/board.toml`
  size 972, sha256 `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191`,
  prefix `e2485a67`, `schema_version` count 0.

### G2 Makefile/GNUmakefile present in Source/C — PASS

Live `Source/C` listdir names include both:
`['BrotliCompress', 'Common', 'DevicePath', 'EfiRom', 'GNUmakefile',
'GenCrc32', 'GenFfs', 'GenFv', 'GenFw', 'GenSec', 'GenStm', 'Include',
'LzmaCompress', 'Makefile', 'Makefiles', 'PyEfiCompressor',
'TianoCompress', 'VfrCompile', 'VolInfo']` — `Makefile_present=True`,
`GNUmakefile_present=True`. `Source/C/GenFw` names include `Makefile`
and `GNUmakefile` too (13 names).

GENFW2 spec quote (GENFW2-AUDIT.md §3):
`BaseTools/ReadMe.rst:39-40`: "To build on Unix-like operating
systems, you only need to type ``make`` in the base directory of the
project." and `BaseTools/Source/C/GNUmakefile:3` "GNU/Linux makefile for C
tools build.", `:21` `all: makerootdir subdirs`, `:32` `GenFw \` in
`APPLICATIONS`.

### G3 bin/GenFw currently ABSENT — PASS

Before make: `bin_exists=False`, `bin_isdir=False`,
`bin_GenFw_exists=False`, `ABSENT=True` (no `bin/` dir at all under
`Source/C`). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` present 43 B
(as GENFW2 §0).

### G4 df free ≥1500000000 B live — PASS

`shutil.disk_usage(/home/signalss/a71)` free `8674226176` B
≥ `1500000000` PASS (df -B1 available 8674226176). Disk margin volatile
per DISKGUARD2; concurrent TMPRM4 deletions only free space — rechecked
live here immediately before make, not relied on from audits.

### G5 sentinel in-tree GenFw sha prefix before — PASS

`/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
size 335744 B, sha256
`2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`,
prefix16 `2055ecdee465e3e4` (expected token cross-check).

## COMPILE — one documented make invocation

- cwd: `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C`
- env/command: `MAKEFLAGS=-j2 nice -n 10 make` — ONE invocation only,
  no retry, no flag variants.
- rc: `MAKE_RC=0` (captured from that invocation). No STOP condition.
- Full log: `logs/phase-genfw3-make.log`. Tail-40 verbatim below
  (verbatim from that log; last line
  `Finished building BaseTools C Tools with HOST_ARCH=X64`):

```
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST LzmaCompress.c -o LzmaCompress.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST Sdk/C/Alloc.c -o Sdk/C/Alloc.o
gcc  -c -I ./brotli/c/include -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  brotli/c/enc/static_dict.c -o brotli/c/enc/static_dict.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST Sdk/C/LzFind.c -o Sdk/C/LzFind.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST Sdk/C/LzmaDec.c -o Sdk/C/LzmaDec.o
gcc  -c -I ./brotli/c/include -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  brotli/c/enc/static_dict_lut.c -o brotli/c/enc/static_dict_lut.o
gcc  -c -I ./brotli/c/include -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  brotli/c/enc/static_init.c -o brotli/c/enc/static_init.o
gcc  -c -I ./brotli/c/include -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  brotli/c/enc/utf8_util.c -o brotli/c/enc/utf8_util.o
gcc -o ../bin/BrotliCompress  BrotliCompress.o brotli/c/common/platform.o brotli/c/common/shared_dictionary.o brotli/c/common/constants.o brotli/c/common/context.o brotli/c/enc/command.o brotli/c/enc/compound_dictionary.o brotli/c/enc/fast_log.o brotli/c/common/dictionary.o brotli/c/common/transform.o brotli/c/dec/bit_reader.o brotli/c/dec/decode.o brotli/c/dec/huffman.o brotli/c/dec/prefix.o brotli/c/dec/state.o brotli/c/dec/static_init.o brotli/c/enc/backward_references.o brotli/c/enc/backward_references_hq.o brotli/c/enc/bit_cost.o brotli/c/enc/block_splitter.o brotli/c/enc/brotli_bit_stream.o brotli/c/enc/cluster.o brotli/c/enc/compress_fragment.o brotli/c/enc/compress_fragment_two_pass.o brotli/c/enc/dictionary_hash.o brotli/c/enc/encode.o brotli/c/enc/encoder_dict.o brotli/c/enc/entropy_encode.o brotli/c/enc/histogram.o brotli/c/enc/literal_cost.o brotli/c/enc/memory.o brotli/c/enc/metablock.o brotli/c/enc/static_dict.o brotli/c/enc/static_dict_lut.o brotli/c/enc/static_init.o brotli/c/enc/utf8_util.o -L../libs -lm
make[1]: Leaving directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/BrotliCompress'
make -C TianoCompress
make[1]: Entering directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/TianoCompress'
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  TianoCompress.c -o TianoCompress.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST Sdk/C/LzmaEnc.c -o Sdk/C/LzmaEnc.o
gcc -o ../bin/TianoCompress  TianoCompress.o -L../libs -lCommon
make[1]: Leaving directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/TianoCompress'
make -C VolInfo
make[1]: Entering directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/VolInfo'
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  VolInfo.c -o VolInfo.o
gcc -o ../bin/VolInfo  VolInfo.o -L../libs -lCommon
make[1]: Leaving directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/VolInfo'
make -C DevicePath
make[1]: Entering directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/DevicePath'
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST Sdk/C/7zFile.c -o Sdk/C/7zFile.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -Wno-error=stringop-overflow DevicePath.c -o DevicePath.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -Wno-error=stringop-overflow UefiDevicePathLib.c -o UefiDevicePathLib.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST Sdk/C/7zStream.c -o Sdk/C/7zStream.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -Wno-error=stringop-overflow DevicePathFromText.c -o DevicePathFromText.o
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -D_7ZIP_ST Sdk/C/Bra86.c -o Sdk/C/Bra86.o
gcc -o ../bin/LzmaCompress  LzmaCompress.o Sdk/C/Alloc.o Sdk/C/LzFind.o Sdk/C/LzmaDec.o Sdk/C/LzmaEnc.o Sdk/C/7zFile.o Sdk/C/7zStream.o Sdk/C/Bra86.o -L../libs -lCommon
make[1]: Leaving directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/LzmaCompress'
make -C GenStm
make[1]: Entering directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/GenStm'
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  GenStm.c -o GenStm.o
gcc -o ../bin/GenStm  GenStm.o -L../libs -lCommon
make[1]: Leaving directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/GenStm'
gcc  -c  -I .. -I ../Include/Common -I ../Include/ -I ../Include/IndustryStandard -I ../Common/ -I .. -I . -I ../../../../MdePkg/Include/X64/ -I ../../../../MdePkg/Include -MD -fshort-wchar -fno-strict-aliasing -fwrapv -fno-delete-null-pointer-checks -Wall -Werror -Wno-deprecated-declarations -Wno-stringop-truncation -Wno-restrict -Wno-unused-result -nostdlib -g -O2  -Wno-error=stringop-overflow DevicePathUtilities.c -o DevicePathUtilities.o
gcc -o ../bin/DevicePath  DevicePath.o UefiDevicePathLib.o DevicePathFromText.o  DevicePathUtilities.o -L../libs -lCommon -luuid
make[1]: Leaving directory '/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/BaseTools/Source/C/DevicePath'
Finished building BaseTools C Tools with HOST_ARCH=X64
```

## VERIFY (rc0, NO execution of GenFw)

Log: `logs/phase-genfw3-verify.log`. Python magic-bytes read ≤4KB only.

- Target `.../mu_basecore-89034cbb/BaseTools/Source/C/bin/GenFw`:
  exists=True, size `335784` B (GENFW_SIZE=335784), exec=True
  (mode `0o100755`, exec bit set), magic_hex `7f454c46`
  (`b'\x7fELF'`), filetype_token `ELF`, ELF_class=2, ELF_data=1.
- Via expected symlink path
  `.../mu_basecore-8f10084c/BaseTools/Source/C/bin/GenFw`: identical —
  exists=True, size 335784, exec=True, magic `7f454c46`, ELF.
- `bin/` names after (13): `['BrotliCompress', 'DevicePath', 'EfiRom',
  'GenCrc32', 'GenFfs', 'GenFv', 'GenFw', 'GenSec', 'GenStm',
  'LzmaCompress', 'TianoCompress', 'VfrCompile', 'VolInfo']`.
- Sentinel after == before: `/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw`
  size 335744, sha256 `2055ecdee465e3e4c803c66fb3f0268c38bd0dc1c60c0e1b80e7350f12bb39bd`
  — untouched (COPY-ONLY sentinel verified).
- df after: free `9018683392` B (total 502393774080). Increase vs before
  reflects concurrent frees elsewhere, not this small build; recorded
  snapshot-only.
- HEAD via expected path after: `cfb93724a06ff86ff5ba971413368a7809ee42a5`;
  expected lexists=True, readlink `mu_basecore-89034cbb`.

## STATE

GenFw ready ≠ build approved (R09/FD12 separate go). Producing feed
`bin/GenFw` clears only the project script gate / bare-name GenFw lookup
(GENFW2 §2/§4); it does NOT by itself close the SCMDIAG class-(a)
GenFds-python failure. SCMDIAG class-a closed only when feed GenFds used
by actual build (not tested here) — no FD/edk2 build ran this lane, no
config edits. Binary KEPT in feed (target + symlink path); no cleanup
of feed artifacts.

## Harness

`scripts/test-genfw3.py` (stdlib): audit tokens (`335784` size token as
found, full HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5` token,
`2055ecdee465e3e4` sentinel prefix, `MAKE_RC=0`, `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`,
`7f454c46` ELF magic, `Finished building BaseTools C Tools with HOST_ARCH=X64`),
live re-checks (feed GenFw exists via target AND expected symlink paths,
size == 335784, exec bit asserted, magic bytes `\x7fELF` read ≤4KB,
HEAD via expected == `cfb93724a06ff86ff5ba971413368a7809ee42a5`,
readlink == `mu_basecore-89034cbb`, sentinel sha prefix, board prefix
`e2485a67`, df free ≥1500000000 printed/asserted live).
`--seed`: audit copied to `tmp/phase-genfw3/seed-audit.md`, size token
`335784` → `335785` in the copy, seeded verify must FAIL rc1; production
audit untouched (sha before/after), seed copy removed by harness.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-genfw3.py` | PASS rc0 | `logs/phase-genfw3-harness.log` |
| `nice -n 10 python3 scripts/test-genfw3.py --seed` | FAIL rc1 expected | `logs/phase-genfw3-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-genfw3-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-genfw3-seed-postclean.log` |

## Cleanup

Scratch only `tmp/phase-genfw3/`; deleted entirely, verified absent
(`logs/phase-genfw3-cleanup.log`, `SCRATCH_ABSENT_OK`). Binary KEPT in
feed — post-cleanup harness rerun PASS relies on it. Deliverables only:
this audit, `scripts/test-genfw3.py`, `logs/phase-genfw3-*.log`.
