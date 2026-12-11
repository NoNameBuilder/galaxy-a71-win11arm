# FD integration build #8 — merged5 DSDT + FD7 stack unchanged

Host-only, no device/flashing. Replacement parallel lane CS.
Scope in: `scripts/fd-build-windows8.sh` (FD8-PLAN.md lane CN: merged5
DSDT source, MODE=merged5-present prep-verified), FD7 stack unchanged
(8 patches incl. GIC folded in, gic last fatal patch), memmap descriptor
stack unchanged (89 descriptors). `config/a71.env` sourced by the build
script only, values not printed. Source Mu tree `/home/signalss/a71/uefi`
read-only (script copies to `tmp/phase-fd8/uefi`).

## Result

| Item | Value |
|---|---|
| Build | `- Done -` first attempt, no retries (`logs/phase-fd8-build.log`) |
| Artifact | `out/SILICIUM_UEFI-windows8.fd` |
| sha256 | `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` |
| Size | 3145728 B (0x300000, expected, unchanged) |
| FVMAIN used | 8952776 / 8953856 B, 1080 B free (FD7: 8951472 used, 2384 B free; **+1304 B**) |
| FVMAIN_COMPACT used | 1597000 / 3145728 B (FD7: 1596328; +672) |
| iasl (merged5) | 0 Errors, 0 Warnings, 95 Remarks (in build log; preflight `logs/phase-fd8-preflight.log`) |
| Validator (merged5, read-only run) | exit 0, 66 pass / 0 fail / 58 warn (`logs/phase-fd8-validator-merged5.log`; `scripts/check-acpi.py` v8 sha256 `2c2c46a1…`, unchanged, not edited by this lane) |
| Harness v8 | **PASS** exit 0, 70 PASS / 0 FAIL (`logs/phase-fd8-harness-v8.log`) |
| Harness v8 vs FD7 artifact | **FAIL** exit 1, expected — exactly the 2 DSDT asserts (`logs/phase-fd8-harness-fd7-seed.log`) |
| Harness v8 seed | **FAIL** exit 1, expected — CDSP SEC + GIC Virt 19→27 (`logs/phase-fd8-harness-seed.log`) |
| Harness v8 built-tree memmap | **PASS** exit 0 (`logs/phase-fd8-memmap-built-tree.log`) |
| Harness v8 post-clean | **PASS** exit 0, 70/70 (`logs/phase-fd8-harness-postclean.log`) |
| Stackfix patch | **not needed** — every patch applied clean on first attempt; no `patches/a71pkg-fd8-stackfix.patch` produced (harness would apply it if present, per FD7 pattern) |

## Method (project v8 script, executed read-only)

`scripts/fd-build-windows8.sh` sha256
`544af2062cb8fc6b92ba59cb757a32d3c286fec917d1061eff14ffca39b66871`
(9542 B) at snapshot (`logs/phase-fd8-inventory.log`), pre-build
(`logs/phase-fd8-build-sha-start.log`) and post-build
(`logs/phase-fd8-build-sha-end.log`, `logs/phase-fd8-final-recheck.log`) —
identical at every recheck. The project script was **not edited**; no
tmp-adapted copy was needed. Merged5 input
`acpi/merged5/a71-merged5.dsl` sha256
`7aca8f76d80cb08890f60eb1edaf2b4041c58982dfbd397250dcbd180ca1044a`,
143804 B, 3308 lines (MERGE5-REPORT.md), identical pre/post build.
Preflight on then-current merged5 bytes: iasl 0/0/95, AML 15498 B
`99ba947d…`; validator v8 exit 0 (66/0/58).

Command (from project root):

```bash
bash scripts/fd-build-windows8.sh
# -> out/SILICIUM_UEFI-windows8.fd (scratch tmp/phase-fd8/, sha+size printed)
```

## Stack (project v8 script, fresh tree copy in `tmp/phase-fd8/uefi`)

8 patch files, each applied rc0 on the first attempt (order
reserved2 -> gic -> modem-attempt; gic is the last *fatal* patch):

1. `patch -p1 patches/a71pkg-windows-acpi.patch` — **applied**
2. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` — **applied**
3. `patch -p1 patches/a71pkg-memmap-msa.patch` — **applied**
4. `patch -p1 patches/a71pkg-memmap-fwregions.patch` — **applied**
5. `patch -p1 patches/a71pkg-memmap-reserved.patch` — **applied**
6. `patch -p1 patches/a71pkg-memmap-reserved2.patch` — **applied**
7. `patch -p1 patches/a71pkg-gic-timer-fix.patch` — **applied** (fatal,
   grep-asserted Virt=19/Hyp=16 in `a71.dsc` by the script itself)
8. `patch -p1 patches/a71pkg-memmap-modem.patch` — **applied clean**
   (comment-only, neutral; non-fatal attempt after gic, rc0 here)

9. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml`;
   delete `CSRT.aml`/`MCFG.aml`.
10. `iasl acpi/merged5/a71-merged5.dsl` → DSDT.aml (0/0, 95 remarks).
11. BootShim make + stock DXE extraction + EDK2 `build -p
    Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`.
12. Copy FD → `out/SILICIUM_UEFI-windows8.fd`; sha256/size printed.

## Tables vs FD7 — DSDT only changed (8/9 identical)

Extracted from both FDs by the harness LZMA/FFS walk
(`logs/phase-fd8-table-compare.log`): **8 tables byte-identical**,
CSRT/MCFG absent in both. DSDT delta: **FD7 14196 B `f397eb84…` → FD8
15498 B `99ba947d…` (+1302 B)** (merged4 → merged5: extra-camp /
extra-vfe JPGE / extra-dbus fragments + JPGE/MPCS `_DEP` restores +
charger comment transplant per MERGE5-REPORT.md).

| Table | FD8 size | FD8 sha256 | vs FD7 |
|---|---|---|---|
| APIC | 724 B | `93bafa3b9318910ee53f4435bf9b01923cfb447484536a57b9bb8577ed774036` | identical |
| DBG2 | 348 B | `91ec9472366047a6489a6209218826b5fe29e20e7284d37010cc817590bcee1b` | identical |
| DSDT | **15498 B** | `99ba947dcae27e08d530cfeadd4c98036ffb0cfb5fa9c932f02b66869e2e9e37` | **changed** (FD7 14196 B `f397eb84…`) |
| FACP | 276 B | `e5e1cad2b6b350074ed9228e1ae0c7fdbd99fd27dc2f5fffb74e75740acec062` | identical |
| FACS | 64 B | `8a2f3c6d08a637005f7be37885075749128a34fb49e941a47c82848fcd15fdda` | identical |
| GTDT | 156 B | `723f7568abd1aa7e5e6e0f944210a3a65eb3c64a96c012f490ebff5a1def1b7a` | identical |
| IORT | 1921 B | `23de5c3c4bc10441e246313397348754b0e8bcd01e5876d7a42dac739c8f1ecc` | identical |
| PPTT | 414 B | `b95192141c85a8502f4ccfe1664fbef778ab9911e883a2a4e07bb66910269eba` | identical |
| SSDT | 61 B | `b388c764d05d5f964757f9397ea463e305d88688dd0fa0b4cc4f6ac58fe68079` | identical |

DSDT == `iasl(merged5)` 15498 B `99ba947d…` (harness recompiles on
demand when `tmp/phase-fd8/DSDT.aml` absent; verified post-clean).
Overall FD hash differs from FD7 (`90806758…` → `eb07c963…`) by the DSDT
delta alone (GIC PCDs were already in FD7 via the project script).

## Memmap + GIC verified

Memmap unchanged from FD7 (same 4-patch stack on `MemoryMapLib.c`):
harness parses **89 descriptors** (75 → 78 reserved → 89 reserved2,
≤128) from the tmp stack **and** from the built-tree `MemoryMapLib.c`
(`--memmap-c`, PASS). Heap partition intact (8 segments, IPA/GPU carves
exact), 6 reserved2 carves exact, modem inside stock PIL Reserved with
zero Conv cover, DT classification **SPLIT-NEEDED == 0** (counts
{21 RESERV-OK, 9 NO-CONV-SAFE, 0 SPLIT-NEEDED, 1 OUTSIDE-DRAM}, as
FD7). Full detail inherited from FD7-REPORT.md §Memmap.

GIC (folded into the project v8 script, as in FD7): harness part (c)
stack-applies windows-acpi → moorea-fixed-acpi → gic-timer-fix to
pristine tmp copies of `a71.dsc`/`a71.fdf`/`AcpiTables.inf` +
`MooreaPkg.dsc.inc` + `ArmPkg.dec`, resolves effective PCDs
(ArmPkg.dec defaults ← MooreaPkg.dsc.inc ← a71.dsc), asserts
**Virt=19, Hyp=16, Sec=17, Intr=18** — all PASS (`a71.dsc:74/75`,
`MooreaPkg.dsc.inc:52/53`). Same Virt/Hyp lines confirmed in the actual
built tree pre-clean (`logs/phase-fd8-seeds.log`).

## Harness: `scripts/test-fd8.py`

Stdlib, standalone (no config values printed), adapted from
`scripts/test-fd7.py` (read-only; sha256 `add7ecbb…` unchanged). Part
(a): test-fd7 LZMA/FFS method — 9 tables vs inputs (merged5 DSDT on
demand, moorea-fixed AMLs, `Common/SSDT.aml`), CSRT/MCFG absent. Part
(b): FD7 memmap stack logic reused read-only (pristine + msa →
fwregions → reserved → reserved2, + `a71pkg-fd8-stackfix` if present —
none), 89 descriptors, SPLIT-NEEDED==0, DT logic copied from
`scripts/test-memmap-reserved2.py` as in FD7. Part (c): GIC tmp stack
above. `--memmap-c`/`--skip-memmap`/`--skip-gic` as in FD7. Exit:
0 PASS, 1 FAIL, 2 BLOCKED.

Results:

- FD8 artifact + stacks: **PASS** exit 0, 70/70 asserts; built-tree
  `--memmap-c` PASS; post-clean re-run PASS (on-demand iasl).
- FD7 artifact (`--fd out/SILICIUM_UEFI-windows7.fd`): **FAIL** exit
  1, expected discrimination — exactly 2 asserts fail (`DSDT size`,
  `DSDT sha256`; FD7 DSDT 14196 B `f397eb84…` vs merged5 15498 B
  `99ba947d…`). All other 8 tables pass byte-identical; memmap/GIC
  parts are source-based and pass. FD8-vs-FD7 discrimination is
  DSDT-only, not GIC (FD8-PLAN.md).
- Seed (`--seed`): **FAIL** exit 1, expected — CDSP SEC base +0x1000
  (reserved2 carve exact, DT counts, reserved2 six nodes) **and** GIC
  Virt 19→27 (`effective PcdArmArchTimerVirtIntrNum == 19`).

## NOT included in FD8

- **Touch (CG lane, pending)** — `patches/touch-complete.patch`
  (sha256 `1495ed09…`, 1251 B) landed 2026-12-11 19:47, *after* the
  merged5 build snapshot; merged5 header records it ABSENT at
  start+build → PENDING, no transplant. The patch itself is
  comment-only NEGATIVE (13 `//` lines: no traced touch `_HID`, child
  deliberately absent), so it adds no device to FD8 either way.
  Folding any future positive touch transplant in = merged6 recipe
  re-run / FD9 candidate, not an FD8 defect. No TSC1/touch device in
  the FD8 DSDT (grep, `logs/phase-fd8-table-compare.log`).
- **Charger (CH lane)** — `patches/charger-complete.patch` (sha256
  `d37800bc…`, 998 B) was present at the merged5 build and is in
  merged5 as a **comment-only transplant** (marker at merged5:492,
  no device block in the patch). FD8 therefore still has no
  BAT1/charger/fuel-gauge device (grep: none), per CH/MERGE5
  adjudication. A real charger device block = FD9/merged6 item if CH
  delivers one.
- **VFE0 (CQ lane, pending)** — `acpi/extra-vfe0.dsl` (sha256
  `7e5c44e7…`, 1849 B) landed 2026-12-11 19:44, after the merged5
  build, and is a **NEGATIVE zero-scope fragment** (no VFE0 Device
  emitted; only 3/11 sister windows union-covered, VFE0-AUDIT.md).
  Merged5/FD8 grep `Device (VFE0` == 0. Any positive VFE0 device
  remains CQ-pending/deferred; JPGE (in merged5 via extra-vfe) is not
  a VFE0 substitute.
- **WiFi (CR lane, pending)** — `patches/wifi-complete.patch`
  (sha256 `622ac7f5…`, 1783 B) landed 2026-12-11 19:49:48, mid-FD8
  lane and post-merged5. It is vs merged4 and changes AMSS `_DEP`
  `{PEP0}` → `{PEP0,GLNK,PILC,RFS0,RPEN,SSDD}` only. Merged5/FD8
  still carry the pre-patch `Name (_DEP, Package (One) { \_SB.PEP0 })`
  at merged5:1205 (`logs/phase-fd8-seeds.log`). The pre-existing
  QWLN device (merged5:1219, inherited) is unchanged. Folding CR in =
  merged6 recipe re-run / FD9 candidate.
- Already in merged5 (for the record): extra-camp/vfe/dbus fragments,
  JPGE `_DEP {CAMP,MMU0}` and MPCS `_DEP {CAMP}` restores, charger
  comment transplant (above) — all carried into FD8 via the merged5
  DSDT per MERGE5-REPORT.md. `patches/uke-ufs-sm7150-port.patch`
  remains a Windows-side item, not in the FD8 build stack.

## Residuals / NOT proven

- No Windows boot proof: host-only build + byte-level harness only;
  nothing flashed or booted.
- **FVMAIN headroom is now 1080 B free** (99%Full; FD7 2384 B). The
  FD9/merged6 delta (touch/charger/VFE0/WiFi transplants above) must
  fit that headroom or trim elsewhere — the build will fail loudly at
  FV generation if it does not, but no trim was needed or attempted
  in this lane (no stackfix patch produced for that reason either:
  nothing failed).
- Validator v8 on merged5: exit 0, 66/0/58. The 58 WARNs are
  SKIP-completeness warnings (incl. CAMP/JPGE/MPCS windows/IRQs with
  no mainline DT match, stock-DT traced per MERGE5-REPORT.md) — not
  FAILs, and the FD8 DSDT is iasl-clean (0 errors / 0 warnings gate).
- Standing merged4/merged5 caveats unchanged (MERGE5-REPORT.md
  §Pending): `_TMP` stub bodies, PEP stub bodies, no BAT1/charger
  device, UCS0 pin104 stub, BTNS `_DSD` semantics, PEP0 IRQ 613
  dropped, SVMJ `_HRV` contradiction, AMSS `_DEP {PEP0}` only (CR
  patch above not yet folded), CAMP/JPGE/MPCS ACPI-gap closure only
  (no camera capture without CAMS/CAMF/VFE0), dbus devices
  header/`_DEP`-only. None is an FD8 build defect.
- reserved2 security-region carves are allocator protection only
  (no TZ configuration change), as FD7.

## Files produced by this lane

- `scripts/test-fd8.py` — new stdlib harness (tables + memmap + GIC;
  PASS on FD8, FAIL on FD7 artifact and on seed; sha256 `c1f563a6…`)
- `out/SILICIUM_UEFI-windows8.fd` — artifact (sha256 above)
- `FD8-REPORT.md` — this file
- `logs/phase-fd8-inventory.log`, `logs/phase-fd8-preflight.log`,
  `logs/phase-fd8-validator-merged5.log`,
  `logs/phase-fd8-build-sha-start.log`, `logs/phase-fd8-build.log`,
  `logs/phase-fd8-build-sha-end.log`,
  `logs/phase-fd8-harness-v8.log`,
  `logs/phase-fd8-harness-fd7-seed.log`,
  `logs/phase-fd8-harness-seed.log`,
  `logs/phase-fd8-memmap-built-tree.log`,
  `logs/phase-fd8-table-compare.log`, `logs/phase-fd8-seeds.log`,
  `logs/phase-fd8-harness-postclean.log`,
  `logs/phase-fd8-final-recheck.log`
- No `patches/a71pkg-fd8-stackfix.patch` (not needed: all 8 patches
  applied clean on first attempt, modem and GIC included; FVMAIN fit
  with 1080 B free).

Scratch `tmp/phase-fd8/` (tree copy + build + harness dirs) removed
at end of lane; the harness recompiles the merged5 DSDT and rebuilds
the memmap/GIC tmp stacks on demand if re-run. Project
`scripts/fd-build-windows8.sh` untouched (sha256 `544af206…` at
start, pre-build, post-build and end); `scripts/fd-build-windows7.sh`,
`scripts/check-acpi.py`, `scripts/test-fd7.py` untouched.
