# FD integration build #6 — merged3 DSDT + FD5 stack + GIC timer patch

Host-only, no device/flashing. Replacement parallel lane BT.
Scope in: FD5 stack (`scripts/fd-build-windows5.sh` method, read-only,
sha256 `444fc6a2…` at snapshot) with the v6 DSDT source swapped to
`acpi/merged3/a71-merged3.dsl` (sha256 `07418191…`, MERGE3-REPORT.md:
iasl 0/0/69, validator exit 0), memmap descriptor stack unchanged
(89 descriptors), plus `patches/a71pkg-gic-timer-fix.patch` applied
LAST in the patch stack (Virt=19/Hyp=16 timer PCDs, acpi/GIC-AUDIT.md).
`config/a71.env` sourced by the build script, values not printed.
Source Mu tree read-only (copied to `tmp/phase-fd6/uefi` only).

## Result

| Item | Value |
|---|---|
| Build | `- Done -` first attempt, no retries (`logs/phase-fd6-build.log`) |
| Artifact | `out/SILICIUM_UEFI-windows6.fd` |
| sha256 | `a0bf7b35393935fa72a0ef58530bb4764c5359553818dbe1cb2b9c0608e34f96` |
| Size | 3145728 B (0x300000, expected, unchanged) |
| FVMAIN used | 8949856 / 8953856 B, 4000 B free (FD5: 8949840 used, 4016 B free) |
| FVMAIN_COMPACT used | 1595968 / 3145728 B (FD5: 1595984; −16) |
| iasl (merged3) | 0 Errors, 0 Warnings, 69 Remarks (in build log) |
| Validator (merged3, read-only run) | exit 0, 51 pass / 0 fail / 21 warn (`logs/phase-fd6-validator-merged3.log`; `scripts/check-acpi.py` sha256 `ac4d5fe1…` unchanged throughout, not edited) |
| Harness v6 (FD6) | **PASS** exit 0, 70 PASS / 0 FAIL (`logs/phase-fd6-harness-v6.log`) |
| Harness v6 vs FD5 artifact | **FAIL** exit 1, expected — exactly the 2 DSDT asserts (`logs/phase-fd6-harness-fd5-seed.log`) |
| Harness v6 seed | **FAIL** exit 1, expected — CDSP SEC + GIC Virt 19→27 (`logs/phase-fd6-harness-seed.log`) |
| Harness v6 built-tree memmap | **PASS** exit 0 (`logs/phase-fd6-memmap-built-tree.log`) |
| Harness v6 post-clean | **PASS** exit 0 (`logs/phase-fd6-harness-postclean.log`) |
| Stackfix patch | **not needed** — every patch applied clean on first attempt; no `patches/a71pkg-fd6-stackfix.patch` produced |

## Method (BO v6 script + tmp-adapted copy with GIC insert)

`scripts/fd-build-windows6.sh` was present at start (BO prep lane) and
stable: sha256 `48472d8c1601066dfc8903bc50d1f1ab76838237b21e19704f03c55e4426163e`
at snapshot (`logs/phase-fd6-inventory.log`), rechecked before build
(`logs/phase-fd6-prebuild-recheck.log`, identical) and after build
(identical). It has **no GIC patch** (FD5 stack + merged3 DSDT only).

Per lane spec the project v6 script was **not edited**. Instead a
tmp-adapted copy `tmp/phase-fd6/fd-build-windows6-adapted.sh`
(sha256 `adbbf50e…`, diff in `logs/phase-fd6-adapted-diff.log`) was
executed read-only from scratch. Deltas vs the project script, only:

1. `ROOT` pinned to the project dir (copy lives in tmp, so
   `dirname $0`/.. is wrong) — no other path change.
2. After its patch steps (after the non-fatal modem step), insert:
   `PATCH_GIC=…/a71pkg-gic-timer-fix.patch` +
   `apply_patch gic-timer-fix … fatal` — i.e. **GIC patch LAST**.

`acpi/GIC-STACK-AUDIT.md` (BQ lane) was absent at snapshot, prebuild
recheck and report time, so the GIC position follows the
`acpi/GIC-AUDIT.md` hypothesis (patch lands in `a71.dsc`
`[PcdsFixedAtBuild]` after the Moorea include; LAST in stack). The
project v6 script remains BO's; the FD7 script lane can fold the GIC
step in permanently.

## Stack (tmp-adapted copy, fresh tree copy in `tmp/phase-fd6/uefi`)

1. `patch -p1 patches/a71pkg-windows-acpi.patch` — **applied**
2. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` — **applied**
3. `patch -p1 patches/a71pkg-memmap-msa.patch` — **applied**
4. `patch -p1 patches/a71pkg-memmap-fwregions.patch` — **applied**
5. `patch -p1 patches/a71pkg-memmap-reserved.patch` — **applied**
6. `patch -p1 patches/a71pkg-memmap-reserved2.patch` — **applied**
7. `patch -p1 patches/a71pkg-memmap-modem.patch` — **applied clean**
   (comment-only, neutral; non-fatal as in v5)
8. `patch -p1 patches/a71pkg-gic-timer-fix.patch` — **applied** (LAST,
   tmp insert; adds Virt=19/Hyp=16 to `a71.dsc`)
9. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml`;
   delete `CSRT.aml`/`MCFG.aml`.
10. `iasl acpi/merged3/a71-merged3.dsl` → DSDT.aml (0/0, 69 remarks).
11. BootShim make + stock DXE extraction + EDK2 `build -p
    Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`.
12. Copy FD → `out/SILICIUM_UEFI-windows6.fd`; sha256/size printed.

## Tables vs FD5 — DSDT only changed (8/9 identical)

Extracted from both FDs by the harness LZMA/FFS walk
(`logs/phase-fd6-table-compare.log`): **8 tables byte-identical**,
CSRT/MCFG absent in both. DSDT delta: **FD5 12563 B → FD6 12577 B
(+14 B)** (merged2 → merged3 delta: SDC2 `_CID PNP0D40`, subsys
comment, MMU `_HRV` inherited from perfect3 base per MERGE3-REPORT).

| Table | FD6 size | FD6 sha256 | vs FD5 |
|---|---|---|---|
| APIC | 724 B | `93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036` | identical |
| DBG2 | 348 B | `91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b` | identical |
| DSDT | **12577 B** | `f103cd360d1d5ab874dd36f830f3ee39f775f3d9844b9c4291aef1fcd2553791` | **changed** (FD5 12563 B `dcfebbd1…`) |
| FACP | 276 B | `e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062` | identical |
| FACS | 64 B | `8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda` | identical |
| GTDT | 156 B | `723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a` | identical |
| IORT | 1921 B | `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc` | identical |
| PPTT | 414 B | `b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba` | identical |
| SSDT | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` | identical |

DSDT == `iasl(merged3)` 12577 B (harness recompiles on demand when
`tmp/phase-fd6/DSDT.aml` absent; verified post-clean). Overall FD hash
differs from FD5 (`b2aba292…` → `a0bf7b35…`) from the DSDT + GIC PCD
delta.

## Memmap + GIC verified

Memmap unchanged from FD5 (same 4-patch stack on `MemoryMapLib.c`):
harness parses **89 descriptors** (75 → 78 reserved → 89 reserved2,
≤128) from the tmp stack **and** from the built-tree
`MemoryMapLib.c` (`--memmap-c`, PASS). Heap partition intact (8
segments, IPA/GPU carves exact), 6 reserved2 carves exact, modem
inside stock PIL Reserved with zero Conv cover, DT classification
**SPLIT-NEEDED == 0** (counts {21 RESERV-OK, 9 NO-CONV-SAFE,
0 SPLIT-NEEDED, 1 OUTSIDE-DRAM}, as FD5). Full detail inherited from
FD5-REPORT.md §Memmap.

GIC (new in FD6): harness part (c) stack-applies windows-acpi →
moorea-fixed-acpi → gic-timer-fix (LAST) to pristine tmp copies of
`a71.dsc`/`a71.fdf`/`AcpiTables.inf` + `MooreaPkg.dsc.inc` +
`ArmPkg.dec`, resolves effective PCDs (ArmPkg.dec defaults ←
MooreaPkg.dsc.inc ← a71.dsc), asserts **Virt=19, Hyp=16, Sec=17,
Intr=18** — all PASS (`a71.dsc:74/75`, `MooreaPkg.dsc.inc:52/53`).
Same values confirmed in the actual built tree
(`logs/phase-fd6-table-compare.log`).

## Harness: `scripts/test-fd6.py`

Stdlib, standalone (no config values printed), adapted from
`scripts/test-fd5.py` (read-only; sha256 `9e5c4809…`). Part (a):
test-fd5 LZMA/FFS method — 9 tables vs inputs (merged3 DSDT on
demand, moorea-fixed AMLs, `Common/SSDT.aml`), CSRT/MCFG absent.
Part (b): FD5 memmap stack logic reused read-only (pristine +
msa → fwregions → reserved → reserved2, + `a71pkg-fd6-stackfix` if
present — none), 89 descriptors, SPLIT-NEEDED==0, DT logic copied
from `scripts/test-memmap-reserved2.py` as in FD5. Part (c): GIC tmp
stack above. `--memmap-c`/`--skip-memmap`/`--skip-gic` as in FD5.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.

Results:

- FD6 artifact + stacks: **PASS** exit 0, 70/70 asserts
  (FD5's 66 + 4 GIC PCDs); built-tree `--memmap-c` PASS; post-clean
  re-run PASS.
- FD5 artifact (`--fd out/SILICIUM_UEFI-windows5.fd`): **FAIL**
  exit 1, expected discrimination — exactly 2 asserts fail
  (`DSDT size`, `DSDT sha256`; FD5 DSDT 12563 B `dcfebbd1…` vs
  merged3 12577 B `f103cd36…`). All other tables pass; memmap/GIC
  parts are source-based and pass.
- Seed (`--seed`): **FAIL** exit 1, expected — CDSP SEC base
  +0x1000 (3 memmap asserts, as FD5) **and** GIC Virt 19→27
  (`effective PcdArmArchTimerVirtIntrNum == 19`).

## NOT included in FD6

- **`patches/pep0-lpi-fix.patch` (BI lane)** — **PRESENT at report
  time** (sha256 `3a3de7fb…`; it landed after the merged3 snapshot,
  where MERGE3-REPORT records it absent at every recheck). It is
  therefore **not in merged3** and **not in FD6**: CPU `_LPI`×8 stay
  the sister-pattern fragment bodies (FFixedHW PSCI encodings
  unproven on SM7150). Folding it in = merged4 recipe re-run.
- **UKE port (Windows-side)** — `patches/uke-ufs-sm7150-port.patch`
  exists in the tree but is not in the FD6 build stack (Windows
  driver port lane, not an FD DSDT/PCD input); not included.
- **BTNSPON BP patch (pending)** — no `patches/*btnspon*` / BP patch
  file exists at report time; → merged4/FD7. (The DSL-side BTNS
  `PullUp` fix is already in merged3 via the merge3 recipe; that is
  a different item from the pending BP patch.)
- `acpi/GIC-STACK-AUDIT.md` (BQ lane) — still absent at report time;
  GIC position per GIC-AUDIT.md hypothesis above, not BQ-confirmed.

## Residuals / NOT proven

- No Windows boot proof: host-only build + byte-level harness only;
  nothing flashed or booted.
- GIC stack position (LAST) is the GIC-AUDIT order hypothesis;
  BQ's GIC-STACK-AUDIT has not landed to confirm it. The patch
  applies clean last and the built DSC carries Virt=19/Hyp=16
  (harness-verified), but ordering vs future stack members is
  unconfirmed by that audit.
- `_TMP` stubs, PEP stub bodies, no BAT1/charger, UCS0 pin104 stub,
  BTNS `_DSD` semantics, PEP0 IRQ 613 dropped, SVMJ `_HRV`
  contradiction — all unchanged standing caveats from
  MERGE3-REPORT §Pending; none is an FD6 build defect.
- reserved2 security-region carves are allocator protection only
  (no TZ configuration change), as FD5.

## Files produced by this lane

- `scripts/test-fd6.py` — new stdlib harness (tables + memmap + GIC;
  PASS on FD6, FAIL on FD5 artifact and on seed)
- `out/SILICIUM_UEFI-windows6.fd` — artifact (sha256 above)
- `FD6-REPORT.md` — this file
- `logs/phase-fd6-inventory.log`, `logs/phase-fd6-prebuild-recheck.log`,
  `logs/phase-fd6-adapted-diff.log`, `logs/phase-fd6-validator-merged3.log`,
  `logs/phase-fd6-build.log`, `logs/phase-fd6-harness-v6.log`,
  `logs/phase-fd6-harness-fd5-seed.log`, `logs/phase-fd6-harness-seed.log`,
  `logs/phase-fd6-memmap-built-tree.log`,
  `logs/phase-fd6-table-compare.log`,
  `logs/phase-fd6-harness-postclean.log`
- No `patches/a71pkg-fd6-stackfix.patch` (not needed: all patches
  applied clean on first attempt, modem and GIC included).

Scratch `tmp/phase-fd6/` (tree copy + build + harness dirs + adapted
script) removed at end of lane; the harness recompiles the merged3
DSDT and rebuilds the memmap/GIC tmp stacks on demand if re-run.
Project `scripts/fd-build-windows6.sh` untouched (sha256 `48472d8c…`
at start, prebuild and end); `scripts/fd-build-windows5.sh`,
`scripts/check-acpi.py`, `scripts/test-fd5.py` untouched.
