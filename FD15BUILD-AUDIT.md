# FD15BUILD audit — FD14 exact stack rebuilt with sec-dxe-trace ACTUALLY compiled (T01-T07 all present): BUILD PASS, packed boot15

Lane FD15BUILD (the ONE build lane). Host-only, NO QEMU/emulation ever, no flash. Scratch ONLY `tmp/phase-fd15build/` (deleted at very end, verified absent). Caps: `MAKEFLAGS=-j2`, tmp EDK2 `-n 2`, `nice -n 10`. Logs: `logs/phase-fd15build-*.log`.

**HEADLINE: FD15 BUILD PASS rc0 (ONE invocation, 00:00:48). FD 3145728 B sha256 `9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013`; img `out/Mu-a71-boot15-fd15.img` 1564672 B sha256 `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`, embedded==FD byte-equal. Descriptor count 89 both methods, parsed `DXE Heap 0x9A917000+0x012E9000` count 1. Trace T01-T07 ALL PRESENT in FD15 (T01/T02/T03 raw, T04-T07 in decompressed inner FV). CNT tokens true in built tree. Seclog NOT stacked (FD13 decision: seclog kills FB — do NOT stack seclog).**

## STEP 1 — Diagnose: why T03-T07 did not compile in FD14 (`logs/phase-fd15build-diagnose.log`)

Root cause named: **feed-compile / wrong-tree patch.** The FD14 stack (`patches/fd14-stack.patch`, COPY-only) applies `sec-dxe-trace` with `patch -p1 -d $UEFI`, where `$UEFI` is the scratch rsync copy of `/home/signalss/a71/uefi` (canonical `scripts/fd-build-windows11.sh` line 159 `rsync -a ... "$SRC/" "$UEFI/"`). Its `Mu_Basecore/*` hunks therefore land in `$UEFI/Mu_Basecore/*`. But `$UEFI/Mu_Basecore` is NOT a PACKAGES_PATH root. Canonical line 298 sets `PACKAGES_PATH="$UEFI:$UEFI/Platforms/Samsung:$UEFI/Common/Mu:$UEFI/Common/Mu_OEM_Sample:$MU_EDK2_DIR:$UEFI/Silicon/Qualcomm:$UEFI/Silicon/Silicium:$UEFI/Silicium-ACPI:..."` with `MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (MODE-A symlink -> `mu_basecore-89034cbb`, HEAD `cfb93724a06ff86ff5ba971413368a7809ee42a5`) from `config/a71.env`. EDK2 `MultipleWorkspace.join` checks `$WORKSPACE` then each PACKAGES_PATH root for `<relpath>`; `$UEFI/MdeModulePkg/...` and `$UEFI/EmbeddedPkg/...` do not exist (they are under `$UEFI/Mu_Basecore/`), so `MdeModulePkg/Core/Dxe/DxeMain.inf` and `EmbeddedPkg/Library/PrePiLib/PrePiLib.inf` resolve under the feed root.

Quoted evidence (FD14 build log `logs/phase-fd13build-fd14-build.log`): line 47-49 `patching file Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c`, `.../MdeModulePkg/Core/Dxe/Gcd/Gcd.c`, `.../DxeMain.c` (scratch tree patched); line 425 `PACKAGES_PATH = .../tmp/phase-fd13build/uefi:...:/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c:...` (no `Mu_Basecore` root); line 756 `Building ... /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/EmbeddedPkg/Library/PrePiLib/PrePiLib.inf [AARCH64]`; line 1571 `Building ... /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg/Core/Dxe/DxeMain.inf [AARCH64]`. `Sec.c` (T01/T02) resolves via the `$UEFI/Silicon/Silicium` root, so T01/T02 landed in FD14 and T03-T07 did not.

Patched-vs-compiled copies (live, read-only measured at FD15 gate):

| File | Patched-in-FD14 tree (`/home/signalss/a71/uefi/...`, rsynced to scratch) | Compiled-in-FD14 tree (feed `mu_basecore-89034cbb` via symlink `mu_basecore-8f10084c`) |
|---|---|---|
| `Sec/Sec.c` (T01/T02) | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` 5158 B mtime 1797001688 sha `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` — compiled from scratch copy | n/a (SiliciumPkg only in uefi tree) |
| `EmbeddedPkg/Library/PrePiLib/PrePiLib.c` (T03) | `/home/signalss/a71/uefi/Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c` 6224 B mtime 1796769239 sha `ef2941bf0041fd4b01c53067c6c6bf208537e76c9a254fb6c002448268ae2574` | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/EmbeddedPkg/Library/PrePiLib/PrePiLib.c` 6224 B mtime 1797030915 sha `ef2941bf0041fd4b01c53067c6c6bf208537e76c9a254fb6c002448268ae2574` (identical bytes) |
| `MdeModulePkg/Core/Dxe/Gcd/Gcd.c` (T05/T06) | `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c` 105606 B mtime 1797002337 sha `8e26b8c35c764b7d72039f9a1a4835b5da694c8dde662b05bd08b5d956bc5fb2` | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Core/Dxe/Gcd/Gcd.c` 95731 B mtime 1797030916 sha `3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a` (DIVERGENT version) |
| `MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c` (T04/T07) | `/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c` 38152 B mtime 1796769239 sha `3679d1a6fbf77411b6aec6d93ca33f92745a6c0e61c7ddd6192c3e42671332f9` | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c` 38152 B mtime 1797030916 sha `3679d1a6fbf77411b6aec6d93ca33f92745a6c0e61c7ddd6192c3e42671332f9` (identical bytes) |

Note the Gcd.c divergence: had `$UEFI/Mu_Basecore` been put on PACKAGES_PATH, the compiled Gcd.c would silently have become the divergent uefi-tree version (105606 B) instead of the feed version FD13/FD14 actually used (95731 B). FD15 therefore does NOT do that; it patches copies of the feed files (the actually-compiled versions).

## STEP 2 — FD15 build: FD14 stack EXACT + trace applied to the tree that compiles (copy-based)

Method (`logs/phase-fd15build-overlay.log`, `logs/phase-fd15build-scriptdiff.log`):

1. Overlay (copy-based, feed NEVER patched in place): `cp` feed `MdeModulePkg` + `EmbeddedPkg` (the actually-compiled packages) to scratch `tmp/phase-fd15build/overlay/`. Split `patches/sec-dxe-trace.patch` byte-preserving (CRLF kept) to its `Mu_Basecore/*` sections only (`overlay-trace.patch` 1600 B sha `adce1cecce753578f946edffdfd85e4b56a6ce983d2cbdab616b7bd05c5a7145`), applied `patch --batch -p2 -d overlay` rc0: PrePiLib.c exact, DxeMain.c exact, Gcd.c Hunk #1 succeeded at 2604 (offset -273 lines), Hunk #2 succeeded at 2740 (offset -277 lines) — i.e. the hunks target the FEED Gcd.c (2920 lines) correctly, not the divergent uefi Mu_Basecore Gcd.c. Overlay tokens: T03 `EmbeddedPkg/Library/PrePiLib/PrePiLib.c:153`, T04 `DxeMain.c:252`, T05 `Gcd.c:2607`, T06 `Gcd.c:2743`, T07 `DxeMain.c:325`. Feed files after overlay patch: sha unchanged (`3679d1a6...`, `3d82f7ff...`, `ef2941bf...`), no T-tokens — feed `mu_basecore-89034cbb` untouched.
2. Script copy (COPY-only, live script NEVER edited): canonical `scripts/fd-build-windows11.sh` copied into scratch, `patches/fd14-stack.patch` applied to the copy rc0 (`bash -n` PASS), then FD14 tmp-copy edits with per-anchor asserts (ROOT pin, `SCRATCH="$ROOT/tmp/phase-fd15build"` + guard whitelist only that path, EDK2 `-n 2` cap comment + `-n 2`, final FD cp to scratch `out-fd/SILICIUM_UEFI-fd15.fd`) plus ONE FD15 edit: PACKAGES_PATH prepend, `export PACKAGES_PATH="$SCRATCH/overlay:$UEFI:...` (anchor count 1). Zero omissions vs FD14/FD13: 207 fwregions, 208, 209, heap-fix literal `{"DXE Heap", 0x9A917000`, heap2 present+applied, 9d sec-dxe-trace and 9e el3-cnt-enable after heap2 (lines 242/247, before xhci 252), merged9 DSL default via env below, seclog-restore absent. Live `scripts/fd-build-windows11.sh` sha unchanged `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`. MODE-A symlink `mu_basecore-8f10084c -> mu_basecore-89034cbb` untouched (no repoint/delete/`board.toml` edit); EDK_TOOLS_PATH still feed BaseTools.
3. The canonical 9d step still also patches the scratch uefi copy (Sec.c T01/T02 are compiled from there, and its inert `Mu_Basecore` hunks are harmless) — FD14 stack kept EXACT, overlay is the additional copy-based application to the actually-compiled tree.

Disk gate live pre-build: `disk_free=47287332864` >= 7441920000 PASS (`logs/phase-fd15build-gate.log`); `boot15_present_before=False`; prereqs present (sec-dxe-trace `a995134c...8fd7`, el3-cnt-enable `408a7a2b...00a2`, fd14-stack `1a789edc...fe8c`, merged9 AML `801873ca...a23dc`); stockxbl keeper 4194304 B sha `abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500` untouched; stage-drivers pin `9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5`; pack pin `d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a`.

Invocation (ONE, rc0):

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES MERGED8_DSDT=/home/signalss/galaxy-a71-win11arm/acpi/merged9/a71-merged9.dsl bash tmp/phase-fd15build/fd-build-fd15.sh > logs/phase-fd15build-build.log 2>&1
# BUILD_RC=0, - Done -, Build total time: 00:00:48
```

Build-log proof the overlay is the compiled tree: `PACKAGES_PATH    = /home/signalss/galaxy-a71-win11arm/tmp/phase-fd15build/overlay:...` (overlay first); `Building ... /home/signalss/galaxy-a71-win11arm/tmp/phase-fd15build/overlay/EmbeddedPkg/Library/PrePiLib/PrePiLib.inf` (line 668) and `.../overlay/MdeModulePkg/Core/Dxe/DxeMain.inf` (line 1380); overlay Building counts MdeModulePkg 59 / EmbeddedPkg 11, feed MdeModulePkg 0. Patch order in build log (`[2578, 2857, 3223, 3470, 3754, 4028]` ordered=True): heap-fix, heap2-fix, sec-dxe-trace (9d), el3-cnt-enable (9e), xhci, dwc3. `extracted 42 drivers, missing 0: none`. STOP-v2 S1/S2/S3 absent. FVMAIN 99% (9232384 B total, 9230576 B used, 1808 B free — same as FD14); FVMAIN_COMPACT 52% (3145728 B total, 1641208 B used, 1504520 B free; FD14 used 1641248 B).

## Verify — PASS (`logs/phase-fd15build-verify.log`)

| Check | Result |
|---|---|
| FD size/sha | 3145728 B / `9d5cf2e455a7e1f07b32208293245c763fde8f988ebe49b7329324d558815013` |
| Descriptor count | source 89, FD parse **89** @`0xc070` |
| Heap parsed | `DXE Heap` exact-name count 1 `0x9A917000+0x012E9000` @`0xc850`; raw Heap0=2 Upper=0 WLAN=1; `DXE Heap Upper` parsed absent (canonical 207 form) |
| Built-tree MemoryMapLib.c sha | `8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121` (same as FD12/FD13/FD14) |
| T01 `SEC heap-found` | **PRESENT rawFD=1** @`0xb328` inner=0 (SEC FV outside LZMA inner) |
| T02 `SEC DxeCore-load start` | **PRESENT rawFD=1** @`0xb1f0` inner=0 |
| T03 `SEC DxeCore-load end` | **PRESENT rawFD=1** @`0xb340` inner=0 (PrePi module in outer FV; FD14 raw=0 inner=0) |
| T04 `DxeCore entry` | **PRESENT inner=1** @inner `0x1f26c` raw=0 (inside compressed FVMAIN; FD14 absent) |
| T05 `GCD init start` | **PRESENT inner=1** @inner `0x1feb4` raw=0 (FD14 absent) |
| T06 `GCD add-loop end` | **PRESENT inner=1** @inner `0x1fa6c` raw=0 (FD14 absent) |
| T07 `pre-MemoryBaseAddress` | **PRESENT inner=1** @inner `0x1fedc` raw=0 (FD14 absent) |
| CNT symbols | built-tree `PlatformHelper.S` tokens True (`cnthctl_el2`, `cntfrq_el0`, `19200000`); FD string counts 0 (expected — assembler mnemonics compile to opcodes, no string form); compiled from scratch `Silicon/Qualcomm/.../PlatformHelper.S` per build log |
| Inner FV | LZMA FORMAT_ALONE header @raw `0x7a030`, decompressed 9232392 B sha `18bb2d4c3aa36ef713602bc685ba5e5c5ab6600cc292585c27f5fee438cb6055` |
| DSDT | compiled 16327 B sha `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` **byte-equal to provided merged9 AML**, present in inner FV (`inInner15=True`; raw FD compressed, `inFD15raw=False` expected) |

T01-T07 ALL PRESENT (raw or inner) = True. Any missing token would have been a FAIL build verdict; none missing.

Sentinel-after (`logs/phase-fd15build-sentinel-after.log`): feed HEAD/symlink intact, feed 3 files sha == gate-pre (untouched), live uefi sentinels identical, canonical FD `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` untouched, live script `f047066b...` untouched, stockxbl 4194304 B untouched, disk_free_after=46059122688.

## Pack — PASS rc0 (`logs/phase-fd15build-pack.log`)

```
python3 scripts/pack-bootimg.py --fd tmp/phase-fd15build/out-fd/SILICIUM_UEFI-fd15.fd --out out/Mu-a71-boot15-fd15.img --work-dir tmp/phase-fd15build/work-pack15
```

| Output | Size | sha256 |
|---|---|---|
| `out/Mu-a71-boot15-fd15.img` | **1564672 B** | **`d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed`** |

Embedded verify (verify log): header `ANDROID!` v1 kernel_size 1559216; gzip EOF, mtime `00000000`; plain 3146192 B = BootShim 464 byte-equal + FD **byte-equal** (`embedded==FD byte_equal=True`). OVERSIZE FLAG: 1564672 > 1533952 boot10 token.

## Delta vs FD14 — quoted actually (`logs/phase-fd15build-verify.log`)

- Raw FD vs FD14 embedded (FD14 FD sha `2f65c4ed08c7c5e3983875962889b2531e92aa52b38e2c6122fbd8045cdc4887`): **1157571 diff bytes** (equal length 3145728 B) — LZMA cascade downstream of the inner changes.
- Inner (decompressed FVMAIN, both 9232392 B) vs FD14 inner (sha `1cc8e437bab73e78891a7b1f4a844156d921e4c979bc08276bd15665113c89c8`): **118851 diff bytes in 70 gap-64 ranges**, composed of: the DxeCore module code-shift block (trace insertions T04-T07 shift following DxeCore code; big spans `0x2408-0x1c4eb`, `0x1f26c-0x24477`, `0x27350-0x27c29` plus small early ranges from `0x67c`), 43 len-69 RSDS/PDB70 GUID records (per-module lld xxHash64 GUID cascade, record bodies identical), and 3 single-byte scratch-path digits (`0x607504`, `0x77f264`, `0x854bf0`: `phase-fd15build` vs `phase-fd13build`). No overlay path strings appear in the inner diff (overlay/feed source-path counts unchanged in the RSDS records apart from GUID bytes). No silent change: no descriptor, heap, DSDT, or patch-stack delta beyond +overlay trace application to the compiled feed copies.
- Unchanged vs FD14: FD size 3145728 B, img size 1564672 B, descriptor count 89, heap parse `0x9A917000+0x012E9000`, Upper absent, WLAN/IPA segment addresses, built MemoryMapLib.c sha, merged9 AML byte-equal, CNT built-tree tokens, MODE-A feed symlink/HEAD, seclog absent, STOP-v2 absent.

## Harness

`scripts/test-fd15build.py` (stdlib): pinned FD/img sha+size, header v1, gzip/plain split, BootShim prefix, embedded FD byte-equal live re-verified against pinned FD sha256, descriptor parse ==89 with parsed `DXE Heap 0x9A917000+0x012E9000` count 1 + Upper absent + raw Heap0 2/Upper 0/WLAN 1, **T01-T07 bytes present live in embedded FD (T01/T02/T03 raw; T04-T07 in live-decompressed inner FV via LZMA FORMAT_ALONE scan)**, CNT built-tree token via verify log, gate/diagnose/overlay/scriptdiff/build/verify/pack/sentinel-after log evidence (root-cause feed-compile tokens, overlay patch offsets + feed-untouched, PACKAGES_PATH overlay-first + overlay Building lines, patch order 9d/9e after heap-fix/heap2), merged9 AML byte-equal token, seclog absent, STOP-v2 absent, audit tokens, live sentinel/canonical/script pins. Seed `--seed`: audit copy under `tmp/phase-fd15build/` with FD-sha token flipped must FAIL rc1; production untouched, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd15build.py` | PASS rc0 pre-cleanup | `logs/phase-fd15build-harness.log` |
| `python3 scripts/test-fd15build.py --seed` | FAIL as required rc1 | `logs/phase-fd15build-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fd15build-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fd15build-seed-postclean.log` |

## Flash-sha table + dry-run gate test (REDIRECT, additive)

`scripts/flash-a71-boot.sh` known-sha table updated (minimal table edit, `bash -n` PASS, new sha `c4f85c21698e4d3ca6ae92434818d6f4a11687bbf17ad763644100991ae22f16`). Three lines added to the Gate 4 case table, exact full shas quoted from `FD13BUILD-AUDIT.md` / `FD14BUILD-AUDIT.md` / `FD15BUILD-AUDIT.md` (live-verified against the delivered images):

| Basename | EXPECTED sha256 |
|---|---|
| `Mu-a71-boot13-fd13.img` | `704d003cf7feb28baba9137b7f0622a360a0791ba3faae7637764590a5b369be` |
| `Mu-a71-boot14-fd14.img` | `f648208b3a8d3ebebef13dc915da9d1ec3399240dd5b4e46d5c7421ddeb0cd51` |
| `Mu-a71-boot15-fd15.img` | `d2966e8fb7bb150876a08a9bf6d1af8f67aa0f3f782f0c1caae1898b58f8eaed` |

Gate test (`logs/phase-fd15build-flash.log`, scratch synthetic PITs + stub `heimdall` in scratch `stubbin/` first on PATH; real heimdall never invoked):

- Synthetic valid PIT (`Partition Name: BOOT` + `Block Count: 16384`) + boot15 dry-run (default, no `--execute`): **rc0, gate PASS** — `parsed_int=16384`, `BOOT_bytes=parsed_int*4096=67108864`, `size_gate=PASS (1564672 <= 67108864)`, `sha_gate=KNOWN MATCH expected=d2966e8f...8eaed`, prints `heimdall flash --BOOT out/Mu-a71-boot15-fd15.img`, then `dry-run: nothing executed`. Stub marker absent after dry-run (`stub_marker_absent=True`): the dry-run executed NOTHING, no heimdall call. Boot13 and boot14 dry-runs with the same PIT also rc0 KNOWN MATCH (proves all three new table lines live-correct).
- Junk PIT (binary junk, no BOOT token) + boot15: **rc2** — `BOOT-SIZE-NOT-FOUND`, `REFUSE rc2: PIT gate failed (parser rc=2...)`, stub not called.
- Valid PIT + boot15 `--execute` WITHOUT `PITGO=1`: rc1 `REFUSE rc1: --execute requires env PITGO=1`, stub not called (marker still absent).
- Control: valid PIT + boot15 `--execute` with `PITGO=1`: rc0, `PITGO=1: executing.` then `STUB-HEIMDALL-CALLED args=flash --BOOT out/Mu-a71-boot15-fd15.img`, stub marker present — proves the stub detection works and only the stub was run.

Harness asserts all three table lines live in `scripts/flash-a71-boot.sh` plus the flash-log tokens above. This lane flashes NOTHING: no device connection, no real `heimdall` execution.

## Cleanup

Scratch `tmp/phase-fd15build/` deleted entirely at very end (and again after the flash-gate test above), verified absent (`logs/phase-fd15build-cleanup.log`). Deliverables added this lane ONLY: `FD15BUILD-AUDIT.md`, `scripts/test-fd15build.py`, `scripts/flash-a71-boot.sh`, `logs/phase-fd15build-*.log`, `out/Mu-a71-boot15-fd15.img`. Live canonical script, canonical FD, original `/home/signalss/a71/uefi` tree, feed symlink `mu_basecore-8f10084c` and feed dir `mu_basecore-89034cbb`, `board.toml`, and `tmp/stockxbl/xbl.elf` untouched. COPY-only method throughout. No QEMU, no flash (stub-only control above).
