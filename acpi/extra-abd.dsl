// Phase-abd fragment: PEP0 episode Field (FLD0) for Galaxy A71.
// RESULT: exactly one traced piece shipped — Field FLD0 over ABD.ROP1
// inside PEP0, byte-identical to both sisters (surya:1606-1616,
// a52q:1873-1883, Silicium-ACPI@d95abf4). Its target region
// \_SB.ABD.ROP1 already exists in acpi/a71-perfect.dsl (ABD device
// L50-68, verbatim surya ABD; qcabd.inf binds QCOM1427, see
// PERFECT-AUDIT.md), so this fragment must NOT redeclare ABD or PEP0.
//
// NEGATIVE (nothing else traced for A71 — see acpi/ABD-AUDIT.md):
//   * No _PS0/_PS3 episode writers: sister writers NFCD (surya only),
//     CAMS, CAMF, TSC1 have no device in a71-perfect.dsl. The episode
//     buffer bytes (STAT/DVAL/DEID, qcpep7150-private) map to no
//     DT-traced RPMH rail/GDSC/clock, so no writer body is invented.
//   * No \_SB.ESNL / \_SB.DBFL: writer prerequisites with no writer.
//   * No SYSM/CLUS containers: sister SYSM>CLUS>CPU0-7 hierarchy would
//     duplicate perfect's flat \_SB.CPU0-7 (perfect-lane restructure);
//     CLUS D2 pair (5900/3000) has no A71 DT level, and the container
//     _LPI entry-register integers (0x20/0x40/0xB300) have no PSCI
//     domain-id trace in sm7150.dtsi (psci node: arm,psci-1.0/smc,
//     one cluster_pd, no idle-states, no domain ids).
//
// FLD0 alone is inert until a writer device lands: declaring a
// BufferAcc field over a GenericSerialBus region performs no access;
// sister writers guard every store with If (\_SB.ABD.AVBL).
// Compile-checked by scripts/test-abd-acpi.py (merged with an
// a71-perfect.dsl snapshot in tmp/phase-abd/harness/).
Scope (\_SB.PEP0)
{
    Field (\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)
    {
        Connection (
            I2cSerialBusV2 (0x0001, ControllerInitiated, 0x00000000,
                AddressingMode7Bit, "\\_SB.ABD",
                0x00, ResourceConsumer, , Exclusive,
                )
        ),
        AccessAs (BufferAcc, AttribRawBytes (0x15)),
        FLD0,   168
    }
}
