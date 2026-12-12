# FD14BUILD audit — FD13 exact stack + fd14-stack (COPY-only) + sec-dxe-trace + el3-cnt-enable + merged9: BUILD PASS, packed boot14

Lane FD13BUILD continued (same lane, sequential). Host-only, NO QEMU/emulation, no flash. Scratch `tmp/phase-fd13build/` (reused, cleaned at very end). Caps unchanged: `MAKEFLAGS=-j2`, tmp EDK2 `-n 2`, `nice -n 10`. Logs: `logs/phase-fd13build-fd14-*.log`. FD13 completed first (see `FD13BUILD-AUDIT.md`: harness PASS, seed rc1, cleanup verified, then FD14).

**HEADLINE: FD14 BUILD PASS rc0 (ONE invocation, 00:00:36), packed. FD 3145728 B sha256 `2f65c4ed08c7c5e3983875962889b2531e92aa52b38e2c6122fbd8045cdc4887`; img `out/Mu-a71-boot14-fd14.img` 1564672 B sha256 `f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51`, embedded==FD byte-equal. Descriptor count 89 both methods, parsed `DXE Heap 0x9A917000+0x012E9000`. Trace: T01/T02 PRESENT in FD bytes; T03-T07 ABSENT (feed-compile finding below).**

## Prerequisite states — ALL present (`logs/phase-fd13build-fd14-gate.log`)

| Prereq | State |
|---|---|
| `patches/sec-dxe-trace.patch` | PRESENT 2226 B sha `a995134cb7104d9d39de6f3b13e4e54fe098f96b63ea1fcdfa006d84fc188fd7` |
| `patches/el3-cnt-enable.patch` | PRESENT 809 B sha `408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2` |
| `patches/fd14-stack.patch` | PRESENT 3473 B sha `1a789edc66446d1deee91579c170b56a7a2a0721e15bdc9ab65abf4eab20fe8c` |
| merged9 AML | PRESENT `acpi/merged9/a71-merged9.aml` 16327 B sha `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` (+ `.dsl` 161533 B sha `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`); iasl `/usr/bin/iasl` available, provided AML used via DSL env (compiled byte-equal, below) |
| live df >=7441920000 | PASS — `disk_free=47319916544` at gate |
| FD13 deliverables | PRESENT (`FD13BUILD-AUDIT.md`, boot13 img sha `704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be`) |
| boot14 collision | `boot14_present_before=False` |

Feed MODE-A symlink intact (`mu_basecore-8f10084c -> mu_basecore-89034cbb`, HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`); stockxbl keeper 4194304 B untouched; stage-drivers pin `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`; pack pin `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`.

## Stack actual

**fd14-stack applied to a COPY only — live script NEVER edited.** `patches/fd14-stack.patch` applied (`patch -p1`, rc0, `bash_n PASS`) to `tmp/phase-fd13build/scripts/fd-build-windows11.sh` copy (`logs/phase-fd13build-fd14-scriptdiff.log`: +PATCH_TRACE/PATCH_CNT vars, +existence fails, 9d `apply_patch sec-dxe-trace`, 9e `apply_patch el3-cnt-enable` after heap-fix/heap2, merged9 default DSL, windows14 output lines). Tmp-copy edits on top (FD13 method): ROOT pin, SCRATCH=`$ROOT/tmp/phase-fd13build`, guard whitelist, EDK2 `-n 2` cap comment, final FD cp to scratch `out-fd/SILICIUM_UEFI-fd14.fd`. Live `scripts/fd-build-windows11.sh` sha unchanged `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`. ZERO omissions vs FD13: 207 fwregions, 208, 209, heap-fix literal, heap2 present+applied; seclog-restore NOT stacked (absent). Patch order in build log (`patch_order_idx=[2578, 2857, 3223, 3470, 3754, 4028] ordered=True`): heap-fix, heap2-fix, sec-dxe-trace (9d), el3-cnt-enable (9e), xhci, dwc3. Mode: `MERGED8_DSDT=acpi/merged9/a71-merged9.dsl` env (merged9 replacing merged8; merged8 `.dsl` exists, no `.aml`). Build tokens: windows-acpi, mu-sister-sync, memmap-msa/fwregions/reserved/reserved2/heap-fix/heap2 all applied, `extracted 42 drivers, missing 0: none`, MODE-A `EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools`, STOP-v2 S1/S2/S3 absent (`logs/phase-fd13build-fd14-verify.log`). FVMAIN 99% (9232384 B total, 9230576 B used, 1808 B free — FD13 used 9230608 B, -32 B); FVMAIN_COMPACT 52% (3145728 B total, 1641248 B used, 1504480 B free). DSDT: compiled `16327 bytes 301 opcodes 695 named objects`; scratch `DSDT.aml` sha `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` **byte-equal to provided merged9 AML**, present in inner FV (`inInner14=True`; raw FD compressed, `inFD14=False` expected). FD13 DSDT was 16357 B compiled from merged8 DSL (-30 B vs merged9).

Invocation (ONE, rc0):

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES MERGED8_DSDT=/home/signalss/galaxy-a71-win11arm/acpi/merged9/a71-merged9.dsl bash tmp/phase-fd13build/fd-build-fd14.sh > logs/phase-fd13build-fd14-build.log 2>&1
# BUILD_RC=0, - Done -, Build total time: 00:00:36
```

## Verify — descriptor/heap PASS; trace PARTIAL (load-bearing finding)

`logs/phase-fd13build-fd14-verify.log`:

| Check | Result |
|---|---|
| FD size/sha | 3145728 B / `2f65c4ed08c7c5e3983875962889b2531e92aa52b38e2c6122fbd8045cdc4887` |
| Descriptor count | source 89, FD parse **89** (>=89 expect; actual 89) @`0xc070` |
| Heap parsed | `DXE Heap` exact-name count 1 `0x9A917000+0x012E9000` @`0xc850`; raw Heap0=2 Upper=0 WLAN=1; `DXE Heap Upper` parsed absent (canonical 207 form) |
| Built-tree MemoryMapLib.c sha | `8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121` (same as FD12/FD13) |
| T01 `SEC heap-found` | **PRESENT rawFD=1** @`0xb328` (inner=0 — SEC FV outside LZMA inner FVMAIN), FD13 raw=0 |
| T02 `SEC DxeCore-load start` | **PRESENT rawFD=1** @`0xb1f0`, FD13 raw=0 |
| T03 `SEC DxeCore-load end` | **ABSENT raw=0 inner=0** |
| T04 `DxeCore entry` | **ABSENT raw=0 inner=0** |
| T05 `GCD init start` | **ABSENT raw=0 inner=0** |
| T06 `GCD add-loop end` | **ABSENT raw=0 inner=0** |
| T07 `pre-MemoryBaseAddress` | **ABSENT raw=0 inner=0** |
| CNT symbols | built-tree `PlatformHelper.S` tokens True (`cnthctl_el2`, `cntfrq_el0`, `19200000`); FD string counts 0 (expected — assembler mnemonics compile to opcodes, no string form); compiled from scratch `Silicon/Qualcomm/.../PlatformHelper.S` per build log |

**Feed-compile finding (why T03-T07 absent):** sec-dxe-trace hunks for `PrePiLib.c`/`DxeMain.c`/`Gcd.c` patch the scratch `Mu_Basecore/` copy (build token `PATCH sec-dxe-trace applied present=True`, built-tree source tokens True), but MODE-A single-root (Gate 8) compiles those three files from the feed path `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/...`, not the scratch copy (build-log compile lines quoted in verify log). `Sec.c` (T01/T02) lives under scratch `Silicon/Silicium` in PACKAGES_PATH, so T01/T02 landed. T03-T07 would require stacking the same hunks against the feed tree or a packages-path Mu root — NOT done this lane (feed symlink/tree read-only per brief). Stated plainly: FD14 trace coverage is T01/T02 only.

Sentinel-after (`logs/phase-fd13build-fd14-sentinel-after.log`): 6 pins identical, canonical FD `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`, live script `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` untouched, feed HEAD/symlink intact, stockxbl 4194304 B, disk_free_after=46314352640.

## Pack — PASS rc0 (`logs/phase-fd13build-fd14-pack.log`)

```
python3 scripts/pack-bootimg.py --fd tmp/phase-fd13build/out-fd/SILICIUM_UEFI-fd14.fd --out out/Mu-a71-boot14-fd14.img --work-dir tmp/phase-fd13build/work-pack14
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot14-fd14.img` | **1564672 B** | **`f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51`** |

Embedded verify: header `ANDROID!` v1 kernel_size 1559244; gzip EOF mtime `00000000`; plain 3146192 B = BootShim 464 byte-equal + FD **byte-equal** (`byte_equal_to_built=True`, sha `2f65c4ed08c7c5e3983875962889b2531e92aa52b38e2c6122fbd8045cdc4887`). OVERSIZE FLAG: 1564672 > 1533952 boot10 token.

## Delta vs FD13 / FD12 — recorded honestly

- Raw FD vs FD13 embedded (FD13 FD sha `9e56c15337c499b613d9ef5f4833b430d03531ceca846c5b74ef7b45e5600991`): **1089229 diff bytes** (equal length 3145728 B). Raw vs FD12 additionally includes FD13 LZMA cascade.
- Inner (decompressed FVMAIN, both 9232392 B) vs FD13: **865161 diff bytes**, 2731 gap-64 ranges, first ranges RSDS GUID (`0x3c708`) then layout-shift block from `0x6c8800` (`0x6c8800-0x6c8804`, `0x6c884c-0x6c8876`, `0x6ca107-0x6cccf5`, `0x6ccd60-0x6d08ab`). Vs FD12 inner: 865495 bytes. Causes (all expected from FD14 stack, no silent change): merged9 DSDT content/size (16327 B AML vs FD13 compiled 16357 B) shifts FVMAIN layout downstream; sec-dxe-trace Sec.c code (T01/T02 strings @raw `0xb1f0/0xb328`); el3-cnt-enable PlatformHelper.S opcodes; per-module RSDS PDB70 GUID bytes (lld xxHash64 class as in FD13 audit); scratch-path/date digit bytes were FD13-vs-FD12 only (same scratch path here, date may differ by build day).
- Unchanged vs FD13/FD12: FD size 3145728 B, img size 1564672 B, descriptor count 89, heap parse `0x9A917000+0x012E9000`, Upper absent, WLAN/IPA segment addresses, built MemoryMapLib.c sha, patch stack apart from +9d/+9e/merged9, MODE-A feed, seclog absent.

## Harness

`scripts/test-fd14build.py` (stdlib): pinned FD/img sha+size, header v1, gzip/plain split, BootShim prefix, embedded FD byte-equal live re-verified against pinned FD sha256, descriptor parse ==89 with parsed `DXE Heap 0x9A917000+0x012E9000` count 1 + Upper absent + raw Heap0 2/Upper 0/WLAN 1, T01/T02 trace tokens PRESENT live in embedded FD + T03-T07 absent (feed-compile finding token in verify log), CNT built-tree token via verify log, gate/scriptdiff/build/verify/pack/sentinel-after log evidence, patch order 9d/9e after heap-fix/heap2, merged9 AML byte-equal token, seclog absent, STOP-v2 absent, audit tokens, live sentinel/canonical/script pins. Seed `--seed`: audit copy under `tmp/phase-fd13build/` with FD-sha token flipped must FAIL rc1; production untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd14build.py` | PASS rc0 pre-cleanup | `logs/phase-fd13build-fd14-harness.log` |
| `python3 scripts/test-fd14build.py --seed` | FAIL as required rc1 | `logs/phase-fd13build-fd14-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fd13build-fd14-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fd13build-fd14-seed-postclean.log` |

## Cleanup

Scratch `tmp/phase-fd13build/` deleted entirely at very end, verified absent (`logs/phase-fd13build-fd14-cleanup.log`); `tmp/phase-health299` verified absent; feeds + `tmp/stockxbl` KEPT. Deliverables added this lane: `FD14BUILD-AUDIT.md`, `scripts/test-fd14build.py`, `logs/phase-fd13build-fd14-*.log`, `out/Mu-a71-boot14-fd14.img` (FD13 deliverables kept). Live script, canonical FD, original tree, feed symlink untouched. No QEMU, no flash. Trace coverage caveat: T03-T07 absent in FD14 bytes (feed-compile, above) — device run would show T01/T02 only.
