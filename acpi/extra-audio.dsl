// Phase-audio fragment: ARPD ACPI device for A71 (SM7150).
// Include inside \_SB (Scope-wrapped, like extra-auds.dsl /
// extra-adspcdsp.dsl) on top of acpi/merged5/a71-merged5.dsl,
// AFTER the extra-adspcdsp block (ARPD _DEP targets \_SB.ADSP
// and \_SB.ARPC live there). Evidence: acpi/AUDIO-AUDIT.md;
// harness: scripts/test-audio-acpi.py; logs/phase-audio-*.log.
//
// POSITIVE (1 device):
//   ARPD surya:39222 QCOM148A, _DEP {ADSP,ARPC}, no _CRS/_STA;
//   Moorea qcadsprpcd7150.inf:46,49 binds plain ACPI\QCOM148A.
//   DEVICE-GAP-AUDIT \_SB.ARPD UNKNOWN revisited: its premise
//   ("cannot confirm population beyond ADSP presence") is now
//   satisfied -- ADSP/ARPC are in merged5.
//
// NEGATIVE (no device emitted here; per-device evidence in
// AUDIO-AUDIT.md classification table):
//   \_SB.BAM5, \_SB.SPK1, \_SB.CDI, \_SB.ADSP.SLM1,
//   \_SB.ADSP.ADCM, \_SB.ADSP.ADCM.AUDD, ...AUDD.MBHC,
//   ...AUDD.QCRT. Null-HID containers fail INF match (drivers
//   bind registry-created child PDOs ADSP\QCOM1410/1424 ->
//   ADCM\QCOM1425 -> AUDD\QCOM142C/1437); SPK1 has no TAS256X
//   INF in the Moorea 7150 BSP and its sister GpioInt pin 91
//   is the A71 hall-sensor pin, not the tas2562 IRQ (gpio89);
//   BAM5 sister window exceeds every A71 DT slim window and
//   slim_aud is disabled on A71 (tavil slave disabled, active
//   codec is SoundWire WCD937x).
//
// Codec hardware (WCD937x over SoundWire, TX/RX/VA macros,
// TAS2562 over MI2S) has NO ACPI device in either sister
// (0 hits): it is enumerated behind ADSP firmware (APR/Q6),
// not via ACPI. Do not invent codec HIDs here.
Scope (\_SB)
{
    // ARPD (ADSP RPC daemon). Sister surya:39222-39231 verbatim
    // shape. _SUB alias is sister-faithful but inert for
    // matching: qcadsprpcd7150.inf has only plain
    // ACPI\QCOM148A Models lines, no &SUBSYS_ line (same
    // situation as BS ARPC in merged5). No _CRS in sister
    // (DT subset check vacuous); DT audio channel evidence is
    // sm7150.dtsi remoteproc_adsp + apr_audio_svc.
    Device (ARPD)
    {
        Name (_DEP, Package (0x02)
        {
            \_SB.ADSP,
            \_SB.ARPC
        })
        Name (_HID, "QCOM148A")  // _HID: Hardware ID
        Alias (\_SB.PSUB, _SUB)
    }
}
