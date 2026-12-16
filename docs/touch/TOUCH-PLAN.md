# Touch on the A71 under Windows

State: transport and HID miniport written, both build, harnesses green. Not
yet run on the phone.

## Why the driver bit-bangs

The phone's QUPv3 serial engine SE7 (`0xA84000`) is built **GSI-only**: its
FIFO-mode registers are not implemented (fifo-off in the SoC's own DT and in
`TouchProbe.c`). Windows' Qualcomm I2C drivers (qci2c850 and friends) only
drive the FIFO path, so there is no driver that can use this engine. Sibling
hardware does the same thing on the same controller family: Scion's y2sios
and the Exynos 990 `sec_ts` y79a both bit-bang.

So the A71 driver toggles the plain pins:

    SDA        TLMM gpio6   0x03906000  (CPL0)
    SCL        TLMM gpio7   0x03907000
    attention  TLMM gpio9   0x03909000  level low = an event is waiting
    AVDD       TLMM gpio56  0x03538000  switch, high = on
    DVDD       PM6150 GPIO4 over SPMI    not touched by the driver

`Transport.c` implements start/stop, byte write with acknowledge, byte read,
repeated start, clock-stretch limit (2 ms), and the sec_ts command set from
`a71/mainline/.../sec_ts/y771/sec_ts.h`:

    0x10 SENSE_ON   0x60 READ_ONE   0x61 READ_ALL   0x62 CLEAR_STACK

Events are 16 bytes: `id = b0 & 3`, `x = (b1 << 4) | (b3 >> 4)`,
`y = (b2 << 4) | (b3 & 0xF)`, `z = b6 & 0x3F`, `tid = (b0 >> 2) & 0xF`,
`action = (b0 >> 6) & 3`, `left = b7 & 0x1F`. A status event with stype 2 or 7,
id 0 and data `0x20` means "boot complete"; a status event with id != 0 and
stype 0 or 4 is a reset request.

## The driver

    windrv/A71Touch/Transport.c   the bus and the protocol      (no Windows types)
    windrv/A71Touch/Report.c      contact state + 32-byte report (no Windows types)
    windrv/A71Touch/A71Touch.c    KMDF HID miniport (hidclass filter, mshidkmdf)

`A71Touch.c`:

- maps every `CmResourceTypeMemory` window from ACPI and translates an address
  through them, so the two pages are whatever the DSDT declares;
- switches AVDD exactly as `TouchProbe.c` does (IN_OUT bit 1 first, then CFG
  output enable, 2 mA plain GPIO), 70 ms settle, then SENSE_ON and a drain
  until the boot-status event; if AVDD is already on it writes nothing and does
  not switch it off on D0 exit;
- polls every 8 ms, drains up to 8 events per tick, feeds `Report.c`;
- answers `IOCTL_HID_READ_REPORT` from a manual queue when the report changed;
- serves the descriptor, attributes, feature and write requests hidclass sends.

Report descriptor: report id `0x54`, one byte of contact count, five fingers
of `flags, id, X(16), Y(16)`, X 0..1079, Y 0..2399. The input report is 32
bytes including the id. `A71Touch.inf` binds `ACPI\A71T0001` and installs
`mshidkmdf` as the upper filter.

DVDD stays the firmware's job: the UEFI `touchbb` option switches PM6150 GPIO4
over SPMI before Windows starts. Without it the controller does not answer, and
the driver reports `STATUS_DEVICE_NOT_READY`.

## What is verified, and by what

| harness | what it drives |
|---|---|
| H19 | `Transport.c` against a bit-level I2C slave model: real line transitions, address/command/ack/stop decoded, byte-identical 16-byte events, NACK on a wrong address, bounded stretching (21 checks) |
| H21 | `Report.c` with parsed frames: exact 32-byte reports, five contacts, id and coordinate byte order, release, off-panel refusal, short buffer (22 checks) |
| H22 | the built `A71Touch.sys`: PE32+ ARM64, native subsystem, imports only ntoskrnl/HAL/WDFLDR, KMDF bind present, report descriptor decoded out of the image (id, five fingers, maxima 1079/2399, 248 payload bits) (25 checks) |
| H23 | the TCH0 `_CRS` in the built DSDT: exactly two Memory32Fixed windows, bases and lengths equal to the pins the driver maps (12 checks) |
| H40 | the real `A71Touch.c` with `Transport.c`/`Report.c` against a mock WDF/HID layer: DriverEntry/AddDevice failure paths, FDO filter, queue/timer setup, Prepare/ReleaseHardware mapping, D0Entry/Exit AVDD ownership, 70 ms settle and boot drain, 8-event polling, report suppression, reset/restart, powered-off idle and every HID IOCTL (94 checks, 17 mutants) |

Not verified: any of it on the phone. There is no Windows machine here, so the
driver is built with the WDK headers and LLVM, and the tests run the same C
code on the host.

## Building

    sh windrv/A71Touch/build-driver.sh

uses `tmp/drv/wdk` (10.0.28000.0) and `tmp/drv/sdk`, clang-cl plus lld-link,
and writes `windrv/A71Touch/out/A71Touch.sys`. Test signing is required on the
phone (`bcdedit /set testsigning on`) until the driver is signed.

## Next, on the phone

1. Boot the UEFI with `touchbb` so AVDD and DVDD are on and the controller is
   awake.
2. Copy `A71Touch.sys` + `A71Touch.inf`, `pnputil /add-driver ... /install`.
3. Check Device Manager: no yellow mark, and touch works on the first-start
   pages.
