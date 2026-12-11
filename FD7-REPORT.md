# FD integration build #7 — merged4 DSDT + FD6 stack with GIC folded in

Host-only, no device/flashing. Replacement parallel lane CJ.
Scope in: `scripts/fd-build-windows7.sh` (FD7-PLAN.md lane CF: merged4
DSDT source + `patches/a71pkg-gic-timer-fix.patch` folded in permanently,
order reserved2 -> gic -> modem-attempt), memmap descriptor stack
unchanged (89 descriptors). `config/a71.env` sourced by the build script
only, values not printed. Source Mu tree `/home/signalss/a71/uefi`
read-only (script copies to `tmp/phase-fd7/uefi`).

## Result

| Item | Value |
|---|---|
| Build | `- Done -` first attempt, no retries (`logs/phase-fd7-build.log`) |
| Artifact | `out/SILICIUM_UEFI-windows7.fd` |
| sha256 | `9080675802a59a5fd880a5a6f95fc2fa71bdf5273235e788bf84e494221b1d54` |
| Size | 3145728 B (0x300000, expected, unchanged) |
| FVMAIN used | 8951472 / 8953856 B, 2384 B free (FD6: 8949856 used, 4000 B free) |
| FVMAIN_COMPACT used | 1596328 / 3145728 B (FD6: 1595968; +360) |
| iasl (merged4) | 0 Errors, 0 Warnings, 85 Remarks (in build log) |
| Validator (merged4, read-only run) | exit 1, 62 pass / 2 fail / 38 warn (`logs/phase-fd7-validator-merged4.log`; `scripts/check-acpi.py` sha256 `ac4d5fe1…` unchanged, not edited by this lane; see Residuals) |
| Harness v7 | **PASS** exit 0, 70 PASS / 0 FAIL (`logs/phase-fd7-harness-v7.log`) |
| Harness v7 vs FD6 artifact | **FAIL** exit 1, expected — exactly the 2 DSDT asserts (`logs/phase-fd7-harness-fd6-seed.log`) |
| Harness v7 seed | **FAIL** exit 1, expected — CDSP SEC + GIC Virt 19→27 (`logs/phase-fd7-harness-seed.log`) |
| Harness v7 built-tree memmap | **PASS** exit 0 (`logs/phase-fd7-memmap-built-tree.log`) |
| Harness v7 post-clean | **PASS** exit 0 (`logs/phase-fd7-harness-postclean.log`) |
| Stackfix patch | **not needed** — every patch applied clean on first attempt; no `patches/a71pkg-fd7-stackfix.patch` produced |

## Method (project v7 script, executed read-only)

`scripts/fd-build-windows7.sh` sha256
`5c3bda84ff684eba7eb5e828890467966679fdca28420794b81fc4b0773e4076` at
snapshot (`logs/phase-fd7-inventory.log`), pre-build and post-build
(identical, `logs/phase-fd7-build.log` header/footer). The project script
was **not edited**; no tmp-adapted copy was needed. Merged4 input
`acpi/merged4/a71-merged4.dsl` sha256
`e044df831bb59b2df2bb385270d0947dc01ac3d9a3e709327edbd46e447db9b9`,
124475 B, 2805 lines (MERGE4-REPORT.md), identical pre/post build.

Command (from project root):

```bash
bash scripts/fd-build-windows7.sh
# -> out/SILICIUM_UEFI-windows7.fd (scratch tmp/phase-fd7/, sha+size printed)
```

## Stack (project v7 script, fresh tree copy in `tmp/phase-fd7/uefi`)

8 patch files, each applied rc0 on the first attempt:

1. `patch -p1 patches/a71pkg-windows-acpi.patch` — **applied**
2. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` — **applied**
3. `patch -p1 patches/a71pkg-memmap-msa.patch` — **applied**
4. `patch -p1 patches/a71pkg-memmap-fwregions.patch` — **applied**
5. `patch -p1 patches/a71pkg-memmap-reserved.patch` — **applied**
   (offset hunk, tolerated)
6. `patch -p1 patches/a71pkg-memmap-reserved2.patch` — **applied**
7. `patch -p1 patches/a71pkg-gic-timer-fix.patch` — **applied** (fatal,
   grep-asserted Virt=19/Hyp=16 in `a71.dsc` by the script itself)
8. `patch -p1 patches/a71pkg-memmap-modem.patch` — **applied clean**
   (comment-only, neutral; non-fatal attempt after gic, rc0 here)

9. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml`;
   delete `CSRT.aml`/`MCFG.aml`.
10. `iasl acpi/merged4/a71-merged4.dsl` → DSDT.aml (0/0, 85 remarks).
11. BootShim make + stock DXE extraction + EDK2 `build -p
    Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`.
12. Copy FD → `out/SILICIUM_UEFI-windows7.fd`; sha256/size printed.

## Tables vs FD6 — DSDT only changed (8/9 identical)

Extracted from both FDs by the harness LZMA/FFS walk
(`logs/phase-fd7-table-compare.log`): **8 tables byte-identical**,
CSRT/MCFG absent in both. DSDT delta: **FD6 12577 B → FD7 14196 B
(+1619 B)** (merged3 → merged4: adspcdsp/auds-clean/ipa/bam/rmnt
fragments + BTNS BP transplant per MERGE4-REPORT.md).

| Table | FD7 size | FD7 sha256 | vs FD6 |
|---|---|---|---|
| APIC | 724 B | `93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036` | identical |
| DBG2 | 348 B | `91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b` | identical |
| DSDT | **14196 B** | `f397eb84b3b3be655c92afb15a69ed4d30e54eb5a4b23ae7b07d9ad6a87f13d2` | **changed** (FD6 12577 B `f103cd36…`) |
| FACP | 276 B | `e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062` | identical |
| FACS | 64 B | `8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda` | identical |
| GTDT | 156 B | `723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a` | identical |
| IORT | 1921 B | `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc` | identical |
| PPTT | 414 B | `b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba` | identical |
| SSDT | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` | identical |

DSDT == `iasl(merged4)` 14196 B `f397eb84…` (harness recompiles on
demand when `tmp/phase-fd7/DSDT.aml` absent; verified post-clean).
Overall FD hash differs from FD6 (`a0bf7b35…` → `90806758…`) by the DSDT
delta alone (GIC PCDs were already in FD6 via the tmp-inserted patch;
FD7 folds the same patch into the project script).

## Memmap + GIC verified

Memmap unchanged from FD6 (same 4-patch stack on `MemoryMapLib.c`):
harness parses **89 descriptors** (75 → 78 reserved → 89 reserved2,
≤128) from the tmp stack **and** from the built-tree `MemoryMapLib.c`
(`--memmap-c`, PASS). Heap partition intact (8 segments, IPA/GPU carves
exact), 6 reserved2 carves exact, modem inside stock PIL Reserved with
zero Conv cover, DT classification **SPLIT-NEEDED == 0** (counts
{21 RESERV-OK, 9 NO-CONV-SAFE, 0 SPLIT-NEEDED, 1 OUTSIDE-DRAM}, as
FD6). Full detail inherited from FD6-REPORT.md §Memmap.

GIC (folded into the project v7 script; already in FD6): harness part
(c) stack-applies windows-acpi → moorea-fixed-acpi → gic-timer-fix to
pristine tmp copies of `a71.dsc`/`a71.fdf`/`AcpiTables.inf` +
`MooreaPkg.dsc.inc` + `ArmPkg.dec`, resolves effective PCDs
(ArmPkg.dec defaults ← MooreaPkg.dsc.inc ← a71.dsc), asserts
**Virt=19, Hyp=16, Sec=17, Intr=18** — all PASS (`a71.dsc:74/75`,
`MooreaPkg.dsc.inc:52/53`). Same Virt/Hyp lines confirmed in the actual
built tree (`logs/phase-fd7-seeds.log`).

## Harness: `scripts/test-fd7.py`

Stdlib, standalone (no config values printed), adapted from
`scripts/test-fd6.py` (read-only; sha256 `00717ecc…` unchanged). Part
(a): test-fd6 LZMA/FFS method — 9 tables vs inputs (merged4 DSDT on
demand, moorea-fixed AMLs, `Common/SSDT.aml`), CSRT/MCFG absent. Part
(b): FD6 memmap stack logic reused read-only (pristine + msa →
fwregions → reserved → reserved2, + `a71pkg-fd7-stackfix` if present —
none), 89 descriptors, SPLIT-NEEDED==0, DT logic copied from
`scripts/test-memmap-reserved2.py` as in FD6. Part (c): GIC tmp stack
above. `--memmap-c`/`--skip-memmap`/`--skip-gic` as in FD6. Exit:
0 PASS, 1 FAIL, 2 BLOCKED.

Results:

- FD7 artifact + stacks: **PASS** exit 0, 70/70 asserts; built-tree
  `--memmap-c` PASS; post-clean re-run PASS (on-demand iasl).
- FD6 artifact (`--fd out/SILICIUM_UEFI-windows6.fd`): **FAIL** exit
  1, expected discrimination — exactly 2 asserts fail (`DSDT size`,
  `DSDT sha256`; FD6 DSDT 12577 B `f103cd36…` vs merged4 14196 B
  `f397eb84…`). All other tables pass; memmap/GIC parts are
  source-based and pass.
- Seed (`--seed`): **FAIL** exit 1, expected — CDSP SEC base +0x1000
  (reserved2 carve exact, DT counts, reserved2 six nodes) **and** GIC
  Virt 19→27 (`effective PcdArmArchTimerVirtIntrNum == 19`).

## NOT included in FD7

- **`acpi/extra-vfe.dsl` (BW) + `acpi/extra-dbus.dsl` (BZ)** — absent
  at the merged4 build snapshot (MERGE4-REPORT.md: vfe landed after
  the merged4 build, dbus never landed), so neither is in merged4
  and neither is in FD7. **At FD7 report time both fragments now
  exist** in the tree (vfe sha256 `23ad4bcf…`, 4712 B, JPGE only;
  dbus sha256 `a49af911…`, 5003 B) — checked at report time
  (`logs/phase-fd7-table-compare.log`). Folding them in = merged5
  recipe re-run / FD8 candidate, not an FD7 defect.
- **Touch/charger patches (CG/CH, pending)** — no
  `patches/*touch*` / `patches/*charger*` files exist at report time
  (name search, `logs/phase-fd7-table-compare.log`), so neither is
  in FD7. The pre-existing `acpi/extra-power.dsl` (zero-method
  fragment) is not a CG/CH charger patch. Standing caveat unchanged:
  no BAT1/charger in the DSDT.
- Already in merged4 (for the record): BTNS BP transplant and
  pep0-lpi no-op skip are folded into merged4 per MERGE4-REPORT.md;
  FD7 carries them via the merged4 DSDT. `patches/uke-ufs-sm7150-port.patch`
  remains a Windows-side item, not in the FD7 build stack.

## Residuals / NOT proven

- No Windows boot proof: host-only build + byte-level harness only;
  nothing flashed or booted.
- **Validator IPA dispute (CI lane)** — optional read-only validator
  run on merged4 at this lane's start: exit 1, pass=62 fail=2 warn=38,
  both FAILs are `irq-complete` on `_SB.GSI` (missing SPI 311) and
  `_SB.IPA` (missing SPI 432), identical to MERGE4-REPORT.md
  (`logs/phase-fd7-validator-merged4.log`). Checker sha256 `ac4d5fe1…`
  unchanged throughout this lane (CI lane edits it concurrently; this
  lane recorded the sha and took no dependence on its verdict). The
  FD7 DSDT is iasl-clean regardless (0 errors / 0 warnings gate),
  so the dispute does not block the FD build; it remains a
  checker-model vs fragment-model adjudication for the CI/merge
  owner.
- `_TMP` stubs, PEP stub bodies, no BAT1/charger, UCS0 pin104 stub,
  BTNS `_DSD` semantics, PEP0 IRQ 613 dropped, SVMJ `_HRV`
  contradiction — all unchanged standing caveats from
  MERGE4-REPORT.md §Pending; none is an FD7 build defect.
- reserved2 security-region carves are allocator protection only
  (no TZ configuration change), as FD6.

## Files produced by this lane

- `scripts/test-fd7.py` — new stdlib harness (tables + memmap + GIC;
  PASS on FD7, FAIL on FD6 artifact and on seed)
- `out/SILICIUM_UEFI-windows7.fd` — artifact (sha256 above)
- `FD7-REPORT.md` — this file
- `logs/phase-fd7-inventory.log`, `logs/phase-fd7-inventory2.log`,
  `logs/phase-fd7-validator-merged4.log`, `logs/phase-fd7-build.log`,
  `logs/phase-fd7-harness-v7.log`,
  `logs/phase-fd7-harness-fd6-seed.log`, `logs/phase-fd7-harness-seed.log`,
  `logs/phase-fd7-seeds.log`, `logs/phase-fd7-memmap-built-tree.log`,
  `logs/phase-fd7-table-compare.log`, `logs/phase-fd7-postclean.log`,
  `logs/phase-fd7-harness-postclean.log`,
  `logs/phase-fd7-final-recheck.log`
- No `patches/a71pkg-fd7-stackfix.patch` (not needed: all 8 patches
  applied clean on first attempt, modem and GIC included).

Scratch `tmp/phase-fd7/` (tree copy + build + harness dirs) removed
at end of lane; the harness recompiles the merged4 DSDT and rebuilds
the memmap/GIC tmp stacks on demand if re-run. Project
`scripts/fd-build-windows7.sh` untouched (sha256 `5c3bda84…` at
start, pre-build, post-build and end); `scripts/fd-build-windows6.sh`,
`scripts/check-acpi.py`, `scripts/test-fd6.py` untouched.
