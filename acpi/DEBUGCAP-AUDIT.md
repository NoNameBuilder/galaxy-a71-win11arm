# DEBUGCAP audit — Mu DEBUG console path (what the phone screen prints before the DxeCore assert)

Host-only. No device ops, no FD build. Mu tree `/home/signalss/a71/uefi`
read-only (files needed were snapshotted to `tmp/phase-debugcap/snap/`
first, deleted at lane end). Basecore feed read-only:
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`.
Built-tree ground truth read (not modified):
`tmp/phase-fd10/uefi/Build/a71Pkg/DEBUG_CLANGPDB/...` (FD10 build3 tree).

## Verdict

**DEBUG_INFO is compiled, enabled, and visible on the phone screen.**
No PCD/DebugLib defect. `patches/debugcap-note.patch` is therefore
NEGATIVE (comment-only, zero hunks). The GCD `DEBUG_INFO` line and the
`ASSERT` line both print to the raw framebuffer text console before the
deadloop, as the last lines on screen. Photo the whole frozen screen
(full frame, top to bottom): the framebuffer console has **no
scrollback** — at 100 rows it clears everything and restarts at row 0.

## 1. Routing trace (FD10 DEBUG build)

Build type: `scripts/fd-build-windows10.sh:214`
`build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b "${FD_BUILD_TYPE:-DEBUG}"`
(default DEBUG; build3 log `logs/phase-fd10fix-build3.log:409`
`Build target = DEBUG`).

Print level (which DEBUG() lines emit):

- `a71Pkg/a71.dsc:43` (snapshot line 43):
  `gEfiMdePkgTokenSpaceGuid.PcdDebugPrintErrorLevel|0x80000040`
  — unconditional `[PcdsFixedAtBuild]` override in the platform DSC,
  included after `MooreaPkg.dsc.inc` (`a71.dsc:35`), so it beats the
  Silicium default.
- Ground truth, built tree:
  `Build/.../MdeModulePkg/Core/Dxe/DxeMain/DEBUG/AutoGen.c:194`
  `#define _PCD_VALUE_PcdDebugPrintErrorLevel 0x80000040U`.
- Bits (`MdePkg/Include/Library/DebugLib.h:45,59`):
  `DEBUG_INFO = 0x40`, `DEBUG_ERROR = 0x80000000`. So `0x80000040` =
  ERROR + INFO. DEBUG_INFO **is** enabled.
  (The SiliciumPkg DEBUG default it overrides,
  `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:71` `0x8007EE0F`,
  does *not* carry bit `0x40` — `0x0F & 0x40 == 0` — so the a71.dsc
  override is load-bearing. Keep it.)
- `SiliciumPkg.dsc.inc:69` (DEBUG branch): `PcdDebugPropertyMask|0x2F`;
  built tree `AutoGen.c:248` confirms `0x2F`. Bits
  (`DebugLib.h:28-33`): `0x01` ASSERT_ENABLED, `0x02` PRINT_ENABLED,
  `0x04` CODE_ENABLED, `0x08` CLEAR_MEMORY, `0x20` ASSERT_DEADLOOP;
  `0x10` ASSERT_BREAKPOINT **clear**, `0x80` TELEMETRY clear.
  (`0x2F = 0x20|0x0F`.)

Debug output device (where the text goes):

- `SiliciumPkg.dsc.inc:162-163` (DEBUG branch):
  `SerialPortLib|SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf`
  `DebugLib|MdePkg/Library/BaseDebugLibSerialPort/BaseDebugLibSerialPort.inf`
  (RELEASE branch lines 165-166 switches both to Null variants.)
- Build3 log proves the FrameBuffer instance is the one linked:
  `logs/phase-fd10fix-build3.log:456` builds
  `FrameBufferSerialPortLib.inf`; `BaseDebugLibSerialPort` at line 451;
  `SecLogSerialPortLib` count **0**, `BaseDebugLibNull` count **0**.
  Note `a71Pkg/a71.dsc` also names
  `SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/...` in its
  `[LibraryClasses]` (comment: append log to Samsung sec_log) — that
  instance is **not** built into FD10 (0 hits in build3 log), so it is
  not the effective DEBUG routing. Do not rely on sec_log for this.
- `BaseDebugLibSerialPort/DebugLib.c` (`DebugPrintMarker`, ~line 115):
  level check `(ErrorLevel & GetDebugPrintErrorLevel()) == 0 → drop`,
  else `SerialPortWrite(buffer)`. With SerialPortLib =
  FrameBufferSerialPortLib, "serial" writes go straight to the phone
  panel framebuffer: glyphs drawn at a cursor stored in the last 8
  bytes of the `Display Reserved` FB region
  (`FrameBufferSerialPortLib.c` `GetFrameBufferMemory` →
  `LocateMemoryRegionByName("Display Reserved")`; `SerialPortWrite`).

ASSERT path (why the user could read it at all):

- `ASSERT` macro (`DebugLib.h:405-413`): if `DebugAssertEnabled()`
  (property bit `0x01` set) and expression false → `_ASSERT` →
  `DebugAssert(__FILE_NAME__, line, "expression")`.
- `BaseDebugLibSerialPort/DebugLib.c` `DebugAssert()` (~line 205):
  `AsciiSPrint(Buffer, "ASSERT [%a] %a(%d): %a\n", gEfiCallerBaseName,
  FileName, LineNumber, Description)` → `SerialPortWrite(...)` →
  then, property mask `0x2F`: breakpoint bit `0x10` clear, deadloop
  bit `0x20` set → `CpuDeadLoop()`. Machine spins there with the
  printed text frozen on screen; nothing further prints.
  **No ConOut / REPORT_STATUS involved**: the
  assert text reaches the screen because DebugLib's serial backend
  *is* the framebuffer. `PcdReportStatusCodePropertyMask|0x00`
  (`SiliciumPkg.dsc.inc:66`) confirms ReportStatusCode is muted.
- ConSplitter/GraphicsConsole are present in FD10
  (`logs/phase-fd10fv-harness.log:52-53` ConSplitterDxe/GraphicsConsoleDxe;
  `SiliciumPkg.dsc.inc:463,480`) but they are BDS-phase text consoles.
  The GCD assert fires inside DxeCore before BDS ever installs them,
  and DebugLib never routes through ConSplitter. The earlier
  "DXE Heap" lines the user saw are the same raw-FB debug channel
  (SEC/DxeCore DEBUG prints), which is why they were readable.

## 2. Exact expected screen text (GCD assert)

Source (`MdeModulePkg/Core/Dxe/Gcd/Gcd.c` in the basecore feed):

- `Gcd.c:2512` `DEBUG ((DEBUG_INFO, "CoreInitializeMemoryServices:\n"));`
- `Gcd.c:2513` `DEBUG ((DEBUG_INFO, "  BaseAddress - 0x%lx Length - 0x%lx MinimalMemorySizeNeeded - 0x%lx\n", BaseAddress, Length, MinimalMemorySizeNeeded));`
- `Gcd.c:2518` `ASSERT (Length >= MinimalMemorySizeNeeded);`

Assert format (`BaseDebugLibSerialPort/DebugLib.c` `DebugAssert`):
`ASSERT [<CallerBaseName>] <FileName>(<Line>): <Expression>`.
For DxeCore: caller base name is the string `DxeCore` (present in the
built `DxeCore.efi`); file name is `Gcd.c` (`__FILE_NAME__` — the
built `DxeCore.efi` string table contains exactly `Gcd.c`, plus the
literal strings `Length >= MinimalMemorySizeNeeded`,
`CoreInitializeMemoryServices:` and the `BaseAddress - 0x%lx ...`
format, verified by `strings` on the FD10 build output).

Expected final screen lines (placeholders are the live hex values):

```
CoreInitializeMemoryServices:
BaseAddress - 0x<BASE> Length - 0x<LENGTH> MinimalMemorySizeNeeded - 0x<MINNEEDED>
ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded
```

Notes on rendering (`FrameBufferSerialPortLib.c` `WriteFrameBuffer`):

- Leading spaces at column 0 are skipped, so line 2 prints without
  its two leading spaces. Harmless.
- Geometry: `a71.dsc:88-90` FB 1080×2400×32. Font 5×16
  (`Font.h:34-35`), scale = 1080/426 = 2 → 90 columns × 100 rows
  (`GetFbPositions`: `1080/((5+1)*2)=90`, `2400/((16-4)*2)=100`).
- The `BaseAddress` line is ~85 chars with 9-digit hex values
  (e.g. `0x9FC00000`-style), ~107 with full 16-digit values, so it
  may wrap to a second visual row at 90 cols. The ASSERT line is
  65 chars — fits on one row, no wrap.
- **No scrollback.** `AdvanceNewLine`: when Y reaches the row max it
  `ZeroMem`s the *entire* framebuffer and resets to (0,0). Anything
  older than the last 100 rows is erased, not scrolled. The GCD
  lines are the last lines printed (assert then `CpuDeadLoop()` —
  nothing prints afterwards), so they are always on the frozen
  final screen; only lines more than 100 rows before them are lost.
  Photograph the full frame, top to bottom.

## 3. Recommendation for next flash

No patch needed. DEBUG build (default) already routes DEBUG_INFO to
the screen via FrameBufferSerialPortLib.

Photo checklist (verbatim patterns to capture, bottom of screen
first, then whole frame):

1. `BaseAddress - 0x`
2. `Length - 0x`
3. `MinimalMemorySizeNeeded - 0x`
4. `ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded`
5. The row above `CoreInitializeMemoryServices:` (whatever printed
   just before — shows how far the console had got).

If a future build ever shows the ASSERT but *not* the DEBUG_INFO
line, the proven defect would be the print-level mask: restore
`a71.dsc:43` to `PcdDebugPrintErrorLevel|0x80000040` (INFO bit
`0x40` must survive; the Silicium default `0x8007EE0F` lacks it).
That is a one-token fix, already in place in FD10 — hence NEGATIVE
patch here.

## 4. Serial alternative (USB gadget log tap)

Verdict: **no usable serial log tap in FD10.** Evidence only:

- `UsbDeviceDxe` in FD10 is the stock Qualcomm extracted driver
  (build3 log line 384, from XBL extraction), used for USB device/
  download functions. There is no CDC-ACM/serial class binding to
  `SerialPortLib` anywhere in the DSC/FDF component lists.
- No `SerialDxe` (or UsbSerial) module in the FD10 module list
  (`logs/phase-fd10fv-harness.log`, 95 modules) or in
  `SiliciumPkg.dsc.inc` components.
- `EmbeddedPkg/SimpleTextInOutSerial` *is* present
  (`SiliciumPkg.dsc.inc:416`) but it binds to a UART `SerialIo`
  protocol instance; the phone exposes no UART to the host, and in
  DEBUG builds `SerialPortLib` is the framebuffer backend, so there
  is no UART byte stream to tap. Adding a gadget tap would mean a
  new CDC driver + library rework — not a tap of existing output.

## Deliverables

- `acpi/DEBUGCAP-AUDIT.md` — this file.
- `patches/debugcap-note.patch` — NEGATIVE, comment-only.
- `scripts/test-debugcap.py` — stdlib harness: live-parses a71.dsc +
  SiliciumPkg.dsc.inc (+ embedded fallback), asserts DEBUG mask bits,
  DebugLib/SerialPortLib mapping tokens, FD build-type DEBUG token.
  Seed: copy a71.dsc, flip `0x80000040` → `0x80000000`, harness exits
  FAIL (see `logs/phase-debugcap-*.log`).
- `logs/phase-debugcap-harness.log`, `logs/phase-debugcap-seed.log`.
