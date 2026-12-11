# FD integration build #9 — merged6 DSDT + Mu patch stack 11

Host-only, no device/flashing. Replacement parallel lane DL.
Scope in: `scripts/fd-build-windows9.sh` (FD9-PLAN.md lane DB: v9 script,
11-patch stack incl. mu-sister-sync, fv-trim, xhci-input last-Mu), merged6
DSDT via `MERGED5_DSDT` env (default remains merged5 per snapshot rule).
Source Mu tree `/home/signalss/a71/uefi` read-only (script copies to
`tmp/phase-fd9/uefi`).

## Result — PASS (no FV overflow)

| Item | Value |
|---|---|
| Build | `- Done -` first attempt, no retries (`logs/phase-fd9-build.log`, BUILD_RC=0) |
| Artifact | `out/SILICIUM_UEFI-windows9.fd` |
| sha256 | `4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc` |
| Size | 3145728 B (0x300000, expected, unchanged) |
| FVMAIN used | 9162688 / 9162752 B, **64 B free** (FD8: 8952776 / 8953856 B, 1080 B free; used **+209912 B**, total +208896 B auto-sized, free −1016 B) |
| FVMAIN_COMPACT used | 1611776 / 3145728 B, 1533952 B free (FD8: 1597000; **+14776 B** compressed) |
| iasl (merged6) | 0 Errors, 0 Warnings, 95 Remarks (preflight `logs/phase-fd9-precheck.log`; in build log) |
| Harness v9 | **PASS** exit 0, 83 PASS / 0 FAIL (`logs/phase-fd9-harness-v9.log`) |
| Harness v9 vs FD8 artifact | **FAIL** exit 1, expected — exactly 6 asserts: 2 DSDT + 4 module-absence (`logs/phase-fd9-harness-fd8-seed.log`) |
| Harness v9 seed | **FAIL** exit 1, expected — CDSP SEC +0x1000 and GIC Virt 19→27 (`logs/phase-fd9-harness-seed.log`) |
| Harness v9 built-tree memmap | **PASS** exit 0 (`logs/phase-fd9-memmap-built-tree.log`) |
| Harness v9 post-clean | **PASS** exit 0, 83/83 (`logs/phase-fd9-harness-postclean.log`) |
| Stackfix patch | **not needed** — every patch applied clean on first attempt; no `patches/a71pkg-fd9-stackfix.patch` produced |

## Method (project v9 script, executed read-only)

`scripts/fd-build-windows9.sh` sha256
`bf58209c9cf86341f2924c21c264c9e7e8f1a117b838fed25074305b3c7e5c78`
(13411 B) at inventory (`logs/phase-fd9-inventory.log`), pre-build
(`logs/phase-fd9-build-sha-start.log`) and post-build
(`logs/phase-fd9-build-sha-end.log`, `logs/phase-fd9-final-recheck.log`) —
identical at every recheck. The project script was **not edited**.
Merged6 input `acpi/merged6/a71-merged6.dsl` sha256
`428b5937c2ab305560e42d3512bdaffc411da2c9237eb7b1d0cfca12c3b142f8`
(150023 B, 3420 lines) — **identical to MERGE6-REPORT.md** at build start
(re-verified pre-build; no diff note needed), identical post-build.
Preflight on that file: iasl 0/0/95, AML 15792 B `dab10e0d…`
(`logs/phase-fd9-precheck.log`).

Command (from project root):

```bash
MERGED5_DSDT=$PWD/acpi/merged6/a71-merged6.dsl bash scripts/fd-build-windows9.sh
# -> out/SILICIUM_UEFI-windows9.fd (scratch tmp/phase-fd9/, sha+size printed)
```

## Stack (project v9 script, fresh tree copy in `tmp/phase-fd9/uefi`)

11 patch files, each applied rc0 on the first attempt (order per
FD9-PLAN.md; modem non-fatal attempt, xhci-input last Mu patch):

1. `windows-acpi` — applied
2. `mu-sister-sync` — applied (fatal; script grep-asserts Boot|3/Large|TRUE)
3. `fv-trim` — applied (fatal; DisplayReEnablerDxe INF in DXE.inc+APRIORI.inc)
4. `moorea-fixed-acpi` — applied
5. `memmap-msa` — applied
6. `memmap-fwregions` — applied
7. `memmap-reserved` — applied (offset −6)
8. `memmap-reserved2` — applied
9. `gic-timer-fix` — applied (fuzz 1, offset −1, expected after mu-sync; fatal, grep-asserted Virt=19/Hyp=16)
10. `memmap-modem` — applied clean (comment-only; non-fatal attempt, offset 26)
11. `xhci-input` — applied (offset 4; UiApp INF in DXE.inc, last Mu patch)

12. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml`; delete `CSRT.aml`/`MCFG.aml`.
13. `iasl $MERGED5_DSDT` (merged6) → DSDT.aml (0/0, 95 remarks).
14. BootShim make + stock DXE extraction + EDK2 `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`.
15. Copy FD → `out/SILICIUM_UEFI-windows9.fd`; sha256/size printed.

No `.rej` step failed; no patch needed fixing. FV generation did **not**
overflow: FVMAIN auto-sized up (total 8953856 → 9162752 B) and compressed
FVMAIN_COMPACT stayed at 51%Full — see DG flag below for the fv-trim caveat.

## DG verdict — LANDED MID-RUN, FLAGGED, STACK UNCHANGED

`acpi/DISPDXE-AUDIT.md` was **absent at lane start / precheck** and present
by lane end (sha256 `13765cbde1ddc2d749c46380649c0bbea405608b24c281e38d2cbd59c73170cb`).
Verdict: **INERT-BLOAT — drop the fv-trim hunk**; apply
`patches/a71pkg-fv-trim-fix.patch` (sha256 `700a42e7…`, comment-only,
zero INF lines) instead of fv-trim as-is. Per lane orders (build as-is,
do not modify stack/script), FD9 was built with fv-trim unchanged, so
**this artifact contains DisplayReEnablerDxe contrary to the DG verdict**.
It is panel-neutral per DG §2 (protocol Off→On only, no panel writes),
so this is an inert-bloat flag, not a known-harm flag. Next FD build
should fold fv-trim-fix in (script/stack change owned by that lane).

## Tables vs FD8 — DSDT only changed (8/9 identical)

Harness LZMA/FFS walk (`logs/phase-fd9-harness-v9.log`): 8 tables
byte-identical to FD8 inputs, CSRT/MCFG absent. DSDT delta:
**FD8 15498 B `99ba947d…` → FD9 15792 B `dab10e0d…` (+294 B)**
(merged5 → merged6 per MERGE6-REPORT.md: wifi AMSS `_DEP`, UCS0 shim,
SSVC, dep restores, touch comment).

| Table | FD9 size | FD9 sha256 (short) | vs FD8 |
|---|---|---|---|
| APIC | 724 B | `93bafa3b…` | identical |
| DBG2 | 348 B | `91ec9472…` | identical |
| DSDT | **15792 B** | `dab10e0d…` | **changed** (FD8 15498 B `99ba947d…`, +294 B) |
| FACP | 276 B | `e5e1cad2…` | identical |
| FACS | 64 B | `8a2f3c6d…` | identical |
| GTDT | 156 B | `723f7568…` | identical |
| IORT | 1921 B | `23de5c3c…` | identical |
| PPTT | 414 B | `b9519214…` | identical |
| SSDT | 61 B | `b388c764…` | identical |

DSDT == `iasl(merged6)` 15792 B `dab10e0d0b205f36834ebc421869f905921fdc60d5c06770a677113ca3f4eeb6`
(harness recompiles on demand when `tmp/phase-fd9/DSDT.aml` absent; verified post-clean).

## New FV modules (FD9 delta)

Harness part (a2) GUID/UI scan of the decompressed FV blob (FFS headers
8-aligned, type ≤0x0D — spurious GUID bytes filtered):

| Module | GUID | FFS size (FV) | .efi size (build tree) | In FD8? |
|---|---|---|---|---|
| DisplayReEnablerDxe | `BB137A47-96F3-4A7B-BFA3-BDBFF9678076` | 72288 B @ blob 0x4541c8 | 72192 B | absent (DG: drop — see flag above) |
| UiApp | `462CAA21-7614-4503-836E-8AB6F4662331` | 136288 B @ blob 0x6083f0 | 136192 B | absent |

FFS sum 208576 B accounts for the FVMAIN used delta (+209912 B with
alignment/DSDT growth). UiApp is packaged but inert (no BDS launcher/
FrontPage hook, per XHCI-AUDIT/FD9-PLAN residuals).

## Memmap + PCDs verified

Memmap unchanged from FD8 (same 4-patch stack on `MemoryMapLib.c`):
harness parses **89 descriptors**, heap partition exact (8 segments),
6 reserved2 carves exact, modem inside stock PIL Reserved with zero Conv
cover, DT classification counts {21 RESERV-OK, 9 NO-CONV-SAFE,
**0 SPLIT-NEEDED**, 1 OUTSIDE-DRAM}. Built-tree `--memmap-c` PASS.

PCDs (harness part (d), temp-apply windows-acpi → mu-sister-sync →
moorea-fixed-acpi → gic-timer-fix on copied tree, DB method): a71.dsc
cites `PcdPlatformBootTimeOut|3` / `PcdImageLargeAddressLoad|TRUE`, no
active `|0`/`|FALSE` overrides; effective **Boot=3**
(`SiliciumPkg.dsc.inc:89`), **Large=TRUE** (`MdeModulePkg.dec:1366`);
a71.dsc sets **Virt=19/Hyp=16** (lines 73/74), effective chain
**Sec=17/Intr=18** (`MooreaPkg.dsc.inc:52/53`). GIC patch rc0 with fuzz 1.

## Harness: `scripts/test-fd9.py`

Stdlib, standalone, adapted from `scripts/test-fd8.py` (read-only;
sha256 `c1f563a6…` unchanged). Part (a): test-fd8 LZMA/FFS method, DSDT
vs merged6 iasl (on demand), other 8 == FD8 inputs, CSRT/MCFG absent.
Part (a2): new-module GUID/UI asserts above. Part (b): FD8 memmap stack
logic reused (`+ a71pkg-fd9-stackfix` if present — none), 89 descriptors,
SPLIT-NEEDED==0. Part (d): GIC+Mu PCD temp-apply asserts above.
`--memmap-c`/`--skip-memmap`/`--skip-gic` as in FD8. Exit: 0 PASS, 1 FAIL,
2 BLOCKED.

Results:

- FD9 artifact + stacks: **PASS** exit 0, 83/83 asserts; built-tree
  `--memmap-c` PASS; post-clean re-run PASS (on-demand iasl).
- FD8 artifact (`--fd out/SILICIUM_UEFI-windows8.fd`): **FAIL** exit 1,
  expected discrimination — exactly 6 asserts fail (DSDT size+sha256;
  DisplayReEnablerDxe GUID+UI absent; UiApp GUID+UI absent). Other 8
  tables pass byte-identical; memmap/PCD parts are source-based and pass.
- Seed (`--seed`): **FAIL** exit 1, expected — CDSP SEC base +0x1000
  (carve exact, DT counts, reserved2 six nodes) **and** GIC Virt 19→27
  (effective + a71.dsc-set asserts).

## Repack command (boot.img v9)

`scripts/pack-bootimg.py` interface checked read-only (`--help` + source):
`--fd` is explicit-path (auto-choice prefers windows8.fd, so `--fd` is
required for v9); default `--out` is `out/Mu-a71-boot.img`.

```bash
python3 scripts/pack-bootimg.py --fd out/SILICIUM_UEFI-windows9.fd
# add --out out/Mu-a71-boot-windows9.img to keep it separate from the v8 boot.img
```

Not run in this lane (build+harness only).

## NOT included in FD9

- **gpu-imm (DK lane, pending)** — `patches/gpu-imm-complete.patch`
  (PROPOSED vs merged5, `acpi/GPUIMM-AUDIT.md` §6 merged7 integration)
  is not in merged6 and not in the v9 build stack. GPU0 `_DEP`
  IMM0/IMM1 items remain a merged7 candidate, not an FD9 defect.
- **pwrbtn (negative)** — `patches/pwrbtn-complete.patch` is
  comment-only NEGATIVE (`acpi/PWRBTN-AUDIT.md`: merged5 already complete
  via merged4+); no device block added, no stack slot in v9.
- **merged7 items** — no `acpi/merged7/` tree exists; gpu-imm and any
  other post-merged6 DSL transplants are pending merged7, not in FD9.
- **DisplayReEnabler drop (DG)** — see flag above: fv-trim-fix not
  folded in per orders; next build should drop the fv-trim hunk.
- Standing merged6 caveats unchanged (MERGE6-REPORT.md §Pending):
  `_TMP`/PEP stub bodies, PEP0 IRQ 613 dropped, iasl 95 remarks gate,
  SVMJ contradiction, SDC2 `_CID` device test, IPA/GSI windows unproven
  until device test, touch child still absent (comment-only), charger
  populations unpicked, VFE0 deliberately absent.

## Residuals / NOT proven

- No Windows boot proof: host-only build + byte-level harness only;
  nothing flashed or booted.
- **FVMAIN headroom is now 64 B free** (99%Full decompressed; was
  1080 B in FD8). FVMAIN auto-sized, so GenFv did not overflow, but any
  further module growth rides on compressed headroom
  (FVMAIN_COMPACT 1533952 B free) and the auto-size pad — flag for the
  next lane, do not trim here.
- UiApp packaged but inert (no launcher hook; no DWC3 host DXE, so
  UsbKbDxe still has no host controller — NEGATIVE part of xhci-input).
- Validator on merged6 (MERGE6-REPORT.md): exit 0, 66/0/58; the 58 WARNs
  are SKIP-completeness warnings. FD9 DSDT is iasl-clean (0/0 gate).
- reserved2 security-region carves are allocator protection only
  (no TZ configuration change), as FD8.

## Files produced by this lane

- `scripts/test-fd9.py` — new stdlib harness (tables + new modules +
  memmap + GIC/Mu PCDs; PASS on FD9, FAIL on FD8 artifact and on seed;
  sha256 `f1e293d4842152c10f76af41f973de5da4b4100eab32a36127633fd85022dc44`)
- `out/SILICIUM_UEFI-windows9.fd` — artifact (sha256 above)
- `FD9-REPORT.md` — this file
- `logs/phase-fd9-inventory.log`, `logs/phase-fd9-precheck.log`,
  `logs/phase-fd9-build-sha-start.log`, `logs/phase-fd9-build.log`,
  `logs/phase-fd9-build-sha-end.log`,
  `logs/phase-fd9-harness-v9.log`,
  `logs/phase-fd9-harness-fd8-seed.log`,
  `logs/phase-fd9-harness-seed.log`,
  `logs/phase-fd9-memmap-built-tree.log`,
  `logs/phase-fd9-harness-postclean.log`,
  `logs/phase-fd9-final-recheck.log`
- No `patches/a71pkg-fd9-stackfix.patch` (not needed: all 11 patches
  applied clean on first attempt; FVMAIN fit with 64 B free).

Scratch `tmp/phase-fd9/` (tree copy + build + harness dirs) removed
at end of lane; the harness recompiles the merged6 DSDT and rebuilds
the memmap/PCD tmp stacks on demand if re-run. Project
`scripts/fd-build-windows9.sh` untouched (sha256 `bf58209c…` at
start, pre-build, post-build and end); `scripts/fd-build-windows8.sh`,
`scripts/check-acpi.py`, `scripts/test-fd8.py` untouched.
