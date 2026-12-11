# GIC / GTDT arch-timer audit vs SM7150 DT — lane BM

Host-only audit + proposed patch. No FD build (FD5 built; FD6 later).
Source Mu tree read-only (copies in `tmp/phase-gic/`, removed at end).

## Verdict summary

31 items checked: **29 MATCH, 2 FIX**. Both FIXes are the same root cause:
`MooreaPkg.dsc.inc` overrides only `PcdArmArchTimerSecIntrNum` (17) and
`PcdArmArchTimerIntrNum` (18). The virt/hyp timer PCDs fall through to the
generic ARM defaults in `ArmPkg.dec` (27/26), which are wrong on SM7150.
GTDT and APIC (MADT) already carry the correct Qcom values, so the Windows
hypervisor path (GTDT-driven) is unaffected; the bug is in the UEFI
`TimerDxe` PCD registration only. Proposed fix:
`patches/a71pkg-gic-timer-fix.patch` (adds Virt=19, Hyp=16 to
`a71Pkg/a71.dsc`, which is included after `MooreaPkg.dsc.inc` and wins).

Conventions: DT `GIC_PPI n` = INTID `n+16`; `GIC_SPI n` = INTID `n+32`.
DT timer-node order (`arm,arch_timer.yaml`): secure, non-secure phys,
virtual, hyp phys. Stock DTS (`/home/signalss/a71-mainline/stock-a71.dts`)
agrees with mainline `sm7150.dtsi` on every value used below.

## Item table

| # | Item | PCD / table value (file:line) | DT expected (file:line) | Verdict |
|---|---|---|---|---|
| 1 | GICD base | `0x17A00000` MooreaPkg.dsc.inc:46 | `0x17a00000` sm7150.dtsi:832; stock:477 | MATCH |
| 2 | GICR base | `0x17A60000` MooreaPkg.dsc.inc:47 | `0x17a60000` sm7150.dtsi:833; stock:477 | MATCH |
| 3 | GICD size | `0x10000` MemoryMapLib.c:102 | `0x10000` sm7150.dtsi:832 | MATCH |
| 4 | GICR size | `0x100000` MemoryMapLib.c:103 | `0x100000` sm7150.dtsi:833 | MATCH |
| 5 | GICR regions/stride | 1 region × 8 × `0x20000` (=size #4) | `#redistributor-regions=1`, stride `0x20000` stock:475-476 (mainline: size ÷ 8 cpus) | MATCH |
| 6 | Core count | `PcdCoreCount=8` MooreaPkg.dsc.inc:40 | cpu@0…cpu@700 (8) sm7150.dtsi:68-159 | MATCH |
| 7 | MADT GICD base/version | `0x17A00000`, v3 APIC.asl:219,221 | sm7150.dtsi:830-833 (`arm,gic-v3`) | MATCH |
| 8 | MADT GICC count | 8 entries APIC.asl:31-213 | 8 cpus sm7150.dtsi:68-159 | MATCH |
| 9 | MADT GICC redistributor bases | `0x17A60000 + n·0x20000` APIC.asl:47,70,93,116,139,162,185,208 | GICR base/stride #2/#5 | MATCH |
| 10 | MADT GICC MPIDR Aff0 | `0x0…0x700` step `0x100` APIC.asl:48,71,94,… | DT cpu `reg` values sm7150.dtsi:71-… | MATCH |
| 11 | MADT GICC CPU-interface base | `0` (all 8) APIC.asl:43,66,… | GICv3: no CPU-interface frame; sysregs used | MATCH (exception, see below) |
| 12 | Timer Sec PCD | `17` MooreaPkg.dsc.inc:52 | `GIC_PPI 1`+16=17 sm7150.dtsi:248; stock:522 | MATCH |
| 13 | Timer EL1 NS phys PCD | `18` MooreaPkg.dsc.inc:53 | `GIC_PPI 2`+16=18 sm7150.dtsi:249; stock:522 | MATCH |
| 14 | Timer virt PCD | `27` ArmPkg.dec:276 (default, no override) | `GIC_PPI 3`+16=19 sm7150.dtsi:250; stock:522 | **FIX → 19** |
| 15 | Timer hyp PCD | `26` ArmPkg.dec:275 (default, no override) | `GIC_PPI 0`+16=16 sm7150.dtsi:251; stock:522 | **FIX → 16** |
| 16 | Timer hyp-virt PCD | `28` ArmPkg.dec:277 (default) | no 5th DT entry; no GTDT field | MATCH (exception) |
| 17 | `USE_PHYSICAL_TIMER=1` | MooreaPkg.dsc.inc:15 | TimerDxe phys-timer path (TimerDxe.c:391-394) | MATCH |
| 18 | GTDT Secure EL1 | `0x11`=17 GTDT.asl:30 | INTID 17 (#12) | MATCH |
| 19 | GTDT Non-Secure EL1 | `0x12`=18 GTDT.asl:36 | INTID 18 (#13) | MATCH |
| 20 | GTDT Virtual | `0x13`=19 GTDT.asl:42 | INTID 19 (#14) | MATCH |
| 21 | GTDT Non-Secure EL2 | `0x10`=16 GTDT.asl:48 | INTID 16 (#15) | MATCH |
| 22 | GTDT block address | `0x17C20000` GTDT.asl:61 | `timer@17c20000` reg sm7150.dtsi:2189; stock:526+ | MATCH |
| 23 | GTDT frame0 base | `0x17C21000` GTDT.asl:67 | frame@17c21000 reg[0] sm7150.dtsi:2196 | MATCH |
| 24 | GTDT frame0 EL0 view | `0x17C22000` GTDT.asl:68 | frame reg[1] sm7150.dtsi:2197 | MATCH |
| 25 | GTDT frame timer INTID | `0x28`=40 GTDT.asl:69 | `GIC_SPI 8`+32 sm7150.dtsi:2194 | MATCH |
| 26 | GTDT frame virt INTID | `0x26`=38 GTDT.asl:73 | `GIC_SPI 6`+32 sm7150.dtsi:2195 | MATCH |
| 27 | GTDT counter blocks | `0xFFFF…` GTDT.asl:27,53 | no sys-counter reg in DT timer-mem node | MATCH (exception) |
| 28 | `PcdGicInterruptInterfaceBase` | `0` ArmPkg.dec:293 | GICv3 sysreg path; ArmGicV3Dxe never reads it | MATCH (exception) |
| 29 | `PcdGicSgiIntId` | `0` ArmPkg.dec:294 | SGI0 standard; ArmGicV3Dxe never reads it | MATCH (exception) |
| 30 | `PcdGicIrsConfigFrameBase` | `0` ArmPkg.dec:295 | no IRS reg in DT intc node | MATCH (exception) |
| 31 | QTIMER window | `0x17C00000+0x110000` MemoryMapLib.c:104 | covers timer-mem frames 0x17C21000/22000 | MATCH |

Files: PCD overrides `Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc`
(included by `Platforms/Samsung/a71Pkg/a71.dsc:35`; `a71Pkg/a71.dec` is
0 bytes and carries no PCDs). Defaults `Mu_Basecore/ArmPkg/ArmPkg.dec`.
GTDT/APIC = `acpi/moorea-fixed/{GTDT,APIC}.asl` (iasl dumps of the Moorea
AMLs shipped in FD5). DT = mainline `sm7150.dtsi` + stock DTS corroboration.

## The 2 FIXes — boot risk

`TimerDxe.c:391-394` reads all four PCDs, then registers the tick handler
on each: virt (401), hyp if ≠0 (409), sec (413), phys (416).

- **Virt 27→19 (#14):** handler registered on INTID 27 (PPI 11), which
  SM7150 does not route for the virt timer; real INTID 19 never registered
  in UEFI. Low risk today: UEFI ticks on the EL1 NS phys timer (18,
  correct), and the Windows hypervisor takes virt from GTDT (19, correct),
  not from these PCDs.
- **Hyp 26→16 (#15):** same pattern. Conditional/moderate risk: if UEFI
  ever runs at EL2, the EL2 phys timer (INTID 16) would have no handler
  and the tick would be lost (hang). As shipped (EL1 NS phys path works),
  the spurious 26/27 registrations are inert — valid PPI numbers, nothing
  routed there.

Fix cannot regress the Darwin path: XNU uses its own DT/ACPI view and the
EL1 NS phys timer (18, unchanged).

## Darwin vs Windows config note

Not Darwin-tuned. The PCDs live in `MooreaPkg` (the Silicium/Windows-on-
Snapdragon BSP family; a71Pkg only adds platform DSC + drivers). The
partial override (Sec/Intr only) is a pattern shared by the other Qcom
pkgs in this tree (e.g. Cedros/Hana/Kona set the same 17/18 pair and no
virt/hyp override) — inherited, not a71/Darwin-specific. HakiShim
(UniXNULog/Hakios loader) sets no GIC/timer PCDs at all. Darwin boots
because it only needs the EL1 NS phys timer; Windows needs virt/hyp from
GTDT at EL2, which is already correct in the shipped table. So the PCD
bug is latent for both OSes and only bites UEFI code that relies on the
virt/hyp registrations.

## Exceptions (asserted in harness, with reasons)

- #11/#27/#28/#29/#30/#16 above: zero/absent is correct for GICv3 (sysreg
  CPU interface), for PCDs the V3 driver never consumes, and for hyp-virt
  (no DT entry, no TimerDxe consumer).
- `PcdTimerFreqOverwrite=0` (SiliciumPkg.dec default): TimerDxe reads
  CNTFRQ; DT `clock-frequency=19200000` is firmware context. Not a PCD
  mismatch. (Harness asserts 0 as listed exception.)

## Supplementary observations (not patched, not counted above)

- MADT GICC Performance Interrupt `0x15`=21 (APIC.asl:41 et seq.) matches
  stock PMU `GIC_PPI 5` (stock:743) but not mainline `GIC_PPI 7`
  (sm7150.dtsi:234). Stock is the stronger HW trace; left as-is.
- MADT Virtual GIC Interrupt `0x18`=24 vs DT maintenance `GIC_PPI 9`=25
  (sm7150.dtsi:839, stock:478). Source of truth would be a regenerated
  MADT; the shipped table is a Qualcomm binary AML, not an a71Pkg text
  file, so no text patch here. Flag for FD6+ if MADT is ever regenerated.
- DT ITS node `0x17a40000+0x20000` disabled (sm7150.dtsi:841-847): no PCD,
  no MADT ITS subtable, no MemoryMapLib entry — consistent with disabled.
  MSI routing for Windows goes through IORT (out of this lane's scope).

## Deliverables / verification

- `patches/a71pkg-gic-timer-fix.patch` — 2 PCD lines in
  `Platforms/Samsung/a71Pkg/a71.dsc` `[PcdsFixedAtBuild]` (after the
  Moorea include, so it wins). Applies `patch -p1` rc=0 (harness log).
- `scripts/test-gic-pcd.py` — stdlib harness. Results:
  pristine (`--skip-patch`): FAIL rc=1, exactly the 2 FIX asserts
  (`logs/phase-gic-harness-pristine.log`);
  patched: PASS rc=0, 31/31 (`logs/phase-gic-harness-patched.log`);
  `--seed` (GICD `0x17A00000`→`0x17A01000` in tmp Moorea copy): FAIL rc=1,
  exactly the GICD assert (`logs/phase-gic-harness-seed.log`).
- No FD build this lane (FD6 later). Scratch `tmp/phase-gic/` removed;
  harness recreates it on re-run.
