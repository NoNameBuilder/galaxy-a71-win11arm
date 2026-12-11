# FD12SPEC audit — canonical FD12 build+pack execution spec (static, NO build run)

Lane FD12SPEC. Static spec only: no build, no compile, no pack, no flash,
no QEMU/emulation, no git ops this lane. Scratch only
`tmp/phase-fd12spec/` (harness `--seed` tmp audit copy), deleted and
verified absent at end. Logs: `logs/phase-fd12spec-*.log`.
Sources read: `PREFLIGHT-AUDIT.md`, `R08FD2-AUDIT.md`, `R11FD2-AUDIT.md`,
`BOOT12PACK-AUDIT.md`, `scripts/fd-build-windows11.sh` (header/defaults),
plus `PITPARSE-AUDIT.md` for the §5 BOOT-size source only. Every item
below carries its SOURCE; a step with no source is out of spec.

## 1. Pre-gates — recheck before any build (SOURCE: PREFLIGHT-AUDIT.md)

Consolidated recheck command (future main agent):
`python3 scripts/test-preflight.py` — expected PASS rc0, 13/13
(SOURCE: PREFLIGHT-AUDIT.md §Harness). Individual rechecks 1–7 below are
the spec behind it. Env **names only** — never print values
(SOURCE: PREFLIGHT-AUDIT.md header + check 3).

1. Script sha (SOURCE: PREFLIGHT-AUDIT.md check 1):
   `sha256sum scripts/fd-build-windows11.sh` == expected
   `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e`
   (prefix `f047066b…5695e`, 21520 B), and == git HEAD blob
   (`git show HEAD:scripts/fd-build-windows11.sh | sha256sum`).
2. Patches 14/14 (SOURCE: PREFLIGHT-AUDIT.md check 2): every patch
   assignment in the script exists in `patches/` — windows-acpi,
   mu-sister-sync, fv-trim-fix, xhci-input, dwc3-host, memmap-heap2-fix,
   moorea-fixed-acpi, memmap-msa, memmap-fwregions, memmap-reserved,
   memmap-reserved2, memmap-modem, gic-timer-fix, memmap-heap-fix.
   Excluded by design, never applied: `a71pkg-perfect-mu.patch`,
   `a71pkg-fv-reclaim.patch` (SOURCE: PREFLIGHT-AUDIT.md §Script inputs).
3. Env names + path existence (SOURCE: PREFLIGHT-AUDIT.md check 3):
   config defines exactly `A71_CLANG_BIN`, `A71_STOCK_XBL`,
   `MU_EDK2_DIR`, `MU_SILICIUM_SRC` (names only); recheck by test only,
   e.g. `[ -f "$A71_STOCK_XBL" ]`, `[ -d "$MU_EDK2_DIR" ]`,
   `[ -f "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ]`,
   `[ -d "$MU_EDK2_DIR/MdeModulePkg" ]`, `[ -x "$A71_CLANG_BIN/clang" ]`,
   `[ -f "$MU_SILICIUM_SRC/Platforms/Samsung/a71Pkg/a71.dsc" ]` — pass/fail
   booleans only, no values echoed.
4. DWC3 vendor 5/5 (SOURCE: PREFLIGHT-AUDIT.md check 4):
   `vendor/dwc3-host/Binaries/a71/QcomPkg/Drivers/XhciDxe/{XhciDxe.inf,
   XhciDxe.efi}` and `XhciPciEmulationDxe/{XhciPciEmulationDxe.inf,
   XhciPciEmulationDxe.efi, XhciPciEmulationDxe.depex}` all exist
   (script lines 144–151).
5. Merged8 DSL (SOURCE: PREFLIGHT-AUDIT.md check 5):
   `acpi/merged8/a71-merged8.dsl` exists (161791 B, sha256
   `4109e684…aba4d4`); scratch `iasl -vw 6035` compile (script line 263
   token, §2) rc0, AML 16357 B sha256
   `76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b`.
6. Disk free minimum (SOURCE: PREFLIGHT-AUDIT.md check 6): free bytes
   (`df -B1` available) ≥ **989855744** B (= SECLOGFD tree 941 MiB +
   FD 3145728 B). Below minimum: STOP, free space first.
7. Sentinels (SOURCE: PREFLIGHT-AUDIT.md check 7): sha256 the 10 files
   below (relative to `MU_SILICIUM_SRC`, names/paths only) **before**
   build; they must equal the pinned table. Method: record before,
   re-sha256 after build, must be identical — any change is STOP
   (SOURCE: PREFLIGHT-AUDIT.md check 7; same before/after gate,
   6-file subset, in R08FD2-AUDIT.md §Safety gate and
   R11FD2-AUDIT.md §Safety gate). `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf`
   is created by step 1, absent in pristine SRC by design — excluded
   (SOURCE: PREFLIGHT-AUDIT.md check 7 note).

| Sentinel file (rel. `MU_SILICIUM_SRC`) | sha256 |
|---|---|
| `Platforms/Samsung/a71Pkg/a71.dsc` | `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` |
| `Platforms/Samsung/a71Pkg/a71.fdf` | `1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f` |
| `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| `BootShim/BootShim.bin` | `3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd` |
| `Resources/DTBs/a71.dtb` | `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14` |
| `Resources/ramdisk` | `b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259` |
| `Resources/Scripts/mkbootimg.py` | `55037fd1a6d6cd861add76c2083d5d4321373bf714acae3f6a40deb004c27d47` |
| `Platforms/Samsung/a71Pkg/Include/DXE.inc` | `80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3` |
| `Platforms/Samsung/a71Pkg/Include/APRIORI.inc` | `44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a` |
| `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc` | `8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132` |

## 2. Build — tmp-copy method, canonical defaults, J2 (SOURCE: R08FD2-AUDIT.md, R11FD2-AUDIT.md, script)

Tmp-copy method (SOURCE: R08FD2-AUDIT.md §Safety gate/§Build;
R11FD2-AUDIT.md §Safety gate/§Build): future build runs a **tmp copy**
of `scripts/fd-build-windows11.sh` under its own scratch
(`tmp/phase-fd12/`, spec proposal following the R08FD2/R11FD2 pattern),
never the pristine SRC tree. Copy-semantics proof (script tokens):
line 159 `rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"`
copies SRC→`$SCRATCH/uefi`; line 166 `patch --batch -p1 -d "$UEFI" -i "$pf"`
applies patches only under the scratch copy; pristine SRC stays untouched
(SOURCE: PREFLIGHT-AUDIT.md verdict; R11FD2-AUDIT.md §Safety gate).
Tmp-copy edits allowed — only these three (SOURCE: R08FD2-AUDIT.md
§Build; R11FD2-AUDIT.md §Build): (a) SCRATCH re-guarded to
`tmp/phase-fd12` only (script lines 64, 154–156 pattern), (b) EDK2
`-n 2` cap (§2 J2 note below), (c) FD output to scratch
`out-fd/SILICIUM_UEFI-fd12.fd` (pattern: `SILICIUM_UEFI-r08rev.fd` /
`-r11rev.fd`; canonical `out/SILICIUM_UEFI-windows11.fd` untouched).
`bash -n` OK on the tmp copy before running (SOURCE: R08FD2-AUDIT.md §Build).

Canonical-defaults assertions (SOURCE: script header lines 28–38, 99;
R08FD2-AUDIT.md §Build; R11FD2-AUDIT.md §Build):

- No `MERGED8_DSDT` override (also no `MERGED7_DSDT`, `MERGED6_DSDT`):
  all three unset via env (J2 lines below) so script line 99 default
  applies verbatim: `MERGED6_DSL="${MERGED8_DSDT:-${MERGED7_DSDT:-${MERGED6_DSDT:-$ROOT/acpi/merged8/a71-merged8.dsl}}}"`
  (SOURCE: `scripts/fd-build-windows11.sh:99`; PREFLIGHT-AUDIT.md check 5).
- No `FD11_ALLOW_NO_HEAP2` override (never set for a real build,
  SOURCE: script lines 32–38, 105–111; PREFLIGHT-AUDIT.md §Script inputs).
- Heap-fix step present, fatal, verbatim script tokens (SOURCE:
  `scripts/fd-build-windows11.sh:221-222`): line 221
  `apply_patch memmap-heap-fix "$PATCH_HEAP" "$MEMMAP_C_REL" fatal`;
  line 222 `grep -q '{"DXE Heap", 0x9A917000' "$UEFI/$MEMMAP_C_REL" || fail "memmap-heap-fix: exact DXE Heap descriptor missing in MemoryMapLib.c"`.
  Assert `memmap-heap-fix` + `memmap-heap2-fix` PATCH lines in the build
  log, rc0 (SOURCE: R08FD2-AUDIT.md §Build; R11FD2-AUDIT.md §Build —
  canonical applies both literal, no omit/rename/neutralize).

J2 command lines, verbatim spec (SOURCE: R08FD2-AUDIT.md §Build;
R11FD2-AUDIT.md §Build — identical form both lanes):

```
export MAKEFLAGS=-j2
timeout 1500 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
  -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
  bash tmp/phase-fd12/fd-build-fd12.sh > logs/phase-fd12-build.log 2>&1
```

`-n 2` adjustment note (SOURCE: R08FD2-AUDIT.md §Caps;
R11FD2-AUDIT.md §Caps): canonical script line 304 hardcodes EDK2
`build ... -n 4` and ignores `MAKEFLAGS` for EDK2 jobs (BootShim
`make`, script line 293, is the only `MAKEFLAGS` consumer). The tmp
copy therefore sets EDK2 `-n 2` (commented `FD12 cap`) — J2 = 
`MAKEFLAGS=-j2` exported + EDK2 `-n 2` in tmp copy + `nice -n 10`
wrapper. Timeout 1500s. Actuals: EDK2 total ~58s R11FD2 / ~40s
R08FD2 (SOURCE: R11FD2-AUDIT.md §Build; R08FD2-AUDIT.md §Build).
No higher parallelism anywhere.

## 3. FD verify — size, sha record, counts, strings (SOURCE: R08FD2-AUDIT.md §Verify, R11FD2-AUDIT.md §Verify)

- Size: built FD exactly **3145728** B (`stat` size assert)
  (SOURCE: R08FD2-AUDIT.md §Build table; R11FD2-AUDIT.md §Build table).
- sha256 record: `sha256sum` the built FD and pin that sha into the
  pack-verify step (§4); record-and-pin method, no pre-pinned FD12 sha
  exists before the build (SOURCE: R08FD2-AUDIT.md §Build/§Harness;
  R11FD2-AUDIT.md §Build/§Harness).
- Descriptor counts, both methods == **89** (canonical expect 89;
  SOURCE: R08FD2-AUDIT.md §Verify headline "89−2" brief arithmetic =
  canonical 89, and script line 205 comment `reserved2 (89)`):
  (a) source regex — 8-field descriptor tokens in built-tree
  `MemoryMapLib.c` == 89; (b) FD parse — stride 0x48 = 72 B from
  `SEC DEBUG/LOG` at `0xc070`, Name[32]+Addr/Len u64 == 89
  (SOURCE: R08FD2-AUDIT.md §Verify; R11FD2-AUDIT.md §Verify — same
  two methods, their counts 88/86 for the omit variants).
- Strings raw FD (runner): `DXE Heap\0` **2** / `DXE Heap Upper` **0**
  (DXE Heap 2/Upper 0) (SOURCE: R08FD2-AUDIT.md §Verify; R11FD2-AUDIT.md §Verify).
- Strings inner (parsed descriptor array): `DXE Heap` 1 / Upper 0,
  parsed `DXE Heap 0x9A917000+0x012E9000` Conv expected (heap-fix
  target addr/len, SOURCE: script line 222; R08FD2-AUDIT.md §Verify
  inner parse). Raw+inner tokens must agree (SOURCE: R11FD2-AUDIT.md §Verify).
- WLAN present: raw `WLAN MSA` == 1, inner present 1
  (`0x9A700000+0x180000` Reserv) — canonical keeps the msa step, so
  WLAN is present, unlike R08-only (SOURCE: R11FD2-AUDIT.md §Verify;
  script line 206 `apply_patch memmap-msa ... fatal`).

## 4. Pack — BOOT12PACK method, distinct output name (SOURCE: BOOT12PACK-AUDIT.md, R08FD2-AUDIT.md §Pack, R11FD2-AUDIT.md §Pack)

Method verbatim: `scripts/pack-bootimg.py`, Android header v1, gzip
`mtime=0`; only `--fd`/`--out`/`--work-dir` names change (SOURCE:
BOOT12PACK-AUDIT.md §Pack; R08FD2-AUDIT.md §Pack; R11FD2-AUDIT.md §Pack).

**Collision warning** (SOURCE: BOOT12PACK-AUDIT.md title/§Pack/§Verify):
`out/Mu-a71-boot12.img` is **already used** by BOOT12PACK — the old-FD
canonical repack (input FD sha `b6444567…a82`, img 1564672 B, sha256
`81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`).
Do NOT use or overwrite that name for FD12. Spec proposal (this lane,
distinct name): input FD `tmp/phase-fd12/out-fd/SILICIUM_UEFI-fd12.fd`
(§2 tmp-copy output), output **`out/Mu-a71-boot12-fd12.img`**:

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-fd12/out-fd/SILICIUM_UEFI-fd12.fd \
  --out out/Mu-a71-boot12-fd12.img \
  --work-dir tmp/phase-fd12/work-pack
```

If `out/Mu-a71-boot12-fd12.img` already exists at build time: STOP,
pick a new distinct name, never overwrite `Mu-a71-boot12.img`.
Verify lines (SOURCE: BOOT12PACK-AUDIT.md §Verify table;
R11FD2-AUDIT.md §Pack embedded verify): record img size + `sha256sum`;
header `ANDROID!` v1; gzip decompresses to EOF, mtime 0, plain
3146192 B = BootShim 464 B byte-equal (sha `33465060…ce4bfd`) + FD
**byte-equal** to the built FD (embedded-cmp: FD tail `cmp` against
§3 pinned sha); embedded raw `WLAN MSA` 1 / `DXE Heap\0` 2 /
`DXE Heap Upper` 0.

## 5. Flash gate (SOURCE: BOOT12PACK-AUDIT.md §NOT a hang-fix — flash gate; PITPARSE-AUDIT.md)

NOT part of the build: flash only on explicit user go-ahead AND BOOT partition size from pit-parse (`scripts/pit-parse.py` on real `heimdall print-pit` output, BOOT-SIZE-NOT-FOUND = STOP, never invented) ≥ img size — otherwise STOP, no flash (flash itself main-agent-only per BOOT12PACK-AUDIT.md).

## Harness / cleanup (this spec lane)

`scripts/test-fd12spec.py` (stdlib, reads only): live script sha ==
`f047066b…` pin, script tokens (rsync line 159, heap-fix lines
221–222, canonical `-n 4` line 304), audit tokens (`MAKEFLAGS=-j2`,
`-n 2`, 3145728, `timeout 1500`, `nice -n 10`, 989855744, 89-expect,
distinct pack name + boot12 collision sha, flash-gate line), live
`MemoryMapLib.c` sentinel pin. `--seed`: flip size token 3145728 →
3145729 in a tmp audit copy under `tmp/phase-fd12spec/`; seeded verify
must FAIL rc1, production audit untouched (sha before/after), seed
copy + scratch dir removed.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-fd12spec.py` | PASS rc0 | `logs/phase-fd12spec-harness.log` |
| `nice -n 10 python3 scripts/test-fd12spec.py --seed` | FAIL rc1 expected | `logs/phase-fd12spec-seed.log` |
| post-cleanup harness | PASS rc0 | `logs/phase-fd12spec-harness-postclean.log` |
| post-cleanup `--seed` | FAIL rc1 expected | `logs/phase-fd12spec-seed-postclean.log` |

Cleanup: `tmp/phase-fd12spec/` deleted, verified absent
(`logs/phase-fd12spec-cleanup.log`). Deliverables only: this audit,
`scripts/test-fd12spec.py`, `logs/phase-fd12spec-*.log`. No build run.
