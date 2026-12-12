# FD18SPEC1-AUDIT — FD18 build spec for future sole build lane (NO build this lane)

Lane FD18SPEC1. LIGHT, spec only. NO builds/compiles, NO device/flash,
NO QEMU/network. Python stdlib grep/read/sha only, `nice -n 10`, ≤45s.
Scratch only `tmp/phase-fd18spec1/` (seed copy only; deleted, verified
absent). Logs `logs/phase-fd18spec1-*.log`. Harness
`scripts/test-fd18spec1.py`. Trees/patches/audits read-only (live sha
spot in harness).

## Verdict

`FD18SPEC-READY`

All 6 FD18 delta patches live-hash MATCH the PATCHMANIFEST1 tokens
(gpu-v2 `44f75e77…` is the PATCHMANIFEST1 live sha, now pinned here —
the GMUOVERLAP1 NO-AUDIT-SHA-TOKEN gap from PATCHMANIFEST1 is closed
by this spec pinning it). Build invocation, pack form, checker
expectation, and gates are all quoted from FD17HAKIOS1 / PATCHSTACK1 /
GMUOVERLAP1 / FD17PREP1 below. Numbered spec steps in §4.

## §1 Base — what FD17 already contains (do NOT re-apply as delta)

FD17 = hakios `hakios-devices@85f10e23b8185adf854df78f63a721a0012b6240`
plus canonical FD16 deltas (FD17HAKIOS1-AUDIT.md:5-7). In particular:

| already-in-FD17 | FD17HAKIOS1 row (verbatim) | live sha256 |
|---|---|---|
| reserved2 | `\| memmap-reserved2 (\`patches/a71pkg-memmap-reserved2.patch\`) \| \`MemoryMapLib.c\` \| APPLIES \|` (FD17HAKIOS1:59) | `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67` MATCH (PATCHSTACK1:70-73) |
| memmap-heap-fix | `\| memmap-heap-fix (\`patches/memmap-heap-fix.patch\`) \| \`MemoryMapLib.c\` \| APPLIES (in canonical sequence; alone on pristine it would be NO-OP) \|` (FD17HAKIOS1:62) | `aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975` MATCH (PATCHMANIFEST1:33) |
| el3-cnt-enable | `\| el3-cnt-enable (\`patches/el3-cnt-enable.patch\`) \| …PlatformHelper.S \| APPLIES (\`git apply --check\` rc0) \|` (FD17HAKIOS1:64); CNTFRQ1-AUDIT.md:60-66 matrix row `FD17: YES` | `408a7a2bb00c932bbe7d78d9b2b6eb863d6317cd1fe1836122dea804e07200a2` (live this lane) |

reserved2's prerequisite role remains: in a fresh FD18 stack it must
precede D3 (PATCHMANIFEST1:48-54: `in a fresh FD18 stack reserved2 must
still precede D3`; `On an FD17-equivalent already-patched tree the D3
context is already post-reserved2`). FD18 spec §4 applies the full
FD17 canonical sequence on a fresh clone, so reserved2 lands at its
canonical position and D1-D5 insert immediately after it (§4 step 5).

Absent from FD17 mapping (PATCHMANIFEST1:34-39, ABSENT-FROM-MAPPING):
D1, D2, D3, D4, D5, gpu-v2 = the complete FD18 delta. `missing=6`
(PATCHMANIFEST1:19-20).

## §2 Task 1 — Base+apply spec table (D1-D5 + gpu-v2)

Apply method quoted from PATCHSTACK1 (Task 2 heading, PATCHSTACK1:80):
`patch --batch --fuzz=0 -p1`; harness form (PATCHSTACK1:172-176):
fresh stack `with \`patch --batch --fuzz=0 -p1\` asserting all rc0 and
no .rej`. FD17 mapping method (FD17HAKIOS1:42): `Canonical order on the
installed uefi tmp tree, dry-run then apply per patch`; result
(FD17HAKIOS1:77-78): every `dry_rc=0`, `apply_rc=0`. gpu-v2 scratch
apply form (GMUOVERLAP1 harness `scripts/test-gmuoverlap1.py:83`):
`[patch_bin, "--batch", "-p1", "-d", str(SCRATCH), "-i", str(patch_file)]`.

Spec apply form per patch (dry-run first, then apply; assert rc0, no
`.rej`): `patch --dry-run --batch --fuzz=0 -p1 -d <tree-root> -i <patch>`
then `patch --batch --fuzz=0 -p1 -d <tree-root> -i <patch>`, where
`<tree-root>` is the uefi tmp tree for D1-D5 and the scratch ACPI root
for gpu-v2 (`-d`/`-i` form per GMU harness above; `--fuzz=0 -p1` per
PATCHSTACK1). `--fuzz=0` is load-bearing: offsets are expected and
harmless with exact context (PATCHSTACK1:160-164), fuzz is not needed.

| order | patch | live sha256 (PATCHMANIFEST1 token) | target file(s) from header (live) | apply note |
|---|---|---|---|---|
| 1 (D1) | `patches/sec-heap-lookup-fix.patch` 1777 B | `daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df` MATCH (PATCHSTACK1:38-39) | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c` `@@ -55,19 +55,21 @@` | rc0 clean in stack C (PATCHSTACK1:102) |
| 2 (D2) | `patches/silicbug1-d2-framebuffer-zero.patch` 1847 B | `bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792` MATCH (PATCHSTACK1:43-44) | `Sec/Sec.c` `@@ -23,14 +23,17 @@` | rc0 clean in stack C (PATCHSTACK1:102) |
| 3 (D3) | `patches/silicbug1-d3-dram-unique.patch` 4033 B | `8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f` MATCH (PATCHSTACK1:48-49) | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` `@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@` | NEVER before reserved2: `D3 must never be placed before reserved2` (PATCHSTACK1:165); vs pristine REJECT rc1 (PATCHSTACK1:87-99) |
| 4 (D4) | `patches/silicbug1-d4-qtimer-skipdebug.patch` 3035 B | `1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828` MATCH (PATCHSTACK1:54-55) | `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` `@@ -63,6 +63,9 @@` + `MemoryMapLib.c` `@@ -101,7 +101,7 @@` (QTIMER `0x00110000`->`0x00100000`) | rc0 OFFSET 26 in stack C from reserved2 lines (PATCHSTACK1:103-104) — expected, not a failure |
| 5 (D5) | `patches/silicbug1-d5-sec-deadloop.patch` 1978 B | `dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055` MATCH (PATCHSTACK1:63-64) | `Sec/Sec.c` 5 hunks `@@ -103,6 +103,7 @@` … `@@ -152,6 +156,7 @@` (`CpuDeadLoop ();` x5) | rc0 OFFSET 5 in stack C (D2 +3, D1 +2 before SecMain; PATCHSTACK1:105) |
| A1 (gpu-v2, separate ACPI branch) | `patches/merged10-gpu0-crs-v2.patch` 1732 B | `44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc` MATCH PATCHMANIFEST1 live token (PATCHMANIFEST1:39; GMUOVERLAP1 has no full v2 sha) | `acpi/merged9/a71-merged9.dsl` `@@ -1036,6 +1036,14 @@` +8/-0, GPU0 `_CRS` (GMUOVERLAP1:97-99) | Apply to SCRATCH copy before iasl, NOT interleaved with D1-D5; repo DSL untouched (patch header: `NOT-APPLIED: exportable patch only; repo ACPI DSL untouched`) |

Clean order token (PATCHSTACK1:11): `PATCHSTACK-APPLIES-CLEAN
(reserved2 -> D1 -> D2 -> D3 -> D4 -> D5)`. FD18 delta order
(PATCHMANIFEST1:56): `FD18-DELTA-ORDER: D1(sec-heap-lookup-fix) ->
D2(framebuffer-zero) -> D3(dram-unique) -> D4(qtimer-skipdebug) ->
D5(sec-deadloop)`. Placement flexibility evidence (PATCHSTACK1:165-168):
`Placement of the five relative to the other FD memmap substack patches
is flexible per E/F probe (rc0 both placements)` — FD18 spec fixes the
contiguous post-reserved2 placement (stack C) for determinism; the
dry-run gate (§3 G4) catches any full-tree context surprise.

gpu-v2 position quoted (PATCHMANIFEST1:64-69): `apply
\`patches/merged10-gpu0-crs-v2.patch\` to \`acpi/merged9/a71-merged9.dsl\`
before iasl compiles the DSDT — i.e. at the FD17 merged9 DSDT step
position (FD17HAKIOS1:68 \`iasl -vw 6035\` ->
\`Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml\`), before iasl / DSDT.aml
copy, not interleaved with reserved2 -> D1..D5`.

## §3 Task 3 — Gates (each with audit source quote)

Pre-build:

- G1 Disk gate. FD17HAKIOS1:13-14: `disk_free=37402484736`, df Available
  `37398474752`, both >= `7441920000` -> `PASS=True`. FD18 lane: same
  `>= 7441920000` B Available threshold before cloning (~2.0G scratch,
  FD17HAKIOS1:179).
- G2 Fresh clone at pinned rev. FD17HAKIOS1:20-24: `git ls-remote
  https://github.com/NoNameBuilder/hakios.git`: `85f10e23b8185adf854df78f63a721a0012b6240 HEAD`
  and `refs/heads/devices`; clone checkout `85f10e23…`, status clean (0).
  FD18: fresh scratch clone, checkout exactly
  `85f10e23b8185adf854df78f63a721a0012b6240`, clean status — no reuse of
  a dirty tree (freshness is the clean step; FD17HAKIOS1 has no separate
  clean command).
- G3 Patch sha pin. Live sha256 of every §2 patch == table token before
  any apply (mismatch = STOP). Source method: PATCHSTACK1 harness
  `pins 3 sources + 5 patches + reserved2 by sha256` (PATCHSTACK1:172-173);
  PATCHMANIFEST1 MATCH table (§2).
- G4 Dry-run then apply, rc0 + no `.rej` per patch. FD17HAKIOS1:42
  `dry-run then apply per patch`, :77-78 `every dry_rc=0, apply_rc=0`;
  PATCHSTACK1:175-176 `asserting all rc0 and no .rej`.
- G5 gpu-v2 checker on scratch patched DSL BEFORE iasl. Baseline
  (GMUOVERLAP1:57): `Baseline merged9: sha256 c7941fae…435b, checker
  74/0/38`. V2 result (GMUOVERLAP1:11,62): `pass=77 fail=0 warn=42
  RESULT PASS` / `77/0/42 PASS`. Gate: `fail=0`, pass ≥77 (expect
  exactly 77/0/42), rc0. Invocation form (GMU harness
  `scripts/test-gmuoverlap1.py:108`): `nice -n 10 python3
  scripts/check-acpi.py <patched scratch DSL>`. Repo DSL hash unchanged
  after (`c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b`
  live this lane; method GMUOVERLAP1:126-128).
- G6 Canonical grep asserts after mapping. FD17HAKIOS1:81-86:
  `Canonical grep asserts all OK in logs/phase-fd17hakios1-mapping2.log
  (PcdPlatformBootTimeOut|3, PcdImageLargeAddressLoad|TRUE, …
  el3 tokens cnthctl_el2/cntfrq_el0/19200000)`. FD18: same asserts +
  D-token presence (§4 step 5 finals: D1 `UefiMemoryRegion = {0}` guard,
  D2 `FrameBufferRegion = {0}`, D3 `"DRAM Above Kernel 2"`..`5` +
  `"DRAM Above Payload 2"`, D4 QTIMER `0x00100000` + old `0x00110000`
  absent, D5 `CpuDeadLoop ();` x5 — PATCHSTACK1:177-184).

Post-build:

- G7 Embedded == FD byte-equal. FD17HAKIOS1:146-148: `plain 3146192 B =
  BootShim 464 + FD; embedded_byte_equal_fd= True (embedded sha
  1521ec9d…775c, 3145728 B)`. FD18: extract embedded FD from
  `out/Mu-hakios-fd18.img`, sha256 must equal built
  `SILICIUM_UEFI.fd` sha256, size 3145728 B.
- G8 T01-T07 trace absent. FD17HAKIOS1:156: `Trace: T01-T07 ALL ABSENT
  raw and inner (T01 SEC heap-found … T07 pre-MemoryBaseAddress)`.
  FD18: same raw+inner scan, all 7 absent (sec-dxe-trace stays EXCLUDED,
  FD17HAKIOS1:72).
- G9 Descriptor count + heap. FD17HAKIOS1:150-152: `Descriptors parsed
  (stride 72 from SEC DEBUG/LOG @0xc070): count 89, source_count 89.
  Heap token "DXE Heap" parsed x1: 0x9A917000 + 0x012E9000`. FD18 expect:
  count 89 (D3 renames + D4 QTIMER shrink change names/sizes, not count);
  `"DXE Heap"` x1, `"DXE Heap Upper"` x0 (FD17HAKIOS1:149,152); D3-unique
  names present, bare `DRAM Above Kernel`/`DRAM Above Payload` x1 each
  (segment 1 only, PATCHSTACK1:180-181); QTIMER overlap `0x100000` GONE
  (FD17 still had it, FD17DESC1 via PATCHMANIFEST1:37).
- G10 DSDT embedded == patched compile. FD17HAKIOS1:153-155: inner
  FVMAIN `merged9 DSDT.aml present byte-equal (801873ca…), Moorea
  APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT present`. FD18: embedded DSDT.aml
  byte-equal to the scratch patched-DSL compile (≠ old `801873ca…` —
  gpu-v2 +8 lines change it).
- G11 STOP-scan clean. FD17HAKIOS1:157-160: `STOP_SCAN_CLEAN= True — the
  three FD16 STOP tokens … absent from FD, raw img, and all logs`;
  `VERIFY17_PASS= True`. FD18: same three-token scan over FD/img/logs.
- G12 Flash-table entry 18 (after G7-G11 pass, img sha/size live).
  Method FD17PREP1-AUDIT.md:31-40: one line, existing format
  `<basename>)<spaces to col 29>EXPECTED="<64hex>" ;;`, added after the
  previous entry, `before esac`; counts `before 16, after 17`
  (FD17PREP1:51). Live this lane: `scripts/flash-a71-boot.sh` has 17
  entries (entry 17 = `Mu-hakios-fd17.img`), script sha
  `f94d20ee2c32472d3728c81a8bff916562c42c96bf29914bf8eecb3166ef4b3d`
  (matches FD17PREP1:52). FD18 spec line (entry 18, after entry 17,
  before `esac`):
  `Mu-hakios-fd18.img)        EXPECTED="<fd18 img sha256 full 64hex>" ;;`
  Precondition quote (BOOTSEQ1-AUDIT.md:53-55): `main agent re-verifies
  its audit img sha/size live and confirms a known-sha table entry
  exists in scripts/flash-a71-boot.sh before substitution`. Post-entry
  proof (FD17PREP1:67-72): stub-heimdall dry-run rc0 `sha_gate=KNOWN
  MATCH`, `size_gate=PASS`, `flash_calls=0`; flipped-sha copy rc1.
  No `--execute` in build lane — flash itself is a later gated step.

Gate count: 12 (G1-G12).

## §4 Numbered FD18 build spec (future sole build lane executes verbatim)

1. Caps + disk gate (G1): `MAKEFLAGS=-j2 nice -n 10` (J2 only,
   FD17HAKIOS1:15); df Available ≥ `7441920000` B. Scratch:
   `tmp/phase-fd18<lane>/` sibling layout `hakios-devices/`, `UniXNU/`,
   `uefi/` (FD17HAKIOS1:31-32).
2. Fresh clones at FD17 pins (G2): hakios
   `85f10e23b8185adf854df78f63a721a0012b6240`; UniXNU tool clone HEAD
   `46e733132a52b16fb92f12802cfbe244814e6f2b`; Mu-Silicium uefi clone
   `0ae47b9ee63aacc8bca7122e3572eecc284e92d6` + submodules
   Common/Mu `1dc35b3f9076e37e16a7838fc3da3daa3a7b9ad8`,
   Common/Mu_OEM_Sample `6d85c36cc7f45c69a2d8d9ff625d8062c1b124e0`,
   Silicium-ACPI manual init @`84da366b2d797b4605c19d61ebd469309c0dec89`
   (FD17HAKIOS1:20-29). Assembly (FD17HAKIOS1:31-38): preflight install
   rc0; Binaries order-fix (Device-Binaries @`f878f9911485d606060a08c098f25e8dd0de1324`,
   hakios Binaries/a71 restored over); stock extract `extracted 42
   drivers, missing 0`; `copied 42 efi, missing dirs: []`.
3. Board-ACPI packages patch (required or AcpiTables silently missing):
   apply `patches/fd17-board-acpi-packages.patch` — adds three
   PACKAGES_PATH roots `"{uefi}/Silicium-ACPI"`,
   `"{uefi}/Silicium-ACPI/Platforms/Samsung"`,
   `"{uefi}/Silicium-ACPI/Silicon/Qualcomm"` to hakios `a71/board.toml
   [firmware] packages` in tmp copy (FD17HAKIOS1:97-103: `Without the
   Silicium-ACPI roots … the a71/AcpiTables.inf component would silently
   not resolve`).
4. FD17 canonical deltas in FD17 order (FD17HAKIOS1:50-69, 18 APPLIES =
   15 patches + 3 script steps, :74-75), dry-run then apply each (G4):
   windows-acpi, mu-sister-sync, fv-trim-fix, moorea-fixed-acpi,
   memmap-msa, memmap-fwregions, memmap-reserved, memmap-reserved2,
   gic-timer-fix, memmap-modem, memmap-heap-fix, memmap-heap2-fix,
   el3-cnt-enable, xhci-input, dwc3-host, moorea-fixed AML step (copy 7,
   delete CSRT/MCFG), merged9 DSDT step (step 6 below), DWC3 vendor step
   (5 files byte-equal). NOT-APPLICABLE file patches and
   `sec-dxe-trace EXCLUDED` stay excluded (FD17HAKIOS1:70-72).
5. FD18 delta insert — immediately after memmap-reserved2, before
   gic-timer-fix: D1 -> D2 -> D3 -> D4 -> D5 per §2 table, form
   `patch --batch --fuzz=0 -p1 -d <uefi tmp tree> -i <patch>`, dry-run
   first (G4), offsets expected (D4 +26, D5 +5), `.rej`/`.orig` deleted
   in tmp copy (FD17HAKIOS1:106-107). Then G6 token asserts. Copyback:
   copy every patched uefi file back into hakios-devices tmp source so
   build preflight re-copy is idempotent (method FD17HAKIOS1:103-107,
   `5 files` for FD17; FD18 set = FD17 set ∪ {Sec.c, MemoryMapLib.c,
   MemoryInitPei.c} touched by D1-D5), then re-grep tokens in BOTH trees.
6. gpu-v2 ACPI branch (parallel, before iasl): scratch-copy
   `acpi/merged9/a71-merged9.dsl` (repo sha `c7941fae…435b`) under
   scratch `acpi/merged9/`; apply
   `patch --batch -p1 -d <scratch-root> -i patches/merged10-gpu0-crs-v2.patch`
   (GMU harness form, §2); checker gate G5 (`nice -n 10 python3
   scripts/check-acpi.py <patched DSL>`, expect ≥77/0/42, fail=0);
   then at FD17 merged9-step position compile patched DSL:
   `iasl -vw 6035` -> scratch `DSDT.aml`, copy to
   `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml` (FD17HAKIOS1:68,91-93
   form). Caveat carried: `union coverage identical, descriptor
   boundaries differ; whether DXKM enumerates split fragments
   identically is an on-device question` (GMUOVERLAP1:103-107) — boot
   priority: this is the only FD18 change touching Windows-visible
   ACPI resource shape; if FD18 hangs differently, gpu-v2 is first
   revert suspect (spec note, not a build blocker).
7. Build (exact FD17HAKIOS1:111-115, run from `tmp/phase-fd18<lane>/UniXNU`):
   `MAKEFLAGS=-j2 nice -n 10 ./unixnu build -j2 firmware --uefi ../uefi -D ../hakios-devices/a71`
   J2+nice-10 form: `MAKEFLAGS=-j2` + `-j2` arg + `nice -n 10`
   (FD17HAKIOS1:15,114). No separate clean step in FD17HAKIOS1 —
   freshness = step 2 fresh clone. Expect observed build line
   (FD17HAKIOS1:118): `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b DEBUG -t CLANGPDB -n 2 -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0`;
   `BUILD_RC=0`; FD = `uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd`
   3145728 B (FD17HAKIOS1:119-124).
8. Pack (exact FD17HAKIOS1:129-135 form, fd18 substitution is the spec):
   `python3 scripts/pack-bootimg.py --fd tmp/phase-fd18<lane>/uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd --out out/Mu-hakios-fd18.img --work-dir tmp/phase-fd18<lane>/work-pack --mu-src tmp/phase-fd18<lane>/uefi --dtb tmp/phase-fd18<lane>/device-tree.dtb`
   Expected output path naming convention: `out/Mu-hakios-fd18.img`
   (pattern of `out/Mu-hakios-fd17.img`, FD17HAKIOS1:131,137); rc0
   `pack-bootimg: OK`.
9. Post-build verify G7-G11 (embedded==FD, T01-T07 absent, descriptors
   89 + D3/D4 expectations, embedded DSDT==patched compile, STOP-scan).
   Any FAIL = STOP, no flash-table entry, no flash.
10. Flash-table entry 18 (G12) only after step 9 PASS + live img
    sha/size re-verify; stub dry-run proof rc0 / flash_calls=0
    (FD17PREP1 method). Build lane never `--execute`.
11. Cleanup: export any authored patch BEFORE deleting scratch
    (FD17HAKIOS1:97,181-182); delete `tmp/phase-fd18<lane>/`, verify
    absent, record df after (FD17HAKIOS1:178-180 form).

Silicium-bugless priority (PATCHMANIFEST1:79-82): D1-D5 are the
validated SILICIUMBUG1 fixes; reserved2 + memmap-heap-fix need no
re-apply beyond their canonical FD17 position (step 4). No UniXNU feed
substitution (FD17HAKIOS1:8).

## Harness

`scripts/test-fd18spec1.py` (stdlib, ≤30s): live sha/path asserts for
all 6 delta patches (MATCH vs §2/PATCHMANIFEST1 tokens; gpu-v2 assert
live == `44f75e77…` pinned token), header target parsing, source-audit
tokens (PATCHSTACK1 clean order + `patch --batch --fuzz=0 -p1`,
GMUOVERLAP1 `74/0/38` + `77/0/42`, FD17HAKIOS1 build/pack commands +
`85f10e23…`, FD17PREP1 `entries=17` method), live flash-table count ==
17, and this audit's spec tokens (verdict `FD18SPEC-READY`, all 6 shas,
`out/Mu-hakios-fd18.img`, build command verbatim, checker expectation,
gates G1-G12, entry 18). `--seed` flips D1 sha `daa822eb` -> `000822eb`
in a copy under `tmp/phase-fd18spec1/seed/` -> FAIL rc1; seed dir
self-removed. Default run removes scratch; post-cleanup run -> PASS rc0.

Evidence: `logs/phase-fd18spec1-harness.log` (PASS),
`logs/phase-fd18spec1-seed.log` (seed FAIL rc1),
`logs/phase-fd18spec1-cleanup.log` (scratch deleted, verified absent),
`logs/phase-fd18spec1-harness-postcleanup.log` (PASS rc0).

Deliverables only: this audit, `scripts/test-fd18spec1.py`,
`logs/phase-fd18spec1-*.log`. No patches authored/applied, no build.
Scratch `tmp/phase-fd18spec1/` deleted, verified absent.
