// Phase USB-SDC fragment: SDC2 _PRS/_SRS augment for A71.
// Insert inside \_SB of the PATCHED a71.dsl (patches/
// a71-dsl-usb-sdc-fix.patch applied first) — see
// acpi/USB-SDC-AUDIT.md for the full evidence table and route
// rationale. Compile proof: scripts/test-usb-sdc.py (merged copy
// in tmp/phase-usb-sdc/work/).
//
// Why a patch is also required (measured with iasl 20251212):
// Scope-added _SRS lands in the namespace (\_SB.SDC2._SRS) but
// iasl warning 3141 persists on the unpatched base — the
// _DIS/_SRS/_PRS pairing check scans the Device() body only and
// is blind to later Scope() augmentation. The patch therefore
// drops the empty _DIS; this fragment then supplies the
// _PRS/_SRS pair in the namespace. USB0 wake IRQs are NOT
// touched here: redefining \_SB.URS0.USB0._CRS via Scope() is
// Error 6074 (Name already exists in scope), so USB0 lives in
// the patch only (trace comment, numbers unchanged — they are
// already the correct PDC-translated GIC numbers, see audit).
//
// _SRS body: stub, deliberately. No sister ships _SRS at all
// (grep _SRS/_PRS over surya+a52q DSDT @d95abf4: zero hits;
// both carry the same empty _DIS wart), so there is no traced
// register programming to copy and none is invented here.
// _PRS offers exactly one possible setting — the current
// _CRS — which is truthful for SDC2's fixed resources
// (Memory32Fixed + fixed SPIs + fixed GpioInt pin), so an OS
// rebalance can only re-apply _CRS and the stub ignoring
// Arg0 is a correct no-op today.
//
// TODO: if _PRS ever offers more than the current setting,
// _SRS must validate Arg0 against it before accepting.
// ponytail: stub _SRS/_PRS; upgrade only with a traced need.
Scope (\_SB.SDC2)
{
    Method (_PRS, 0, Serialized)
    {
        Return (_CRS ())
    }
    Method (_SRS, 1, Serialized)
    {
        Return (Zero)
    }
}
