// Phase-BAM fragment: BAM1/BAME/QGP0/QGP1/LLC DMA + system-cache
// devices for A71 (SM7150). Include inside \_SB AFTER
// acpi/extra-amss-deps.dsl (needs \_SB.PSUB; LLC _DEP needs
// \_SB.PEP0). See acpi/BAM-AUDIT.md; proof:
// scripts/test-bam-acpi.py. No DSL edited by this lane.
//
// Verdicts (all ADD-FRAGMENT; no PROXY-COVERED / NO-DRIVER /
// DT-ABSENT cases in scope, so no zero-scope negatives):
//   BAM1 QCOM140A _UID 1   cryptobam/qcrypto BAM pipe
//   BAME QCOM140A _UID 0x0E CoreSight TMC-ETR BAM window (debug)
//   QGP0 QCOM1493 _UID 0   GPI DMA engine wrap0 (gpi_dma0)
//   QGP1 QCOM1493 _UID 1   GPI DMA engine wrap1 (gpi_dma1)
//   LLC  QCOM148C          LLCC broadcast window (driver-backed)
//
// Sister pattern (Silicium-ACPI@d95abf4, surya SM7150 / a52q
// SM7125): BAM1 surya:26984, BAME surya:27076, QGP0 surya:40903,
// QGP1 surya:40934, LLC surya:29675 (a52q:38265/38311/51937/
// 51964/41236). SM7150 HIDs (QCOM14xx) used, not a52q QCOM08xx --
// the latter would not match Moorea 7150 INF Models. Every
// device carries Alias(\_SB.PSUB,_SUB) exactly as in sisters;
// A71 PSUB=SEC07150. Moorea INFs bind the plain HID with no
// SUBSYS constraint (qckmbam7150.inf:38 ACPI\QCOM140A,
// qcgpi7150.inf:38 ACPI\QCOM1493, qcsyscache7150.inf:41
// ACPI\QCOM148C), so _SUB is pattern-faithful, not load-bearing.
//
// DT trace (mainline sm7150.dtsi / stock sdmmagpie*.dtsi):
//   BAM1  mem 0x1DC4000/0x24000 = stock qcrypto crypto-bam-base
//         (sdmmagpie.dtsi:2517-2521, IRQ SPI272 :2522); mainline
//         cryptobam reg 0x1DC4000/0x1C000 SPI272 level
//         (sm7150.dtsi:1213-1216) -- same base/IRQ, shorter len.
//         IRQ 0x130 = SPI272+32. Trigger Level per DT (surya
//         Edge / a52q Level diverge; DT LEVEL_HIGH wins).
//   BAME  mem 0x6064000/0x15000 = tmc_etr bam-base exact
//         (sdmmagpie-coresight.dtsi:105-111). IRQ 0xC7 (SPI167)
//         has no DT owner in searched DTs; both sisters agree
//         (EDK2 value) -- flagged untraced in BAM-AUDIT.md.
//   QGP0  mem 0x804000/0x50000 inside gpi_dma0 0x800000/0x60000
//         (sm7150.dtsi:1859-1869, SPI244-251); IRQs 0x114/116/118
//         = SPI244/246/248, subset of DT list, Level (DT agrees).
//   QGP1  mem 0xA04000/0x50000 inside gpi_dma1 0xA00000/0x60000
//         (sm7150.dtsi:1876-1886, SPI279-284,293,294); surya IRQs
//         0x138/13A/13C = SPI280/282/284 subset. a52q QGP1 IRQs
//         (0x2A5/2A8/2A9) are SM7125 values, NOT copied.
//   LLC   mem 0x9600000/0x50000 = mainline llcc_broadcast_base
//         (sm7150.dtsi:2058-2063, 3-window reg; stock single
//         window 0x9200000/0x450000 sdmmagpie.dtsi:1507-1510
//         also contains it). IRQ 0x266 (SPI582): no DT
//         interrupts property on either LLCC node; both sisters
//         agree -- flagged untraced. _HRV: sister aliases
//         \_SB.SVMJ (=0xFFFF sentinel in merged3), so merged3
//         MMU convention Name(_HRV,0x0001) used instead.
// No _STA in sisters for these five; none added (default 0x0F).
Scope (\_SB)
{
    // BAM1: crypto BAM (QCE pipe pair rx/tx in DT terms).
    // Moorea has no QCE/crypto INF (109 INFs searched @3a2f39b);
    // this binds qckmbam7150.inf only. See BAM-AUDIT.md.
    Device (BAM1)
    {
        Name (_HID, "QCOM140A")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, One)
        Name (_CCA, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x01DC4000, 0x00024000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000130 }
            })
            Return (RBUF)
        }
    }

    // BAME: CoreSight TMC-ETR BAM window. Debug only; no QDSS
    // consumer in A71 DSDTs. qckmbam binds by _UID 0x0E.
    Device (BAME)
    {
        Name (_HID, "QCOM140A")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, 0x0E)
        Name (_CCA, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x06064000, 0x00015000)
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x000000C7 }
            })
            Return (RBUF)
        }
    }

    // QGP0: GPI DMA wrap0. Serialized per sisters.
    Device (QGP0)
    {
        Name (_HID, "QCOM1493")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Name (_CCA, Zero)
        Method (_CRS, 0, Serialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x00804000, 0x00050000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000114 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000116 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000118 }
            })
            Return (RBUF)
        }
    }

    // QGP1: GPI DMA wrap1. Serialized per sisters.
    Device (QGP1)
    {
        Name (_HID, "QCOM1493")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, One)
        Name (_CCA, Zero)
        Method (_CRS, 0, Serialized)
        {
            Name (RBUF, ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x00A04000, 0x00050000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x00000138 }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000013A }
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000013C }
            })
            Return (RBUF)
        }
    }

    // LLC: last-level cache controller, broadcast window only
    // (sister _CRS verbatim; llcc0/llcc1 bases stay unclaimed,
    // as in both sisters). _DEP {PEP0} verbatim from sisters.
    Device (LLC)
    {
        Name (_DEP, Package (0x01) { \_SB.PEP0 })
        Name (_HID, "QCOM148C")
        Alias (\_SB.PSUB, _SUB)
        Name (_HRV, 0x0001)
        Method (_CRS, 0, NotSerialized)
        {
            Return (ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x09600000, 0x00050000)
                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x00000266 }
            })
        }
    }
}
