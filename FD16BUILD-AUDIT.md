# FD16BUILD audit — FD15 stack MINUS trace patch (clean candidate: timer fix + merged9, no diagnostics): BUILD PASS, packed boot16

Lane FD16BUILD (the ONE build lane). Host-only, NO QEMU/emulation ever, no flash. Scratch ONLY `tmp/phase-fd16build/` (deleted at very end, verified absent). Caps: `MAKEFLAGS=-j2`, tmp EDK2 `-n 2`, `nice -n 10`. Python stdlib harness/pack only. Logs: `logs/phase-fd16build-*.log`.

**HEADLINE: FD16 BUILD PASS rc0 (ONE invocation, 00:01:16). FD 3145728 B sha256 `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d`; img `out/Mu-a71-boot16-fd16.img` 1564672 B sha256 `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`, embedded==FD byte-equal. Descriptor count 89, parsed `DXE Heap 0x9A917000+0x012E9000` count 1. Trace T01-T07 ALL ABSENT in FD (raw and decompressed inner FV), no sec-dxe-trace application anywhere, no overlay. CNT (el3-cnt-enable timer) tokens true in built tree, compiled from scratch tree. Merged9 AML byte-equal. Seclog NOT stacked.**

## Gate / prereq state (`logs/phase-fd16build-gate.log`)

Disk gate live pre-build: `disk_free=46740242432` >= 7441920000 PASS. `boot16_present_before=False`. MODE-A symlink `mu_basecore-8f10084c -> mu_basecore-89034cbb` untouched; stockxbl keeper 4194304 B sha `abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500` untouched; stage-drivers pin `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`; pack pin `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`; canonical FD `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` untouched.

Sibling script check: `scripts/build-fd14.sh` actual sha `9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95`, 18333 B, FUZZFIX6 present (fail-closed `required command missing` loop at lines 13-19, `STOP CHECK_ONLY_FAIL` rc1, no rc127 leak). That script was READ only — its embedded stack still includes trace, so FD16 used the copy-only preparation below instead. Live `scripts/fd-build-windows11.sh` sha unchanged `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`.

| Prereq | State |
|---|---|
| `patches/fd14-stack.patch` | 3473 B sha `1a789edc66446d1deee91579c170b56a7a2a0721e15bdc9ab65abf4eab20fe8c` |
| `patches/el3-cnt-enable.patch` | 809 B sha `408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2` |
| `patches/sec-dxe-trace.patch` | PRESENT on disk 2226 B sha `a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7` but NOT applied anywhere in FD16 build (see strip below) |
| `patches/memmap-heap-fix.patch` | 1282 B sha `aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975` |
| `patches/memmap-heap2-fix.patch` | 1445 B sha `490c5228162deac24f9289ba11ea617d21ef2dba57f5c84418aa42480510777f` |
| merged9 AML | on disk at `acpi/merged9/a71-merged9.aml` (path `acpi/merged9.aml` does NOT exist) 16327 B sha `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc`; DSL `acpi/merged9/a71-merged9.dsl` 161533 B sha `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` |

Feed files at gate (mu_basecore-89034cbb): Gcd.c `3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a`, DxeMain.c `3679d1a6fbf77411b6aec6d93ca33f92745a6c0e61c7ddd6192c3e42671332f9`, PrePiLib.c `ef2941bf0041fd4b01c53067c6c6bf208537e76c9a254fb6c002448268ae2574`.

## Stack actual (`logs/phase-fd16build-scriptdiff.log`, `logs/phase-fd16build-build.log`)

FD16 = canonical FD12 stack + fd14-stack script changes + el3-cnt-enable + merged9 AML/DSL + heap-fix/heap2, WITHOUT sec-dxe-trace. COPY-only throughout: live script never edited, `/home/signalss/a71/uefi` never edited, feed `mu_basecore-89034cbb` never patched in place.

1. Copy of canonical `scripts/fd-build-windows11.sh` in scratch stage, `patches/fd14-stack.patch` applied rc0, then trace stripped from the copy with per-anchor asserts: `PATCH_TRACE` var removed, `[ -f "$PATCH_TRACE" ]` gate removed, entire 9d block (apply_patch sec-dxe-trace + T01/T07 greps + TRACEPATCH1 comment) removed. Assert after strip: `sec-dxe-trace` absent, `PATCH_TRACE` absent, `T01 SEC` absent from workcopy (`trace_stripped_absent=True`, `trace_absent_in_workcopy=True`). No overlay tree created or used (build log `overlay_in_buildlog_count=0`, `sec-dxe-trace_in_buildlog_count=0`).
2. Tmp-copy edits (FD14/FD15 method): ROOT pin to project, `SCRATCH="$ROOT/tmp/phase-fd16build"` + guard whitelist only that path, merged9 DSL default (`acpi/merged9/a71-merged9.dsl`), EDK2 `-n 2` cap (own-line comment; trailing-comment continuation bug caught and fixed pre-build, `bash -n` rc0), final FD cp redirected to scratch `out-fd/SILICIUM_UEFI-fd16.fd`. Workcopy final sha `48eeab52ed5b1e289772e239f06ef4b0415971d87c881aa18b6f761be7403a79`.
3. Timer patch application per FD15 method, copy-based, ONE tree patched: `apply_patch el3-cnt-enable` in the workcopy patches ONLY the scratch rsync copy `$SCRATCH/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S` (canonical script `patch -p1 -d "$UEFI"`). No feed tree patched, no overlay. Build log proves scratch compilation: `Building ... /home/signalss/galaxy-a71-win11arm/tmp/phase-fd16build/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/PlatformSecLib.inf`, PACKAGES_PATH begins with scratch uefi (no overlay prefix).
4. Patch order in build log (`patch_order_idx=[2578, 2857, 3107, 3391, 3665] ordered=True`): heap-fix, heap2-fix, el3-cnt-enable, xhci-input, dwc3-host. Full canonical stack applied (windows-acpi, mu-sister-sync, fv-trim-fix, moorea-fixed, msa/fwregions/reserved/reserved2, gic-timer-fix, heap-fix literal `{"DXE Heap", 0x9A917000`, heap2 present+applied), `extracted 42 drivers, missing 0: none`, seclog-restore absent, STOP-v2 S1/S2/S3 absent. FVMAIN 99% (9232384 B total, 9230576 B used, 1808 B free); FVMAIN_COMPACT 52% (3145728 B total, 1641176 B used, 1504552 B free).

Invocation (ONE, rc0):

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES MERGED8_DSDT=/home/signalss/galaxy-a71-win11arm/acpi/merged9/a71-merged9.dsl bash tmp/phase-fd16build/stage/scripts/fd-build-windows11.sh > logs/phase-fd16build-build.log 2>&1
# BUILD_RC=0, - Done -, Build total time: 00:01:16
```

## Verify — PASS (`logs/phase-fd16build-verify.log`)

| Check | Result |
|---|---|
| FD size/sha | 3145728 B / `1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d` |
| Descriptor count | source 89, FD parse **89** @`0xc070` |
| Heap parsed | `DXE Heap` exact-name count 1 `0x9A917000+0x012E9000` @`0xc850`; raw Heap0=2 Upper=0 WLAN=1; `DXE Heap Upper` parsed absent (canonical 207 form) |
| Built-tree MemoryMapLib.c sha | `8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121` (same as FD12/FD13/FD14/FD15) |
| T01 `SEC heap-found` | **ABSENT rawFD=0 inner=0** |
| T02 `SEC DxeCore-load start` | **ABSENT rawFD=0 inner=0** |
| T03 `SEC DxeCore-load end` | **ABSENT rawFD=0 inner=0** |
| T04 `DxeCore entry` | **ABSENT rawFD=0 inner=0** |
| T05 `GCD init start` | **ABSENT rawFD=0 inner=0** |
| T06 `GCD add-loop end` | **ABSENT rawFD=0 inner=0** |
| T07 `pre-MemoryBaseAddress` | **ABSENT rawFD=0 inner=0** |
| CNT symbols | built-tree `PlatformHelper.S` tokens True (`cnthctl_el2`, `cntfrq_el0`, `19200000`); sha `2caf2056c6df35389b9c36490ed05b64c61224cae23d37e63d5ce0aec4dbb441`; compiled from scratch uefi tree per build log |
| Inner FV | LZMA FORMAT_ALONE header @raw `0x7a030`, decompressed 9232392 B sha `a6a29c24b164fa028cc16e9bc598d7b296e624acda6e93ffc7ac6842f12bc270` |
| DSDT | compiled 16327 B sha `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` **byte-equal to provided merged9 AML**, present in inner FV (`DSDT16_in_inner=True`) |

T01-T07 ALL ABSENT (raw or inner) = True. Built-tree Sec.c/PrePiLib.c/Gcd.c/DxeMain.c in scratch all carry zero trace tokens (Sec.c sha = live `9977edb1...`, feed-copy Gcd.c = divergent uefi-tree `8e26b8c3...` as in FD14, proving no trace patch touched even the scratch Mu_Basecore copies).

Sentinel-after (`logs/phase-fd16build-sentinel-after.log`): feed HEAD/symlink intact, feed 3 files sha == gate-pre (untouched), live uefi sentinels identical, canonical FD `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` untouched, live script `f047066b...` untouched, build-fd14.sh `9faf60ba...` untouched, stockxbl 4194304 B untouched, disk_free_after=42195423232.

## Pack — PASS rc0 (`logs/phase-fd16build-pack.log`)

```
python3 scripts/pack-bootimg.py --fd tmp/phase-fd16build/out-fd/SILICIUM_UEFI-fd16.fd --out out/Mu-a71-boot16-fd16.img --work-dir tmp/phase-fd16build/work-pack16
# PACK_RC=0
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot16-fd16.img` | **1564672 B** | **`daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a`** |

Embedded verify: header `ANDROID!` v1 kernel_size 1559078; gzip EOF, mtime `00000000`; plain 3146192 B = BootShim 464 byte-equal + FD **byte-equal** (`embedded_byte_equal=True`, `byte_equal=True`). OVERSIZE FLAG: 1564672 > 1533952 boot10 token.

## Delta vs FD15 — quoted actually (`logs/phase-fd16build-verify.log`)

- Raw FD vs FD15 embedded (FD15 FD sha `9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013`): **1162705 diff bytes** (equal length 3145728 B, 28 gap-64 ranges) — LZMA cascade downstream of the inner changes.
- Inner (decompressed FVMAIN, both 9232392 B) vs FD15 inner (sha `18bb2d4c3aa36ef713602bc685ba5e5c5ab6600cc292585c27f5fee438cb6055`): **118851 diff bytes in 70 gap-64 ranges**, composed of: trace removal shifting DxeCore code back to the pre-trace layout (big spans `0x2408-0x1c4eb`, `0x1f26c-0x24477` etc., mirror image of the FD15-vs-FD14 trace-insertion block), and the per-module RSDS/PDB70 GUID cascade (45 RSDS records in both, GUID bytes differ per-module lld xxHash64).
- Cross-check vs FD14 inner (sha `1cc8e437bab73e78891a7b1f4a844156d921e4c979bc08276bd15665113c89c8`): only **397 diff bytes in 47 ranges** = 44 RSDS/PDB span records + 3 single-byte scratch-path digits (`0x607504`, `0x77f264`, `0x854bf0`: `phase-fd16build` vs `phase-fd13build`). This proves FD16 inner == FD14-clean stack (same timer+merged9+heap stack, no trace) modulo GUID cascade + scratch path — i.e. delta vs FD15 is exactly trace removal + PDB GUID cascade, no silent change.
- Unchanged vs FD15: FD size 3145728 B, img size 1564672 B, descriptor count 89, heap parse `0x9A917000+0x012E9000`, Upper absent, WLAN/IPA segment addresses, built MemoryMapLib.c sha, merged9 AML byte-equal, CNT built-tree tokens, MODE-A feed symlink/HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5` intact, seclog absent, STOP-v2 absent.

## Harness

`scripts/test-fd16build.py` (stdlib): pinned FD/img sha+size, header v1, gzip/plain split, BootShim prefix, embedded FD byte-equal live re-verified against pinned FD sha256, descriptor parse ==89 with parsed `DXE Heap 0x9A917000+0x012E9000` count 1 + Upper absent + raw Heap0 2/Upper 0/WLAN 1, **T01-T07 bytes absent live in embedded FD raw AND in live-decompressed inner FV (LZMA FORMAT_ALONE scan)**, CNT built-tree token via verify log, gate/scriptdiff/build/verify/pack/sentinel-after/flash log evidence (disk gate, FUZZFIX6 state, trace-strip asserts, patch order heap-fix/heap2/el3-cnt before xhci, no sec-dxe-trace/no overlay in build log), merged9 AML byte-equal token, seclog absent, STOP-v2 absent, audit tokens, live sentinel/canonical/script pins, boot16 line live in flash table. Seed `--seed`: audit copy under `tmp/phase-fd16build/` with FD-sha token flipped must FAIL rc1; production untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd16build.py` | PASS rc0 pre-cleanup | `logs/phase-fd16build-harness.log` |
| `python3 scripts/test-fd16build.py --seed` | FAIL as required rc1 | `logs/phase-fd16build-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fd16build-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fd16build-seed-postclean.log` |

## Flash-sha table + dry-run gate test (REDIRECT, additive)

`scripts/flash-a71-boot.sh` known-sha table extended by ONE line (minimal edit, `bash -n` PASS):

| Basename | EXPECTED sha256 |
|---|---|
| `Mu-a71-boot16-fd16.img` | `daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a` |

Gate test (`logs/phase-fd16build-flash.log`, scratch synthetic PITs + stub `heimdall` in scratch `stubbin/` first on PATH; real heimdall never invoked):

- Synthetic valid PIT (`Partition Name: BOOT` + `Block Count: 16384`) + boot16 dry-run (default, no `--execute`): **rc0, gate PASS** — `parsed_int=16384`, `BOOT_bytes=parsed_int*4096=67108864`, `size_gate=PASS (1564672 <= 67108864)`, `sha_gate=KNOWN MATCH expected=daf48e92...c398a`, prints `heimdall flash --BOOT out/Mu-a71-boot16-fd16.img`, then `dry-run: nothing executed`. Stub marker absent after dry-run (`after dry-run stub_marker_absent=True`): the dry-run executed NOTHING, no heimdall call.
- Junk PIT (binary junk, no BOOT token) + boot16: **rc2** — `BOOT-SIZE-NOT-FOUND`, `REFUSE rc2: PIT gate failed (parser rc=2...)`, stub not called.
- Valid PIT + boot16 `--execute` WITHOUT `PITGO=1`: rc1 `REFUSE rc1: --execute requires env PITGO=1`, stub not called.
- Control: valid PIT + boot16 `--execute` with `PITGO=1`: rc0, `PITGO=1: executing.` then `STUB-HEIMDALL-CALLED args=flash --BOOT out/Mu-a71-boot16-fd16.img`, stub marker present — proves stub detection works and only the stub was run.

Harness asserts the boot16 table line live in `scripts/flash-a71-boot.sh` plus the flash-log tokens above. This lane flashes NOTHING: no device connection, no real `heimdall` execution.

## Cleanup

Scratch `tmp/phase-fd16build/` deleted entirely at very end, verified absent (`logs/phase-fd16build-cleanup.log`). Deliverables added this lane ONLY: `FD16BUILD-AUDIT.md`, `scripts/test-fd16build.py`, `scripts/flash-a71-boot.sh` (one-line table edit), `logs/phase-fd16build-*.log`, `out/Mu-a71-boot16-fd16.img`. Live canonical script, `scripts/build-fd14.sh`, canonical FD, original `/home/signalss/a71/uefi` tree, feed symlink `mu_basecore-8f10084c` and feed dir `mu_basecore-89034cbb`, `board.toml`, and `tmp/stockxbl/xbl.elf` untouched. COPY-only method throughout. No QEMU, no flash (stub-only control above).
