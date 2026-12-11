// Phase-GPU fragment: GPU0 _CLS correction + Adreno SMMU (MMU1) for A71.
// Include inside \_SB of acpi/a71.dsl ... with ONE exception, below.
// Evidence: acpi/GPU-AUDIT.md. Compile-checked by
// scripts/test-gpu-acpi.py (merged temp copy in tmp/phase-gpu/).
//
// _CLS APPLY-BY-REPLACEMENT (not append): a71.dsl:410 already defines
// GPU0._CLS as Package(0x04). Appending a Scope(\_SB.GPU0) Name(_CLS,...)
// fails: iasl Error 6074 (Name already exists, measured). Integration =
// delete the a71.dsl:410 line and use the Scope block below. Values are
// the first three elements of the a71.dsl:410 package (trailing 0x00
// dropped) -> iasl Remark 2106 gone (measured, pkg-3 test). Sister
// decompiled form is an Integer (surya:30023) which iasl rejects
// (Error 6105, Package required) -- not copied.
//
// NOT claimed here: GPU acceleration, GPU0._CRS, standalone MDSS/DSS0
// device, AVS0. Sisters bundle MDSS+GPU+GMU regs into GPU0._CRS
// (surya:30046-30110) behind a large _DEP chain (IMM0/IMM1/PILC/RPEN/
// TREE absent on A71); several sister bases have no A71 dtsi reg base.
// Display path stays UEFI GOP / simplefb placeholder (GPU-AUDIT.md).

Scope (\_SB.GPU0)
{
    Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })
}

// Adreno SMMU. MMIO/IRQ wiring traced to A71 dtsi (GPU-AUDIT.md);
// device shape mirrors surya MMU1. HID choice is sister-analogy:
// surya (SM7150) QCOM1409 at surya:29952; a52q (SM7125) uses QCOM0809
// at a52q:41537 -- SM7150 value taken, flagged not silently copied.
// IRQ divergence flagged: sisters list only ACPI 0x18C-0x193 (Edge,
// SPI364-371 subset); A71 dtsi lists SPI229/231 + SPI364-371 Level
// (dtsi:1551-1560), converted SPI+32 per acpi/AUDIT.md convention.
// DT wiring wins over sister copy; trigger = DT LEVEL_HIGH.
Scope (\_SB)
{
    Device (MMU1)
    {
        Name (_HID, "QCOM1409")
        Name (_UID, One)
        Alias (\_SB.PSUB, _SUB)
        Alias (\_SB.SVMJ, _HRV)
        Name (_DEP, Package (0x01) { \_SB.PEP0 })
        Method (_CRS, 0, NotSerialized)
        {
            Return (ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x05040000, 0x00010000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 261 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 263 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 396 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 397 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 398 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 399 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 400 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 401 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 402 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 403 }
            })
        }
    }
}
