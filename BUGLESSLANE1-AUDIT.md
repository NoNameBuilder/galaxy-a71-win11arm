# BUGLESSLANE1-AUDIT — bugless-base verdict pack (Mu-Silicium FD17/FD18)

Lane BUGLESSLANE1. LIGHT host-only, no builds, no device/flash executed,
no QEMU/network. Python stdlib only, `nice -n 10`. Scratch only
`tmp/phase-buglesslane/` (deleted, verified absent at end). Logs
`logs/phase-buglesslane1-*.log`. Harness `scripts/test-buglesslane1.py`.
Trees/images read-only (hash-spot re-verified in harness).

## Verdict

`BUGLESSLANE1-PACK-NAMED` — patch drift headline: **none now**.
vs PATCHMANIFEST1 original tokens: 7/8 MATCH + gpu-v2 NO-AUDIT-SHA-TOKEN
gap; vs FD18SPEC1 pin + FD18BUILD1 G3: **8/8 MATCH** live (below).
FD17 `in=2` (reserved2, memmap-heap-fix), `missing=6` (D1-D5, gpu-v2).
FD18 = FD17 + D1-D5 + gpu-v2 (`FD18-BUILT`, G5 counts FAIL only).
Flash FD17 first still discriminates; FD18 adds SEC-code + ACPI-shape risk.

## 1. Patch inventory live (8 relevant patches)

Live sha256+size re-hashed this lane; MATCH = vs quoted manifest token.

| patch | size B | live sha256 | vs manifest quote | target file(s) from diff headers |
|---|---|---|---|---|
| `patches/a71pkg-memmap-reserved2.patch` | 3579 | `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67` | MATCH (PATCHSTACK1:70-73; PATCHMANIFEST1:32) | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` `@@ -33,14 +33,40 @@` |
| `patches/memmap-heap-fix.patch` | 1282 | `aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975` | MATCH (PATCHMANIFEST1:33) | `MemoryMapLib.c` `@@ -94,7 +94,13 @@` |
| `patches/sec-heap-lookup-fix.patch` (D1) | 1777 | `daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df` | MATCH (PATCHSTACK1:38-39) | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c` `@@ -55,19 +55,21 @@` |
| `patches/silicbug1-d2-framebuffer-zero.patch` (D2) | 1847 | `bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792` | MATCH (PATCHSTACK1:43-44) | `Sec/Sec.c` `@@ -23,14 +23,17 @@` |
| `patches/silicbug1-d3-dram-unique.patch` (D3) | 4033 | `8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f` | MATCH (PATCHSTACK1:48-49) | `MemoryMapLib.c` `@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@` |
| `patches/silicbug1-d4-qtimer-skipdebug.patch` (D4) | 3035 | `1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828` | MATCH (PATCHSTACK1:54-55) | `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` `@@ -63,6 +63,9 @@` + `MemoryMapLib.c` `@@ -101,7 +101,7 @@` |
| `patches/silicbug1-d5-sec-deadloop.patch` (D5) | 1978 | `dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055` | MATCH (PATCHSTACK1:63-64) | `Sec/Sec.c` 5 hunks `@@ -103,6 +103,7 @@` … `@@ -152,6 +156,7 @@` |
| `patches/merged10-gpu0-crs-v2.patch` (gpu-v2) | 1732 | `44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc` | MATCH vs FD18SPEC1 pin + FD18BUILD1 G3 (PATCHMANIFEST1:39 live token; GMUOVERLAP1 had NO-AUDIT-SHA-TOKEN) | `acpi/merged9/a71-merged9.dsl` `@@ -1036,6 +1036,14 @@` |

Drift headline: **0 mismatches live**. Only historical gap was gpu-v2
sha token absent in GMUOVERLAP1 (PATCHMANIFEST1:14-17,41-42); pinned
since by FD18SPEC1:15-17 and re-pinned FD18BUILD1:29 (`G3_PATCH_PINS_MATCH`).

### Preimage spot-check (pristine hakios-copy tree, 9 snippets ≤12)

Tree basis quoted: hakios-original has no `Sec.c` on disk; uefi tree
`/home/signalss/a71/uefi` is the hakios-copy equivalent FD16/FD17 built
(SILICIUMBUG1:24-30). `MemoryMapLib.c` in
`/home/signalss/a71/hakios-devices/a71/uefi/...` live sha
`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`
== uefi pristine (harness-asserted).

| patch | 1 preimage/context snippet (verbatim) | in pristine tree? |
|---|---|---|
| reserved2 | `  {"DRAM Above Kernel", 0xA2B00000, 0x04D500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` | PRESENT |
| memmap-heap-fix | `  {"DXE Heap Upper", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` | ABSENT pristine (expected: post-fwregions split; FD17HAKIOS1:62 `alone on pristine it would be NO-OP`) |
| D1 | `  EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;` | PRESENT (Sec.c `9977edb1…8754`) |
| D2 | `  EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;` | PRESENT |
| D3 | `  {"DRAM Above Kernel", 0xA4C00000, 0x0B500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` | ABSENT pristine (expected: post-reserved2 only; PATCHSTACK1:87-99 REJECT vs pristine) |
| D4 (file1) | `  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},` | PRESENT |
| D4 (file2) | `    // Skip Register Regions` (MemoryInitPei.c skip branch) | PRESENT |
| D5 | `  Status = SerialPortInitialize ();` (context; patch pure `+CpuDeadLoop ();` x5) | PRESENT |
| gpu-v2 | `                    Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)` (context; patch pure +8/-0 in GPU0 `_CRS`) | PRESENT (repo DSL `c7941fae…435b`, 161533 B) |

### Apply-order feasibility

Clean order quoted: `PATCHSTACK-APPLIES-CLEAN (reserved2 -> D1 -> D2 -> D3 -> D4 -> D5)` (PATCHSTACK1:11).

| order step | feasible? | evidence |
|---|---|---|
| reserved2 first on pristine MemoryMapLib.c | YES | preimage PRESENT; PATCHSTACK1 C-stack rc0 clean |
| D1,D2 after reserved2 (Sec.c disjoint regions ~55/~23) | YES | preimages PRESENT; rc0 clean in C-stack |
| D3 after reserved2 only (never before) | YES post-reserved2 / NO pristine | preimage ABSENT pristine, present post-split; `D3 must never be placed before reserved2` (PATCHSTACK1:165) |
| D4 after D3 (QTIMER hunk offset +26 post-reserved2) | YES | preimage PRESENT both files; rc0 OFFSET expected |
| D5 after D1/D2 (offset +5) | YES | context PRESENT, pure additions; rc0 OFFSET |
| memmap-heap-fix in canonical sequence (after fwregions split) | YES in-sequence / NO-OP alone pristine | FD17HAKIOS1:62; preimage ABSENT pristine |
| gpu-v2 (separate ACPI branch, scratch DSL before iasl) | YES | context PRESENT; not interleaved with D1-D5 (PATCHMANIFEST1:64-69) |

Reverse-order probe post-reserved2 also rc0 (PATCHSTACK1 D-probe); only
offsets move. FD18 build actually ran this order rc0 (FD18BUILD1:35-39,
`fallback1` x2 only for gic-timer-fix/heap2-fix, pre-existing).

## 2. FD17 composition (manifest-controlled)

Quoted control: FD17HAKIOS1 mapping table (18 APPLIES = 15 patches + 3
script steps, FD17HAKIOS1:74-75). Harness re-greps live: reserved2 +
heap-fix filenames present; D1-D5 + gpu-v2 filenames absent there.

| patch | FD17? | evidence (basis) |
|---|---|---|
| reserved2 | IN | verbatim row `\| memmap-reserved2 (\`patches/a71pkg-memmap-reserved2.patch\`) \| \`MemoryMapLib.c\` \| APPLIES \|` (FD17HAKIOS1:59); desc count 71->89 (:78) |
| memmap-heap-fix | IN | verbatim row `APPLIES (in canonical sequence; alone on pristine it would be NO-OP)` (FD17HAKIOS1:62); live FD17 parse: `DXE Heap` x1 idx28 `0x9A917000+0x012E9000`, `DXE Heap Upper` x0 (FD17DESC1 via PATCHMANIFEST1:33) |
| D1 sec-heap | MISSING | ABSENT-FROM-MAPPING (PATCHMANIFEST1:34); harness filename-absent live. Heap x1 present makes defect latent, NOT proof applied (SECFIX1:83-88) |
| D2 framebuffer-zero | MISSING | ABSENT-FROM-MAPPING (PATCHMANIFEST1:35); harness filename-absent |
| D3 dram-unique | MISSING | ABSENT-FROM-MAPPING (PATCHMANIFEST1:36); LIVE negative: FD17 distinct=84, bare `DRAM Above Kernel` x5 + `DRAM Above Payload` x2 (§3 re-parse) |
| D4 qtimer-skipdebug | MISSING | ABSENT-FROM-MAPPING (PATCHMANIFEST1:37); LIVE negative: FD17 QTIMER len `0x110000`, overlap still present (§3) |
| D5 sec-deadloop | MISSING | ABSENT-FROM-MAPPING (PATCHMANIFEST1:38); harness filename-absent |
| gpu-v2 merged10 | MISSING | ABSENT-FROM-MAPPING (PATCHMANIFEST1:39); FD17 DSDT byte-equal provided `.aml` sha `801873ca…a23dc` (FD17HAKIOS1:91-93), gpu-v2 would change it |

`in-FD17=2`, `missing=6` (PATCHMANIFEST1:19-20). Present×1 literal
counts: prior audits give FD18-side G6 counts (FD18BUILD1:41,89-92) not
FD17-side D-token counts; FD17 negatives above are LIVE re-parse +
mapping grep, D1/D2/D5 FD17 absence is AUDIT-ONLY mapping basis
(PATCHMANIFEST1 ABSENT-FROM-MAPPING + harness filename grep).

## 3. FD17 vs FD18 delta consolidation

### 3a. Descriptors — LIVE re-parse (parser reuse)

Parser method quoted (FD18DESC1:21-32, reused verbatim from
`scripts/test-fd18desc1.py` `embedded_fd`/`parse_descs`): Android boot
header v1, kernel at offset 2048, gzip `zlib.decompressobj(31)` stops
at gzip EOF, plain = 464 B BootShim + 3145728 B FD; find
`b"SEC DEBUG/LOG\x00"`, stride 72 B records (`name[32]`, `<QQ` addr/len
at +32/+40, five `<I` at +48, 4 B pad at +68); overlap per MEMMAP1
sorted running-max-end scan. Live actuals this lane (harness):

| side | img size/sha | embedded FD size/sha | count | distinct names | table sha256 |
|---|---|---|---|---|---|
| FD17 | 1564672 / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | 3145728 / `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c` | 89 | 84 | `71271130f2f56ee962eda908b85a7e7ec4c9ffcf9ea7e44e0229181da945e7eb` |
| FD18 | 1564672 / `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | 3145728 / `e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4` | 89 | 89 | `b3c605269ad0fc2710bd5d1d5bfab9cfd66edf80153362e3450997922f31d460` |

Diff: `common=83`, `only_fd18=6`, `only_fd17=6`, `renamed=5` (D3 idx
5,8,10,12,16: Kernel 2-5 + Payload 2, addr/len/fields unchanged),
`changed-range=1` (D4 idx84 QTIMER `0x17c00000+0x110000` ->
`0x17c00000+0x100000`, fields `(2,1,0x400,11,6)` unchanged).
Duplicates: FD17 Kernel x5/Payload x2 -> FD18 every D3 name x1.
Heap identical both: idx28 `DXE Heap` `0x9a917000+0x12e9000`, fields
`(1,0,0x703c07,7,1)`. Overlaps=4 both (GPU_CC/GPU_CPR, MDSS/DISP_CC,
IMEM pair, QTIMER/APSS_WDT_TMR1); QTIMER running-max excess
`0x100000` -> `0xf0000` (interval-shared `0x1000` both, QTNEIGH1/
OVERLAP4_1). Genuinely new/removed ranges: 0.

### 3b. Modules — AUDIT-ONLY basis (FD18BIN1, not re-parsed this lane)

Quoted FD18BIN1 actuals: inner 97 FFS both sides, GUID sets/orders
identical, **45 changed / 52 identical**, 0 only-in either side;
inner PE `.text` differs in **0** modules (44 changed PE modules
`.text`-identical: 43 carry 11 B D3/D4 descriptor-copy delta in
`.data` + build-path `.rdata`/`.pdata`; 1 pure build-path); only
code-different item = outer SEC TE (+84 B `.text` insertion, named
D1/D2/D5 Sec.c + D3/D4 MemoryMapLib target); only no-PE delta =
AcpiTables DSDT payload (gpu-v2, +95 B: 16422 `b1ba38cf…` vs 16327
`801873ca…`); DisplayDxe byte-identical. `UNKNOWN=0` (FD18BIN1:11-20).
Harness asserts FD18BIN1 tokens present (`45 changed, 52 identical`,
`97 FFS`, `DisplayDxe`) — module delta is AUDIT-ONLY cited here.

### 3c. Code-change class + boot-risk table (evidence-bounded)

| delta | file(s) | class | boot-risk reading (bounded) |
|---|---|---|---|
| D1 Sec.c heap guard (`= {0}` + `EFI_ERROR` `\|\|` guard) | `Sec.c` | code-only | LOW/latent: unreachable with heap x1 (SECFIX1:83-88); protective if name drift recurs. SEC TE is the only code-different module (FD18BIN1 row1) |
| D2 FB zero (`FrameBufferRegion = {0}` + guard, `#ifndef MDEPKG_NDEBUG` debug-only) | `Sec.c` | code-only (debug-only) | LOW/latent. NOTE deviation: patch verbatim `EFI_SUCCESS (Status)` failed FD18 compile (`EFI_SUCCESS` is object macro); FD18 img carries scratch-only `!EFI_ERROR (Status)` fix, patch file untouched (FD18BUILD1:43-47) — FD18 SEC code != patch-verbatim here |
| D3 renames (Kernel 2-5, Payload 2) | `MemoryMapLib.c` | presentation / memory-map-name-only | LOWEST: addr/len/fields unchanged (live §3a); no in-tree lookup of those names (SILICBUG3). 43 modules carry only 11 B `.data` copy delta (FD18BIN1 A1) |
| D4 QTIMER shrink (`0x00110000`->`0x00100000`) + skip-branch DEBUG print | `MemoryMapLib.c` + `MemoryInitPei.c` | memory-map-only (len) + code-only (DEBUG print, no `IsInvalid`) | LOW: mapped union unchanged (shrunk end == WDT base; overlapping pair still skipped by `PcdSystemMemoryBase` guard — OVERLAP4_1 0/4 reachable). DEBUG print is observability only |
| D5 deadloop (`CpuDeadLoop ();` x5 fatal paths) | `Sec.c` | code-only | LOW diagnosability: turns silent `return;` (hang-like) into visible deadloop on fatal failure only; no success-path change |
| gpu-v2 ACPI `_CRS` GMU split fragments (+8 lines GPU0) | `acpi/merged9/a71-merged9.dsl` -> DSDT.aml | presentation / Windows-visible resource shape | MEDIUM-UNKNOWN on-device: FW driver code unchanged (`.text` identical, FD18BIN1), union coverage identical but boundaries differ; `whether DXKM enumerates split fragments identically is an on-device question` (FD18SPEC1:226-231). First revert suspect if FD18 hangs differently |

Gates context: FD18BUILD1 G1-G12 — G5 FAIL counts only (see §4);
G6 source asserts PASS (31 checks, incl. scratch D2 fix token
`!EFI_ERROR (Status)`), G7-G12 PASS (FD18BUILD1:84-95).

## 4. Checker drift (restate, ≤4 lines)

- `scripts/check-acpi.py:716` `default_dts(root):` candidates `:718-719` (sm7150.dtsi, sm7150-samsung-a71/a715f.dts, overlay-r07), `:720` `return [str(p) for p in cands if p.exists()]` — live-verified this lane (checker sha `0212bd01…0000`, 1368 lines).
- Linux-mainline tree absent live (`/home/signalss/a71-mainline/linux-mainline` missing) -> default DTS collapses to overlay-r07 only (`reg_bases=66 spi=0` vs old `245/193`), DTS-matched PASSes become WARN (`scripts/check-acpi.py:56/:59-61` counts, `:1355` SUMMARY).
- Spec expectation 77/0/42 was GMU-era same-family run under full sm7150 set (baseline 74/0/38; FD18SPEC1 G5); today baseline 16/0/247 and patched 16/0/255 (CHECKDRIFT1 category arithmetic closes).
- Patched-vs-baseline today: +8 warn = 7 new Memory32Fixed `addr-unmatched` + 1 new Interrupt `irq-unmatched` (gpu-v2), pass/fail unchanged; G5 FAIL is counts-only, `fail=0`/rc0 preserved both eras (FD18BUILD1:55-59 verbatim basis).

## 5. Flash-readiness facts (no execute, no pit output)

| subject | exist/size/sha live | vs quote |
|---|---|---|
| FD17 img `out/Mu-hakios-fd17.img` | 1564672 B / `f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56` | MATCH BOOTIMG1:98 + FD17HAKIOS1:137-138 |
| FD18 img `out/Mu-hakios-fd18.img` | 1564672 B / `981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41` | MATCH FD18BUILD1:76 |
| flash entry 17 | `scripts/flash-a71-boot.sh:95` `Mu-hakios-fd17.img` EXPECTED=`f155fde3…` | present (harness line-asserted) |
| flash entry 18 | `scripts/flash-a71-boot.sh:96` `Mu-hakios-fd18.img` EXPECTED=`98132104…` | present; script sha `8e6a5595dc05259012c43935556a3070d67f08ac9800846de77c1c1ef1434a8a` MATCH FD18BUILD1 G12:95 (6044 B) |

No flash executed this lane; entries are grep/line facts only.

## 6. Recommendation

| item | note |
|---|---|
| Flash order | **FD17 first, unchanged as discriminator.** FD17 is the pre-D1-D5/pre-gpu-v2 baseline (BOOTIMG1 Step3 FD17 READY, FD16 fallback); any FD18 hang is then attributable to the D1-D5+gpu-v2 delta (§3), not to hakios base. Do not flash FD18 first |
| What FD18 adds risk-wise | (1) SEC TE code delta (sole `.text` change; D1/D5 protective/latent, D2 debug-only + scratch compile-fix deviation FD18BUILD1:47); (2) D3/D4 descriptor data only (low); (3) gpu-v2 DSDT resource-shape (+95 B AML, FW code unchanged) — on-device DXKM split-fragment enumeration is the open question, first revert suspect (FD18SPEC1:230-231); (4) G5 counts FAIL is checker drift, not a boot signal (`fail=0`) |
| If hang repeats on FD18 | Split by class, in order: gpu-v2-only revert (ACPI shape) -> D-code-only revert (SEC TE: D1/D2/D5) -> D3/D4-data revert (names/QTIMER len). Prior descriptor-split images for hang bisection quoted: counts **88/86/87** (MEMMAPSPLIT1:11 `FD16 89, r08rev 88, r11rev 86, r09rev 87`; BOOTSEQ Step4 order r08rev -> r11rev -> r09rev, BOOTIMG1:112) — those splits prove descriptor-count sensitivity generally; they are not D-patch splits |

## Harness

`scripts/test-buglesslane1.py` (stdlib, ≤60s): live asserts all 8
patch sha+size MATCH pins, header tokens, preimage PRESENT/ABSENT
spots (§1 table) in pristine uefi tree + hakios memmap sha pin,
FD17HAKIOS1 in/absent filename greps, live descriptor re-parse
(89/89, distinct 84/89, `common=83`/6/6, positional idx
[5,8,10,12,16,84], heap identical, QTIMER lens, overlaps=4, table
shas), checker `default_dts` lines 716-720 + linux-mainline absent +
checker sha, flash lines 95/96 + script sha, FD18BIN1 AUDIT-ONLY
tokens, this audit's tokens. `--seed` flips reserved2 sha
`9a560660` -> `00006066` in a copy under `tmp/phase-buglesslane/seed/`
-> FAIL rc1 (seed dir self-removed). Default run removes scratch;
post-cleanup run -> PASS rc0.

Evidence: `logs/phase-buglesslane1-harness.log` (PASS),
`logs/phase-buglesslane1-seed.log` (seed FAIL rc1),
`logs/phase-buglesslane1-cleanup.log` (scratch deleted, verified
absent), `logs/phase-buglesslane1-harness-postcleanup.log` (PASS rc0).
Deliverables only: this audit, `scripts/test-buglesslane1.py`,
`logs/phase-buglesslane1-*.log`. No patches authored/applied.
Scratch `tmp/phase-buglesslane/` deleted, verified absent.
