// Phase-RMNT fragment: RMNT/RVRM/CCID/GPS/MBRG/RMAT modem-service
// devices for A71 (SM7150). Include inside \_SB (Scope-wrapped, like
// extra-auds.dsl) on top of acpi/merged3/a71-merged3.dsl.
// Evidence: acpi/RMNT-AUDIT.md; harness: scripts/test-rmnt-acpi.py.
//
// Sister pattern (Silicium-ACPI@d95abf4 surya SM7150; a52q SM7125
// HIDs QCOM08A1/QCOM08A8/QCOM08A7/QCOM0872/QCOM0807/QCOM0808 NOT
// used -- they do not match Moorea 7150 INF Models):
//   RMNT surya:41256 QCOM14A1, header-only; Scope _STA 0x0F :41286-41292
//   MBRG surya:41262 QCOM1407, header-only; Scope _STA 0x0F :41294-41300
//   RMAT surya:41268 QCOM1408, header-only; Scope _STA 0x0F :41302-41308
//   CCID surya:41280 QCOM14A7, header-only; Scope _STA 0x0F :41318-41324
//   GPS  surya:40873 QCOM1472, _DEP {\_SB.GLNK}, _UID Zero;
//        Scope _STA conditional :40884-40901 (see below)
//   RVRM surya:43660 QCOM14A8, header-only; Scope _STA 0x0F :43690-43696
// No sister _CRS on any of the six; no _DEP except GPS. None is a
// zero-stub (_STA Zero): every sister _STA returns 0x0F (GPS: Else
// branch, below). Header-only binds the plain-HID Moorea service
// driver, which opens its GLINK/IPC channel to MPSS itself
// (same shape as TFTP/RPEN already in merged3).
//
// _SUB: sisters carry `Alias (\_SB.PSUB, _SUB)` on all six; kept
// verbatim. None of the six Moorea INFs has a &SUBSYS_SEC07150
// Models line (all bind plain ACPI\QCOMxxxx), so _SUB is never
// consulted for matching; plain HID binds.
//
// GPS _STA collapsed: sister returns Zero only when
// \_SB.SOID==0x0194/0x0154 with \_SB.PLST conditions
// (surya:40888-40895), Else 0x0F. merged3 defines no \_SB.SOID/
// \_SB.PLST (SOID never assigned, stays 0xFFFFFFFF -- merged3:1329-1330),
// so the Zero branches are dead on A71 and the Else value 0x0F is
// emitted directly (precedent: RFS0/PILC comment merged3:1370).
//
// DT trace (common): all six are MPSS firmware services, no AP
// per-service node exists by design -- remoteproc_mpss
// qcom,sm7150-mpss-pas (sm7150.dtsi:2601-2635, glink-edge label
// "modem" :2630-2635), enabled sm7150-samsung-a71.dts:2005-2007,
// modem_mem reserved sm7150.dtsi:376-379. RMNT/RVRM extra: IPA
// reserved windows sm7150.dtsi:319-327, stock qcom,rmnet-ipa3
// (sdmmagpie.dtsi:2752-2753), r07 rmnet_ipa0 net_boost
// (sm7150-sec-a71-eur-overlay-r07.dts:4313).
Scope (\_SB)
{
    // RMNT (RmNetBridge, MODERN RmNet data bridge to MPSS/IPA).
    // Moorea qcrmnetbridge7150.inf:35 binds plain ACPI\QCOM14A1,
    // service RMNBRG. Useless alone for cellular data: needs the
    // IPA/GSI lane (separate) -- see RMNT-AUDIT.md.
    Device (RMNT)
    {
        Name (_HID, "QCOM14A1")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // MBRG (ModemBridge). Moorea qcmbrg7150.inf:35 binds plain
    // ACPI\QCOM1407, service MBRG.
    Device (MBRG)
    {
        Name (_HID, "QCOM1407")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // RMAT (RemoteAT, AT-command channel to MPSS). Moorea
    // qcremoteat7150.inf:36 binds plain ACPI\QCOM1408, services
    // RemoteAt + RemoteAtSrvc.exe.
    Device (RMAT)
    {
        Name (_HID, "QCOM1408")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // CCID (CCIDBridge to the MPSS UIM/SIM service; NOT a USB
    // smartcard reader -- no USB _CRS in sisters or INF).
    // Moorea qcccidbridge7150.inf:33 binds plain ACPI\QCOM14A7,
    // service CCIDBridge. A71 has physical SIM; no eSIM DT node.
    Device (CCID)
    {
        Name (_HID, "QCOM14A7")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // GPS (qcgnss location service in MPSS firmware; no AP gnss
    // DT node in sm7150.dtsi/a71.dts/r07 -- 0 hits). Moorea
    // qcgnss7150.inf:46,49 binds plain ACPI\QCOM1472 (UMDF
    // qcgnss.dll via WUDFRd). _DEP/_UID/_STA per sister GPS
    // (surya:40873-40901), _STA collapsed as explained above.
    Device (GPS)
    {
        Name (_DEP, Package (One) { \_SB.GLNK })
        Name (_HID, "QCOM1472")
        Alias (\_SB.PSUB, _SUB)
        Name (_UID, Zero)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }

    // RVRM (RevRmNet, reverse RmNet channel modem->host).
    // Moorea qcrevrmnet7150.inf:43 binds plain ACPI\QCOM14A8,
    // service QCrevrmnet. Sister _STA Scope surya:43690-43696.
    Device (RVRM)
    {
        Name (_HID, "QCOM14A8")
        Alias (\_SB.PSUB, _SUB)
        Method (_STA, 0, NotSerialized) { Return (0x0F) }
    }
}
