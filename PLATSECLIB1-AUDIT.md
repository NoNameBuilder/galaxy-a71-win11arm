# PLATSECLIB1 audit — PlatformSecLib directory census

Lane PLATSECLIB1 (LIGHT, read-only). Python stdlib `os.listdir`/walk/grep/read
only, `nice -n 10`, ≤30 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-platseclib1/` (seed copy during seeded run, deleted
at end, verified absent). Logs `logs/phase-platseclib1-*.log`. Source tree
read-only; in-run HASH/HASH-AFTER identical.

**VERDICT: `PLATSECLIB-INVENTORY-NAMED`** — lib dir holds 4 files total
(1 `.c`, 1 `.h`, 1 `.inf`, 1 `.S`), 1 subdir (`AArch64/`); sole
`PlatformInitialize` definition in `PlatformSec.c:29-40` calls
`DisableWatchDogTimer ();` at :33; INF `LIBRARY_CLASS = PlatformSecLib`.
No gaps.

## Read first (quoted)

PLATREGHDR1-AUDIT.md: header path
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h`
(14 lines, 3 defines, WDT pair :7/:12), sha256 `fb695293...386` (:35, :139).
QTIMERSEC1-AUDIT.md:37 same lib dir `PlatformSec.c` (40 lines),
`DisableWatchDogTimer:14-27` caller `PlatformInitialize:33`
(:23, :66 `DisableWatchDogTimer ();`, :77), `PlatformSec.c` sha256
`43525fec...3139` (:30).

## Task 1 — live directory inventory (every file, name+size)

Live path (verbatim):
`/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/`
— subdirs: `AArch64/` (only subdir). Total files recursive: **4**.

| Rel path | Size (bytes) | Lines | sha256 |
|---|---:|---:|---|
| `PlatformRegisters.h` | 260 | 14 | `fb69529388f7f12d405e708a993571d50a2ae28facfa153433bca7a15f162386` |
| `PlatformSec.c` | 908 | 40 | `43525fec015bab2d3f1f29b63f76a2bafbd8841905a34641c2c04c3170523139` |
| `PlatformSecLib.inf` | 668 | 29 | `dab61bab1564128ffd970ea2f57be4fbf669527039809f34f99df0030369ac98` |
| `AArch64/PlatformHelper.S` | 212 | 10 | `a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8` |

Grouped by class:

| Class | Count | Files |
|---|---:|---|
| `.c` | 1 | `PlatformSec.c` (908) |
| `.h` | 1 | `PlatformRegisters.h` (260) |
| `.inf` | 1 | `PlatformSecLib.inf` (668) |
| `.S` | 1 | `AArch64/PlatformHelper.S` (212) |
| other | 0 | — |

Top level: 3 files (`PlatformRegisters.h`, `PlatformSec.c`,
`PlatformSecLib.inf`) + 1 subdir `AArch64/`. No other files, no hidden
files in the live walk. Header matches PLATREGHDR1 (14 lines, WDT pair
`APSS_WDT_OFFSET 0x10000` :7 / `APSS_WDT_ENABLE_OFFSET 0x8` :12).

## Task 2 — PlatformInitialize definition (grep scoped to lib dir)

Scoped grep across the whole lib dir (all 4 files): exactly **1** hit for
token `PlatformInitialize` as a definition name —
`PlatformSec.c:30` `PlatformInitialize ()`. (`PlatformAssemblyInitialize`
in `AArch64/PlatformHelper.S:8` is a distinct token, not a hit.)

Definition path+span: `/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c:29-40`
(`VOID` :29, signature :30, `{` :31, closing `}` :40 = EOF of the
40-line file). DisableWatchDogTimer call line verbatim :33, neighbours
±5 (:28-:38):

```
28:
29: VOID
30: PlatformInitialize ()
31: {
32:   // Disable WatchDog Timer
33:   DisableWatchDogTimer ();
34:
35:   // Set MDP SIDs
36:   //CONST UINT16 MdpStreams[] = { 0x800, 0x801 };
37:
38:   // Detach IOMMU Domains
39:   //ArmSmmuDetach (MdpStreams, ARRAY_SIZE (MdpStreams));
40: }
```

Only live statement in the body is :33; :35-:39 are comments (MDP SIDs /
IOMMU detach commented out). Matches QTIMERSEC1 (`PlatformInitialize`
caller at :33, `DisableWatchDogTimer:14-27` callee).

## Task 3 — INF class line

`PlatformSecLib.inf` (29 lines, present). LIBRARY_CLASS is **present**
(×1; absent-token ×0 applies only if missing — it is not):

```
8:   BASE_NAME                      = PlatformSecLib
12:   LIBRARY_CLASS                  = PlatformSecLib
```

Also: `MODULE_TYPE = SEC` :10, `[Sources]` `PlatformSec.c` :15,
`[Sources.AArch64]` `AArch64/PlatformHelper.S` :18 — consistent with the
Task 1 inventory (exactly the one `.c` + the one `.S`).

## Harness

`scripts/test-platseclib1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-list asserts inventory == the 4 actuals above (name/size/lines/sha256
each), subdirs==[`AArch64`], classes {.c:1,.h:1,.inf:1,.S:1},
`PlatformInitialize` scoped-grep == [:30] only, span :29-40,
WDT call :33 verbatim + neighbours :28-:38, INF :8/:12 verbatim (+
:15/:18 sources), header WDT pair + callee :14-27/:26, in-run hash
stability. `--seed`: `PlatformSec.c` copied to
`tmp/phase-platseclib1/seed-PlatformSec.c`,
`PlatformInitialize`->`PlatformInitializex` flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-platseclib1.py` | PASS rc0 fails=0 | `logs/phase-platseclib1-harness.log` |
| `python3 scripts/test-platseclib1.py --seed` | FAIL as required rc1 fails=2 | `logs/phase-platseclib1-seed.log` |
| cleanup verify absent | `tmp/phase-platseclib1/` absent (post-seed + post-final) | `logs/phase-platseclib1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-platseclib1-final.log` |

Cleanup: `tmp/phase-platseclib1/` deleted entirely, verified absent
before and after final run. Deliverables ONLY: this audit,
`scripts/test-platseclib1.py`, `logs/phase-platseclib1-*.log`.

## Verdict

`PLATSECLIB-INVENTORY-NAMED` — `PlatformSecLib/` = 4 files
(`PlatformSec.c` 908B/40L, `PlatformRegisters.h` 260B/14L,
`PlatformSecLib.inf` 668B/29L, `AArch64/PlatformHelper.S` 212B/10L;
classes .c1/.h1/.inf1/.S1); `PlatformInitialize` sole definition
`PlatformSec.c:29-40`, `DisableWatchDogTimer ();` at :33; INF
`LIBRARY_CLASS = PlatformSecLib` :12, `BASE_NAME = PlatformSecLib` :8.
No gaps.
