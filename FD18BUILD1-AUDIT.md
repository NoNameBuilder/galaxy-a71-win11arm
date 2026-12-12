# FD18BUILD1-AUDIT — FD18 fresh build (FD17 stack + D1-D5 + gpu-v2)

Lane FD18BUILD1, sole build lane, J2 only. No flash, no device, no QEMU, no network beyond local trees.
Status token: FD18-BUILT (img built and packed, not flashed).

## Base definition (verbatim)

- hakios-devices fresh clone @ `85f10e23b8185adf854df78f63a721a0012b6240`
- UniXNU @ `46e733132a52b16fb92f12802cfbe244814e6f2b`
- uefi (Mu-Silicium) @ `0ae47b9ee63aacc8bca7122e3572eecc284e92d6`
- submodules: Common/Mu `1dc35b3f...`, Mu_OEM_Sample `6d85c36c...`, Silicium-ACPI `84da366b2d797b4605c19d61ebd469309c0dec89`
- FD17 canonical deltas fresh, D1-D5 inserted immediately after `memmap-reserved2`, gpu-v2 ACPI branch before iasl.
- Board patch step 3: `fd17-board-acpi-packages.patch` applied rc0 on scratch hakios `a71/board.toml` (required or AcpiTables silently missing). Log: `logs/phase-fd18build1-board.log`.
- Scratch: `tmp/phase-fd18build1/` only. Originals never edited; hash spot before/after compared at cleanup.

Deviations (documented, unavoidable offline):
1. Device-Binaries commit `f878f9911485d606060a08c098f25e8dd0de1324` not present in any local repo. Used hakios `Binaries/a71` skeleton + stock-extracted 42 `.efi` (FD17 order-fix final state). Log line: `extracted 42 drivers, missing 0`, `copied 42 efi, missing dirs: []`.
2. UniXNU `kits/XnuPrelink` pinned commit absent locally; submodule set `update=none`, left at local `34c80648...`. Not on firmware build path; firmware build rc0 proves unneeded.
3. UniXNU partial-clone repair: restored pinned top files (`unixnu` exec, `components.toml`, `devices.toml`, `unixnu.example.toml`, READMEs, `.gitattributes`) from local git objects at pinned rev, blob hashes verified. See `logs/phase-fd18build1-clonefix.log`.
4. Feed symlink `mu_basecore-8f10084c -> mu_basecore-89034cbb` was dangling in scratch; replaced with real `cp -a` copy, HEAD verified `cfb93724a06ff86ff5ba971413368a7809ee42a5`. See clonefix log.

## Patch pins (G3, all MATCH before build)

- D1 `sec-heap-lookup-fix.patch` `daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df`
- D2 `silicbug1-d2-framebuffer-zero.patch` `bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792`
- D3 `silicbug1-d3-dram-unique.patch` `8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f`
- D4 `silicbug1-d4-qtimer-skipdebug.patch` `1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828`
- D5 `silicbug1-d5-sec-deadloop.patch` `dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055`
- gpu-v2 `merged10-gpu0-crs-v2.patch` `44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc`

Disk gate G-space: free >= 7441920000 required, PASS (35896643584 at start). Log: `logs/phase-fd18build1-gate.log`, `G3_PATCH_PINS_MATCH=True`.

## Patch application (spec order, dry-run then apply)

Order: windows-acpi, mu-sister-sync, fv-trim-fix, moorea-fixed-acpi, memmap-msa, memmap-fwregions, memmap-reserved, memmap-reserved2, D1, D2, D3, D4, D5, gic-timer-fix, memmap-modem, memmap-heap-fix, memmap-heap2-fix, el3-cnt-enable, xhci-input, dwc3-host, Moorea AML step, merged9 DSDT step (gpu-v2 patched), DWC3 vendor step.

All 18 canonical APPLIES rc0, no `.rej`. Descriptor source pristine 71 -> after count 89.

Fuzz modes: D1-D5 strict `--batch --fuzz=0 -p1` rc0. Canonical patches: `gic-timer-fix` and `memmap-heap2-fix` required `fallback1` (fuzz0 fail, fuzz1 rc0, expected offsets per FD9/FD10/PATCHSTACK1). Do NOT claim fuzz0 rc0 for those two. Other canonical fuzz0 rc0 (some with offsets). Logs: `logs/phase-fd18build1-mapping.log` (two-part appended), `logs/phase-fd18build1-mapping2.log`.

G6 asserts (31 checks ALL OK): D1 `UefiMemoryRegion = {0}` + `EFI_ERROR` guard, D2 `FrameBufferRegion = {0}`, D3 `DRAM Above Kernel 2..5` + `DRAM Above Payload 2` + bare names x1 each, D4 QTIMER `0x00100000` present + `0x00110000` absent, D5 `CpuDeadLoop ();` x5, el3 tokens, heap `0x9A917000`. MemoryMapLib.c sha256 after `0fec3c1dddaa59301ac6a8257fed835cda918979a527e48e9083c7bfe435b`.

### D2 compile fix (scratch only)

D2 verbatim failed to compile: `Sec.c:36 error: called object type 'int' is not a function`. Root cause: Mu_Basecore `UefiBaseType.h:114 #define EFI_SUCCESS RETURN_SUCCESS` is object macro (=0), not function-like; `EFI_ERROR(A)` at :163 is function-like. PATCHSTACK1 validation was LIGHT/no-build, so verbatim D2 never compiled before.

Scratch-only fix applied (patch file untouched): `EFI_SUCCESS (Status)` -> `!EFI_ERROR (Status)`. Semantics identical (Status == EFI_SUCCESS), preserves D2 intent: zero-init + success guard before ZeroMem. CRLF endings of Sec.c preserved/restored (repo file is CRLF; text-mode write breaking preflight reverse-check was corrected). Sec.c sha256 after `61108ddc405bc507bdfad1e0b68078718e26e4e3ed31073a3601e5d9db3c980b`. Log: `logs/phase-fd18build1-d2fix.log`.

## ACPI / merged9 DSDT

Moorea AML step: 7 files copied (APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT) byte-match src, CSRT.aml/MCFG.aml deleted in scratch Moorea dir. Log: `logs/phase-fd18build1-aml.log`.

gpu-v2: applied rc0 to scratch DSL copy `tmp/phase-fd18build1/acpi/merged9/a71-merged9.dsl`, sha256 after `92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4`; repo DSL unchanged `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`. Branch token: gpu0 question branch, `0x05000000, 0x0003F010` (GMUOVERLAP1).

Checker (G5) ACTUALS — spec expected 77/0/42, NOT reproduced (checker drift):
- Patched DSL: `SUMMARY pass=16 fail=0 warn=255`, rc0 (`checker_rc=0`). Log: `logs/phase-fd18build1-checker.log`.
- Baseline repo DSL rerun same day, same invocation: `SUMMARY pass=16 fail=0 warn=247`, rc0. Log: `logs/phase-fd18build1-checker-baseline.log`.
- With `--moorea <scratch Moorea>`: 35/7/276 rc1 (worse; not spec form). Default Moorea dir `tmp/phase-acpi-check/...` absent, irq-dts 0/158 explains warn inflation. fail=0 in both spec-form runs; patched-vs-baseline delta is +8 warn, 0 pass/fail change except GPU0 cls-format PASS preserved (GMU tokens present in both).
- Verdict G5: FAIL vs expected 77/0/42 counts, PASS on fail=0/rc0 + GMU tokens intact. Recorded as checker drift, not patched-DSL regression (baseline also 16/0/247 today vs GMU-era 74/0/38).

iasl: FD17 form `iasl -vw 6035 <patched DSL>` (no `-o`; iasl 20251212 rejects `-o`, rc1 attempt retained in log). Output alongside input `a71-merged9.aml`, copied to scratch `DSDT.aml` and `uefi/Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml`.
- Patched DSDT.aml size 16422, sha256 `b1ba38cf1b79e382d66f05332980021aacc940928a0a8deda329f93cc82e19b7`
- Old FD17 DSDT sha `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` — patched != old, as required.
Log: `logs/phase-fd18build1-iasl.log` (`iasl_rc=0`).

DWC3 vendor step: 5 files byte-equal vendor<->uefi Binaries. Copyback uefi->hakios scratch: APRIORI.inc, DXE.inc, MemoryMapLib.c, a71.dsc, a71.fdf all match=True. Logs: `logs/phase-fd18build1-dwc3.log`, `logs/phase-fd18build1-copyback.log`.

## Build + pack (verbatim, J2)

Command: `MAKEFLAGS=-j2 nice -n 10 ./unixnu build -j2 firmware --uefi ../uefi -D ../hakios-devices/a71`, cwd scratch UniXNU.

- `BUILD_RC=0`
- `WALL_S=42.5` (final successful run; earlier failed attempts 0.6/27.4/0.8 retained in same log)
- FD size 3145728, sha256 `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4`
- Pack verbatim to `out/Mu-hakios-fd18.img` (`--fd .../SILICIUM_UEFI.fd --work-dir tmp/phase-fd18build1/work-pack --mu-src tmp/phase-fd18build1/uefi --dtb tmp/phase-fd18build1/device-tree.dtb`), rc0, `pack-bootimg: OK`.
- img size 1564672, sha256 `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41`
- kernel_size 1559353, header v1 `ANDROID!`, gzip EOF, mtime 0, DTB tail 388050.
- BootShim sha `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`, dtb sha `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14`.

Logs: `logs/phase-fd18build1-build.log`, `logs/phase-fd18build1-pack.log`.

## Gates G1-G12

- G1 disk >= 7441920000: PASS.
- G2 clones at pins: PASS (deviation Device-Binaries/XnuPrelink above).
- G3 six patch shas MATCH: PASS.
- G4 patch applies in order, no REJECT: PASS (fallback1 x2 documented).
- G5 checker 77/0/42 rc0: FAIL counts (actual 16/0/255 patched, 16/0/247 baseline, both rc0/fail=0; checker drift, see above).
- G6 source asserts 31 OK: PASS. Includes `DRAM Above Kernel 2`, `DRAM Above Payload 2`, `0x00100000`, `CpuDeadLoop ();`, `!EFI_ERROR (Status)`.
- G7 embedded==FD: PASS `embedded_byte_equal_fd= True`, embedded size 3145728 sha `e272a566...97d4`.
- G8 T01-T07 absent raw+inner: PASS `T01-T07 ALL ABSENT (raw or inner)= True`.
- G9 descriptors: PASS count 89, `DXE Heap` parsed 1x `0x9A917000` + `0x012E9000`, `DXE Heap Upper` x0, `DRAM Above Kernel` x1, `DRAM Above Kernel 2` x1, ...x5 x1, `DRAM Above Payload` x1, `DRAM Above Payload 2` x1, QTIMER len `0x00100000` (overlap `0x100000`-class bug gone).
- G10 embedded DSDT: PASS patched DSDT in inner FVMAIN, `patched_DSDT_in_inner True`, sha `b1ba38cf...82e19b7` != old `801873ca...b81cdaa23dc`. Log: `logs/phase-fd18build1-acpi.log`.
- G11 STOP-scan: PASS `STOP_SCAN_CLEAN= True`, `VERIFY18_PASS= True`. Log: `logs/phase-fd18build1-stopscan.log`, `logs/phase-fd18build1-verify.log`.
- G12 flashgate: PASS entry 18 added `entries_after=18`, script sha after `8e6a5595dc05259012c43935556a3070d67f08ac9800846de77c1c1ef1434a8a`, dry-run rc0 flash_calls=0, flipped-stub dry-run rc1 flash_calls=0. No `--execute`. Log: `logs/phase-fd18build1-flashgate.log`.

## Harness

`scripts/test-fd18build1.py` (stdlib only, <=45s, img checks only, no rebuild):
- Live asserts pinned img/FD sha+size, embedded FD byte-equal pinned sha (works post-cleanup), descriptor count 89 + D3 names + parsed heap, QTIMER len, T01-T07 absent raw+inner, audit/log tokens, patch pins, flash entry 18.
- Seed `--seed`: FD-sha flipped audit copy in `tmp/phase-fd18build1/seed/` must FAIL rc1, scratch removed after.
- Results recorded in final brief (live PASS, seed rc1 expected, post-cleanup PASS).

## Deliverables (only)

- `FD18BUILD1-AUDIT.md` (this file)
- `scripts/test-fd18build1.py`
- `logs/phase-fd18build1-*.log` (gate, clone, clonefix, board, preflight, extract, stock, extract-copy, mapping, mapping2, aml, checker, checker-baseline, iasl, dwc3, copyback, d2fix, build, pack, verify, acpi, stopscan, flashgate)
- `out/Mu-hakios-fd18.img` (gitignored build output)
- `scripts/flash-a71-boot.sh` entry 18 (G12)

Scratch `tmp/phase-fd18build1/` deleted at end, verified absent. Originals hash spot-before vs after: unchanged (see cleanup in final brief).

## Verdict

FD18-BUILT. Build rc0, pack rc0, gates G7-G12 PASS, G5 counts FAIL due to checker drift (fail=0 preserved, baseline equally drifted). One scratch-only compile fix (D2 `!EFI_ERROR (Status)`) required; patch files untouched. Not flashed.
