# QTIMERSEC1 audit — PlatformSec.c QTIMER consumer read

Lane QTIMERSEC1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤30 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-qtimersec1/` (seed copy during seeded run,
deleted at end, verified absent). Logs `logs/phase-qtimersec1-*.log`.
Source trees read-only; hash spot in harness log before/after identical.

**VERDICT: `QTIMERSEC-CONSUMER-NAMED`** — sole name consumer is
`DisableWatchDogTimer()` in Rennell `PlatformSec.c` (:14-27), via local
`EFI_MEMORY_REGION_DESCRIPTOR QTimerRegion` (:17) filled at :20; its
only register use is :26 `QTimerRegion.Address + APSS_WDT_OFFSET +
APSS_WDT_ENABLE_OFFSET` (watchdog-enable class, no frame/syscnt tokens).
hakios mpss.c:670/680 reuses the same numeric base as a bare `apcs`
literal — different token/class, stated from lines (Task 3).

## Sources read first (quoted)

QTIMERUSE1-AUDIT.md:78-80: sole name consumer
`PlatformSec.c:20` ``Status = LocateMemoryRegionByName ("QTIMER", &QTimerRegion);``
(comment :19 `// Locate "QTIMER" Memory Region`), MMIO consumer :26
``MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);``
(DisableWatchDogTimer, called from PlatformInitialize :33); offset
defines in `PlatformRegisters.h:7,12` (`0x10000`, `0x8`). QTNEIGH1-AUDIT.md
idx83-85: `APSS_GIC500_GICR` idx83 / `QTIMER` idx84
(`0x17c00000`, fields `(2, 1, 0x400, 11, 6)`) / `APSS_WDT_TMR1` idx85
`0x17c10000+0x1000`.

Hash spot (read-only, harness HASH/HASH-AFTER identical):
`PlatformSec.c` sha256 `43525fec015bab2d3f1f29b63f76a2bafbd8841905a34641c2c04c3170523139`;
`PlatformRegisters.h` `fb69529388f7f12d405e708a993571d50a2ae28facfa153433bca7a15f162386`;
mpss.c `3ebd9823ab1275f06c022fb9b8bf24dda23e9b8a56c4f411c27ea12325d88a66`.

## Task 1 — PlatformSec.c live lines 1-60 (:20/:26 vicinity ±10)

Exact path (QTIMERUSE1 path, live):
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c`
— 40 lines total (EOF :40; no :41-60). Includes :6 `<Library/IoLib.h>`,
:7 `<Library/PlatformSecLib.h>`, :8 `<Library/MemoryMapHelperLib.h>`,
:11 `"PlatformRegisters.h"`. Live :20/:26 **MATCH** QTIMERUSE1 quotes
verbatim (`QTIMER` occ==2 in file: :19 comment + :20 string only).

```
11: #include "PlatformRegisters.h"
12:
13: VOID
14: DisableWatchDogTimer ()
15: {
16:   EFI_STATUS                   Status;
17:   EFI_MEMORY_REGION_DESCRIPTOR QTimerRegion;
18:
19:   // Locate "QTIMER" Memory Region
20:   Status = LocateMemoryRegionByName ("QTIMER", &QTimerRegion);
21:   if (EFI_ERROR (Status)) {
22:     return;
23:   }
24:
25:   // Disable WatchDog Timer
26:   MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);
27: }
28:
29: VOID
30: PlatformInitialize ()
31: {
32:   // Disable WatchDog Timer
33:   DisableWatchDogTimer ();
```

Structure/function consuming the region: `VOID DisableWatchDogTimer()`
(:14-27) in PlatformSecLib. Local descriptor variable
`EFI_MEMORY_REGION_DESCRIPTOR QTimerRegion` (:17) is the consumer
state; named lookup into it at :20 (body of
`LocateMemoryRegionByName` is in MemoryMapHelperLib, include :8 — out
of this file). Timer MMIO base reaches code only as the descriptor
field `QTimerRegion.Address` at :26 — no bare `0x17C00000` literal
anywhere in the file (harness: `0x17` absent). Caller:
`PlatformInitialize()` :30-33 calls `DisableWatchDogTimer()` at :33.

## Task 2 — region use in consuming function (span :13-27)

Following lines after the :20 lookup, to function end :27 (7 lines):

```
21:   if (EFI_ERROR (Status)) {
22:     return;
23:   }
24:
25:   // Disable WatchDog Timer
26:   MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);
27: }
```

Register-offset tokens as written (only ones in the span):
`QTimerRegion.Address`, `APSS_WDT_OFFSET`, `APSS_WDT_ENABLE_OFFSET`,
write value `0x0`, via `MmioWrite32`. Defines (included :11):
`PlatformRegisters.h:7` `#define APSS_WDT_OFFSET                  0x10000`,
`PlatformRegisters.h:12` `#define APSS_WDT_ENABLE_OFFSET           0x8`
→ effective address `0x17C00000 + 0x10000 + 0x8 = 0x17C10008`, i.e.
idx85 `APSS_WDT_TMR1` (`0x17c10000+0x1000`, QTNEIGH1) base +8 — the
write lands inside the WDT descriptor nested in the QTIMER span.
Frame/syscnt class names: **none** — no `frame`, `syscnt`, or `CNT`
token anywhere in PlatformSec.c (harness asserts all absent); the
consumer is watchdog-disable only, not a QTIMER frame/syscnt reader.

## Task 3 — hakios mpss.c spot (:670/:680 vicinity ±6)

Path: `/home/signalss/a71/hakios/drivers/board/mpss.c`.

```
664:  * doorbells are APCS shared-mailbox channels (GLINK 12, SMP2P 14, AOP 0; stock glink/modem mboxes
665:  * <0x89 0x0c>, smp2p qcom,ipc <0x8f 0 0x0e> on syscon@17c0000c, mainline apss_shared). Sending is one
666:  * write of the channel bit at +0xc (Linux qcom-apcs-ipc-mailbox.c, the apps_shared offset 12);
670: static struct block apcs = { "apcs", 0x17c00000, 0x1000 };
671: static bool use_apcs;                 /* sm7150_defaults(): ring doorbells through APCS, not IPCC */
675: static void
676: doorbell_ring(uint32_t signal)
677: {
678: 	if (use_apcs) {
679: 		need(&apcs);
680: 		wr(apcs.base + 0xc, 1u << (signal == IPCC_GLINK ? 12 : 14));
681: 	} else {
682: 		wr(ipcc.base + IPCC_SEND, IPCC_MPSS << 16 | signal);
683: 	}
684: }
```

From the lines: :670 is a **bare address literal** `0x17c00000` in
`static struct block apcs = { "apcs", 0x17c00000, 0x1000 };` — no
`QTIMER`/`QTimerRegion` token on :670 or :680 (nor anywhere in
mpss.c, harness asserts). Base-class token is `apcs` / `apcs.base`
(APCS shared-mailbox doorbell, +`0xc` apps_shared offset per
:665-666 comment), consumed in `doorbell_ring()` :675-684 at :680
`wr(apcs.base + 0xc, 1u << (signal == IPCC_GLINK ? 12 : 14))`.
Same numeric base `0x17c00000` as the QTIMER region, **different**
token/class from PlatformSec (`QTimerRegion.Address + APSS_WDT_*`),
first page (`0x1000`) only.

## Line table (verdict evidence)

| Consumer | Site | Token as written |
|---|---|---|
| name lookup | `PlatformSec.c:20` | `LocateMemoryRegionByName ("QTIMER", &QTimerRegion)` |
| descriptor decl | `PlatformSec.c:17` | `EFI_MEMORY_REGION_DESCRIPTOR QTimerRegion` |
| MMIO write | `PlatformSec.c:26` | `MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0)` |
| offset defines | `PlatformRegisters.h:7,12` | `APSS_WDT_OFFSET 0x10000`, `APSS_WDT_ENABLE_OFFSET 0x8` |
| caller | `PlatformSec.c:33` | `DisableWatchDogTimer ();` in `PlatformInitialize ()` |
| hakios literal | `mpss.c:670` | `static struct block apcs = { "apcs", 0x17c00000, 0x1000 };` |
| hakios write | `mpss.c:680` | `wr(apcs.base + 0xc, 1u << (signal == IPCC_GLINK ? 12 : 14))` |

## Harness

`scripts/test-qtimersec1.py` (stdlib only, `nice -n 10`, ≤30 s):
live re-read asserts — SEC EOF 40, exact :20/:26 lines, :17 descriptor,
QTIMER occ==2, caller :33, span end :27, no frame/syscnt/CNT tokens,
no bare `0x17…` literal, SECREG :7/:12 defines + `0x17c10008`
arithmetic, mpss :670/:680 exact + no QTIMER token, QTNEIGH1
idx83/84/85 + fields tokens, in-run hash stability. `--seed`:
PlatformSec.c copied to `tmp/phase-qtimersec1/seed-PlatformSec.c`,
`QTIMER`->`QTIMEx`, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-qtimersec1.py` | PASS rc0 fails=0 | `logs/phase-qtimersec1-harness.log` |
| `python3 scripts/test-qtimersec1.py --seed` | FAIL as required rc1 fails=3 | `logs/phase-qtimersec1-seed.log` |
| cleanup verify absent | `tmp/phase-qtimersec1/` absent | `logs/phase-qtimersec1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-qtimersec1-final.log` |

Cleanup: `tmp/phase-qtimersec1/` deleted entirely, verified absent
before and after final run. Deliverables ONLY: this audit,
`scripts/test-qtimersec1.py`, `logs/phase-qtimersec1-*.log`.

## Verdict

`QTIMERSEC-CONSUMER-NAMED` — consumer function `DisableWatchDogTimer()`
`PlatformSec.c:14-27` (descriptor :17, lookup :20), sole register use
:26 via `QTimerRegion.Address + APSS_WDT_OFFSET (0x10000) +
APSS_WDT_ENABLE_OFFSET (0x8)` = `0x17c10008` (WDT idx85 +8); no
frame/syscnt tokens. mpss.c:670/680: bare `0x17c00000` literal under
`apcs` token (doorbell +0xc), not the PlatformSec token. No gaps.
