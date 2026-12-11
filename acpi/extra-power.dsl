// Phase-power fragment: per-device power methods for Galaxy A71.
// RESULT: zero methods added. This file intentionally contains no
// Scope blocks. Every candidate device in acpi/a71.dsl was checked
// against the two gates in acpi/POWER-AUDIT.md and failed at least
// one:
//
//   1. Sister pattern must exist for the SAME device in the
//      surya/a52q DSDTs (Silicium-ACPI @d95abf4). In those DSDTs the
//      only per-device power-state methods live on NFCD, CAMS, CAMF
//      and TSC1, and the only PowerResource is the empty reset
//      resource WRST under QWLN. UFS0, SDC2, URS0/USB0, UARD, the
//      GENI I2C controllers and GPU0 carry no such methods there,
//      and no device anywhere in either sister DSDT uses the
//      _PR0 form. A no-op stub would therefore be invented, not
//      transferred, so none is emitted (the one empty-body pattern
//      that does exist, WRST, belongs to QWLN, which is not a
//      device in acpi/a71.dsl and is already carried by
//      acpi/extra-wlan-bt.dsl).
//
//   2. The sister power-state bodies that do exist are PEP0 episode
//      writes: they pack a per-device PGID/DBUF buffer and store it
//      through a Field in PEP0 reached via the ABD device. Neither
//      ABD nor that PEP0 Field exists in acpi/a71.dsl (PEP0 there is
//      an HID/CID stub), and PEP0 is owned by another lane, so the
//      bodies cannot compile against this base and must not be
//      copied here. See POWER-AUDIT.md for the unblock list.
//
//   3. A71 device regulators/clocks are RPMH/GCC owned (PM6150 /
//      PM6150L RPMH regulators, GCC clocks and GDSC/RPMHPD power
//      domains in DT), not discrete ACPI-regulator or GPIO handles.
//      An empty ACPI power method would claim control it does not
//      have. No clock frequencies, voltages or delays are invented
//      anywhere in this lane, and no charger/battery device is
//      touched.
//
// Compile-checked by scripts/test-power-acpi.py (merged copy in
// tmp/phase-power/). Revisit only when the PEP0 lane lands the ABD
// device and the PEP0 episode Field, and an ACPI device matching a
// sister power-pattern device (TSC/CAM/NFC class) exists in the
// base DSDT; then transfer the sister body verbatim.
