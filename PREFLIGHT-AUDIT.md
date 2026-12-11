# PREFLIGHT audit — canonical FD build preflight (host-only, no build run)

Lane PREFLIGHT. No FD build, no flash, no device ops. Scratch only
`tmp/phase-preflight/` (manual `iasl` compile + harness scratch), deleted
and verified absent at end; harness also self-cleans its subdir.
No git ops except read-only `git show HEAD:scripts/fd-build-windows11.sh`
sha compare. `config/a71.env` read for var **names only**; values never
printed in this audit, harness output, or logs. Sources:
`scripts/fd-build-windows11.sh`, `FD11BUILD2-AUDIT.md` (canonical rebuild
PASS method), `SECLOGFD-AUDIT.md` (rsync-copy gate + sentinel method).
Logs: `logs/phase-preflight-*.log`.

## Verdict

**PREFLIGHT PASS — all 7 checks pass, nothing missing.** Canonical
`scripts/fd-build-windows11.sh` is byte-identical to the expected sha and
to git HEAD, all applied patches / env inputs / DWC3 vendor files /
merged8 DSL are present, DSL compiles (script-default path) to the
recorded AML, disk free is >> build need, SRC sentinels recorded below
for post-build compare (script copies SRC via `rsync -a` to scratch and
patches only the copy — `SECLOGFD-AUDIT.md` gate, script lines 159/166).

## Script inputs (read from `scripts/fd-build-windows11.sh`)

Env vars read: required — `A71_STOCK_XBL`, `MU_EDK2_DIR`,
`A71_CLANG_BIN`; with in-repo default but config-defined —
`MU_SILICIUM_SRC`. Optional — `MERGED8_DSDT` > `MERGED7_DSDT` >
`MERGED6_DSDT` > default `acpi/merged8/a71-merged8.dsl`,
`FD11_VENDOR_DWC3` (default `vendor/dwc3-host/Binaries`),
`FD11_ALLOW_NO_HEAP2` (dry-test override only), `FD11_SCRATCH`
(default `tmp/phase-fd11`), `FD_BUILD_TYPE` (default `DEBUG`),
`UNIXNU_PACKAGES`. Config/a71.env defines exactly the four names
`A71_CLANG_BIN`, `A71_STOCK_XBL`, `MU_EDK2_DIR`, `MU_SILICIUM_SRC`.

Patch steps applied in order (14):
windows-acpi → mu-sister-sync → fv-trim-fix → moorea-fixed-acpi →
memmap-msa → memmap-fwregions → memmap-reserved → memmap-reserved2 →
gic-timer-fix → memmap-modem (non-fatal) → memmap-heap-fix →
memmap-heap2-fix → xhci-input → dwc3-host (LAST).
Patch files mentioned in comments but **not** applied (excluded by
design): `a71pkg-perfect-mu.patch`, `a71pkg-fv-reclaim.patch`.

## Checklist

| # | Check | Verdict | Evidence |
|---|---|---|---|
| 1 | Script sha == expected `f047066b…5695e` AND == git HEAD blob | **PASS** | working sha256 `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (21520 B); `git show HEAD:scripts/fd-build-windows11.sh` sha256 identical (`logs/phase-preflight-collect.log`, harness 1a/1b) |
| 2 | Every patch referenced by script steps exists in `patches/` | **PASS** | 14/14 applied patch assignments exist, missing=[]: windows-acpi, mu-sister-sync, fv-trim-fix, xhci-input, dwc3-host, memmap-heap2-fix, moorea-fixed-acpi, memmap-msa, memmap-fwregions, memmap-reserved, memmap-reserved2, memmap-modem, gic-timer-fix, memmap-heap-fix (`logs/phase-preflight-collect2.log`, harness check 2) |
| 3 | Env: config defines each required var name; named paths exist | **PASS** | names only: `A71_CLANG_BIN`, `A71_STOCK_XBL`, `MU_EDK2_DIR`, `MU_SILICIUM_SRC` all defined/nonempty; `MU_SILICIUM_SRC` dir (+ `Platforms/Samsung/a71Pkg/a71.dsc` file), `MU_EDK2_DIR` dir (+ `MdeModulePkg` dir, script-required `BaseTools/Source/C/bin/GenFw` file), `A71_STOCK_XBL` file, `A71_CLANG_BIN` dir (+ executable `clang`). Existence only, no values dumped (harness 3a–3e) |
| 4 | `vendor/dwc3-host` binaries 5/5 | **PASS** | `vendor/dwc3-host/Binaries/a71/QcomPkg/Drivers/XhciDxe/{XhciDxe.inf 503 B, XhciDxe.efi 98304 B}`, `XhciPciEmulationDxe/{XhciPciEmulationDxe.inf 620 B, XhciPciEmulationDxe.efi 40960 B, XhciPciEmulationDxe.depex 234 B}` (script lines 144–151 tokens; harness check 4) |
| 5 | `acpi/merged8/a71-merged8.dsl` exists; AML sha vs recorded `76b4f20f…68b` | **PASS** | DSL present 161791 B sha256 `4109e684…aba4d4`. Script compiles DSL itself (line 263: `iasl -vw 6035 -p "$SCRATCH/DSDT" "$MERGED6_DSL"`, default = merged8), so replicated exactly that in scratch only (`logs/phase-preflight-iasl.log`, harness 5b/5c): rc0, AML 16357 B sha256 `76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b` == recorded |
| 6 | Disk free ≥ build need | **PASS** | free **17309741056 B** at post-cleanup harness run (`df`: 17G avail, 97% — free fell from 23.8G during lane, still >> need); need = SECLOGFD tree 941 MiB + FD 3145728 B = **989855744 B** (harness check 6) |
| 7 | Sentinel shas of `MU_SILICIUM_SRC` patched files recorded | **PASS** | 10 files below (SECLOGFD 7 + patched DXE.inc/APRIORI.inc/SiliciumPkg.dsc.inc), all present in pristine SRC, shas recorded for post-build compare; harness asserts equality (check 7). Note: `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf` is **created** by windows-acpi step 1 (`@@ -0,0 +1,19 @@`), absent in pristine SRC by design — excluded from sentinels |

Sentinel sha256 (pre-build, relative to `MU_SILICIUM_SRC`; post-build
must be identical — script rsync-copies SRC, patches copy only):

| File | sha256 |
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

(Full shas match SECLOGFD truncated prefixes for the first 7.)

## Harness / seed

`scripts/test-preflight.py` (stdlib): live asserts for checks 1–7
(script sha work==HEAD==expected; applied patches parsed from script
assignments; env names-only + path existence incl. `MdeModulePkg` /
`clang`; vendor 5/5; DSL sha/size + scratch `iasl -vw 6035` AML
sha/size; disk free ≥ need; sentinel sha equality). `--seed` flips
expected script sha prefix (`f047066b…` → `0047066b…`).

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-preflight.py` | **PASS rc0**, 13/13 subchecks | `logs/phase-preflight-harness.log` |
| `python3 scripts/test-preflight.py --seed` | **FAIL rc1** expected, 1 assert (1a) | `logs/phase-preflight-seed.log` |
| post-cleanup harness | **PASS rc0** | `logs/phase-preflight-harness-postclean.log` |
| post-cleanup `--seed` | **FAIL rc1** expected, same 1 assert | `logs/phase-preflight-seed-postclean.log` |

## Cleanup / deliverables

- `tmp/phase-preflight/` (manual DSL compile + harness scratch)
  deleted; harness self-cleans its subdir and parent. Verified absent
  after post-cleanup harness + seed runs
  (`logs/phase-preflight-cleanup.log`).
- Deliverables only: this audit, `scripts/test-preflight.py`,
  `logs/phase-preflight-*.log` (collect, collect2, iasl, harness,
  seed, harness-postclean, seed-postclean, cleanup).
  No build output produced.
