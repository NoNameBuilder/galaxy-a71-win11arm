# CNTVCT-AUDIT — TimerLib stall early-use trace (FBSERIAL residue, CNTVCT lane)

Host-only static source. No device ops, no Mu edits, no git ops.
Scratch only `tmp/phase-cntvct/` (snapshots first, deleted at end).
Logs `logs/phase-cntvct-*.log`. Inputs: `acpi/FBSERIAL-AUDIT.md`
(10 ms delay per newline via TimerLib; only block condition = counter
poll if frozen; frozen would show first GCD line only, class C),
`acpi/DXEPOST-AUDIT.md` (ArmTimerDxe = AP9, after AP1–AP8),
`acpi/DEBUGCAP-AUDIT.md`, `acpi/DXESEQ-AUDIT.md`, `acpi/GCD-AUDIT.md`.
Sources snapshotted verbatim first: Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`ArmArchTimerLib.c/.inf`, `ArmGenericTimerPhy/VirtCounterLib.c`,
`MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S`, `TimerDxe.c/.inf`,
`Gcd.c`) and live uefi tree (`SiliciumPkg.dsc.inc`, `MooreaPkg.dsc.inc`,
`Sec.c/.inf`, `FrameBufferSerialPortLib.c/.inf`, `FrameBuffer.h`, `a71.dsc`).
All `file:line` below are snapshot = live lines unless marked FD10-built.

**Register-name correction (load-bearing):** FD10 does **not** read
`CNTVCT_EL0`. It reads `CNTPCT_EL0` (physical counter). `CNTVCT_EL0`
would be read only under the virtual counter lib, which this build
does not select (§2). The lane name is generic; every freeze/volume
conclusion below is stated for the counter FD10 actually polls, with
the virtual-counter contrast where it differs.

## Verdict (§4 first)

**Stall pre-AP9 is sound by construction; frozen counter remains the
only hang form, slow counter is not a hang.** `MicroSecondDelay`
(10 ms/newline from FB serial) resolves to a BASE-class TimerLib that
polls the physical counter register directly (`mrs x0, cntpct_el0`) —
no TimerArch protocol, no ArmTimerDxe (AP9), no driver init of any
kind. Frequency is read at runtime from `CNTFRQ_EL0`
(`mrs x0, cntfrq_el0`); there is no `PcdArmArchTimerFreq` token
anywhere in the feed, SiliciumPkg, QcomPkg, MooreaPkg, or a71Pkg
(0 hits), hence no fixed-PCD value in this build to record. No local
source writes `CNTCR`, `CNTKCTL`, `CNTVOFF`, or `CNTFRQ` (0 hits,
`logs/phase-cntvct-freeze-evidence.log`); a frozen physical counter
would require EL3/EL2 firmware outside this tree to have left the
counter disabled (inference, §3) — no local evidence for it. Volume
math (§4): 2 GCD lines × 10 ms = 20 ms pre-assert; ~60 lines to AP9
≈ 600 ms nominal, ≈ 1.8 s even at ⅓ counter frequency — bounded and
visibly progressing. Hard freeze at the first newline (first GCD
line only, no `BaseAddress…`, no ASSERT) is the sole CNTVCT-class
failure signature, unchanged from FBSERIAL §4 / LH-d class C.

## 1. Stall impl — exact code

`ArmArchTimerLib.c` (feed `ArmPkg/Library/ArmArchTimerLib/`):

- `MicroSecondDelay` `:140-159`: `while (MicroSeconds >= 1000000U)`
  `:149` peels 1 s chunks (bounded by argument), remainder via
  `NanoSecondDelay (MicroSeconds * 1000U)` `:155`.
- `NanoSecondDelay` `:97-128`: ticks =
  `MulDivWithRounding (NanoSeconds, GetPlatformTimerFreq (), 1000000000U, TRUE)`
  `:111`; seed read `PreviousSystemCounterVal =
  ArmGenericTimerGetSystemCount ()` `:114`; poll loop `:117-125`:

```c
while (TimerTicks64 > 0) {
  SystemCounterVal = ArmGenericTimerGetSystemCount ();
  DeltaCounterVal = (SystemCounterVal - PreviousSystemCounterVal)
                    & (MAX_UINT64 >> 8);
  TimerTicks64            -= MIN (TimerTicks64, DeltaCounterVal);
  PreviousSystemCounterVal = SystemCounterVal;
}
```

This is a **delta-accumulation loop, not a compare-register loop**:
no `CNTP_CVAL`/`CNTV_CVAL` access anywhere in the file
(harness-asserted). Termination iff cumulative counter delta reaches
`TimerTicks64`. Frozen counter ⇒ delta 0 ⇒ `TimerTicks64` never
decrements ⇒ infinite loop. The 56-bit mask (`>> 8`) only bounds
per-iteration delta accounting; it cannot create or break a hang.

Call chain to the register (FD10 instance, §2):
`ArmGenericTimerGetSystemCount()` (`ArmGenericTimerPhyCounterLib.c:85-90`)
→ `ArmReadCntPct()` → `AArch64ArchTimerSupport.S:59`
`mrs x0, cntpct_el0`. (Virtual contrast:
`ArmGenericTimerVirtCounterLib.c:89` → `ArmReadCntvCt()` →
`.S:106` `mrs x0, cntvct_el0` — not linked in FD10.)

Caller: FB serial `AdvanceNewLine` calls
`MicroSecondDelay (FB_DELAY_US)` exactly once per `'\n'`/X-wrap
(`FrameBufferSerialPortLib.c:108`; `PcdFrameBufferDelay|10000`
`SiliciumPkg.dsc.inc:97`, `FrameBuffer.h:10`) — FBSERIAL §1.

## 2. Freq source + FD10 instance selection

**Frequency: runtime `CNTFRQ_EL0`, no PCD.** `GetPlatformTimerFreq`
(`ArmArchTimerLib.c:26-37`) = `ArmGenericTimerGetTimerFreq()` `:32`
(with `ASSERT (TimerFreq != 0)` `:34`), Phy lib `:58-63` =
`ArmReadCntFrq()`, asm `.S:48` `mrs x0, cntfrq_el0`. `PcdArmArchTimerFreq`
matches **0 files** across feed ArmPkg + Silicium/Qcom/Moorea/a71
(inventory log). So the build carries no numeric freq value; the
hardware register is the sole source. (What SM7150 firmware programs
into `CNTFRQ_EL0` is outside local sources — not recorded here.)

**Instance: physical, not virtual.** Chain (each link harness-checked):
`a71.dsc` `!include MooreaPkg/MooreaPkg.dsc.inc` →
`MooreaPkg.dsc.inc:15` `USE_PHYSICAL_TIMER = 1` →
`QcomPkg.dsc.inc:10` `!include SiliciumPkg/SiliciumPkg.dsc.inc` →
`SiliciumPkg.dsc.inc:139-142` selects
`ArmGenericTimerPhyCounterLib.inf` under `USE_PHYSICAL_TIMER == 1`
(Virt lib is the `!else` branch) → `:151`
`TimerLib|ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.inf`.
FD10 build-tree ground truth: built `DxeCore.inf:334` and `Sec.inf:79`
list `ArmGenericTimerPhyCounterLib.inf`; Virt lib count 0 in built
DxeCore GNUmakefile and `logs/phase-fd10fix-build3.log`
(`logs/phase-cntvct-deps.log`).

Edge case (distinct from freeze): `CNTFRQ_EL0 == 0` hits the `:34`
ASSERT. FD10 DEBUG has assert+deadloop enabled (DEBUGCAP §1), and
`DebugAssert` itself prints via the same FB writer whose newline
re-enters Stall — recursion, not FBSERIAL's "returns at once" (that
assumed asserts off). Hypothetical only: `CNTFRQ` reads 0 only on
impls without the arch timer, which TimerDxe would also reject
(`TimerDxe.c:369`); no local evidence.

## 3. Pre-AP9 dependency + freeze scenario

**No dependency on ArmTimerDxe/TimerArch.** `ArmArchTimerLib.inf:12-14`:
`MODULE_TYPE = BASE`, `LIBRARY_CLASS = TimerLib` — statically linked
into every consumer (SEC `Sec.inf:47`, FB serial
`FrameBufferSerialPortLib.inf:22`, DxeCore/MemoryInit via DSC class
mapping `:151`). `ArmArchTimerLib.c` contains no `LocateProtocol`,
no `gBS->`, no TimerArch reference (harness-asserted). ArmTimerDxe
(AP9, DXEPOST §AP table) at `TimerInitialize` (`TimerDxe.c:355`)
only locates the interrupt protocol, masks then re-enables
`CNTP_CTL` (`:434-435` `ARM_ARCH_TIMER_ENABLE` = comparator-interrupt
enable, *not* counter enable), programs compare values, and installs
TimerArch (`:425-427`). The free-running counter increments
regardless of `CNTP_CTL.EN`; Stall therefore works from SEC onward,
8 dispatches before AP9. SEC itself links TimerLib but its success
path calls no Stall at all (`Sec.c` includes `TimerLib.h:16`, zero
`MicroSecondDelay`/`NanoSecondDelay` calls) — so SEC "success" is
non-evidence for the timer path (FBSERIAL §3), while DxeCore GCD
lines are the first exercised delays.

**Freeze hypotheses — local evidence (all inference-marked):**

| Mechanism | Could freeze FD10's poll? | Local evidence |
|---|---|---|
| `CNTCR.EN=0` (counter enable, EL3/EL2 SYSREG) | Yes — the only register that stops `CNTPCT` incrementing | **0 hits** for `CNTCR` across Silicium/Qcom/Moorea/a71 trees; no UEFI code can write it from EL1. *Inference:* would require Samsung EL3/EL2 firmware (XBL/BL31, outside this tree) to hand over with counter disabled — implausible for a counter the whole boot chain times from, but host-unprovable. |
| `CNTKCTL_EL1` PL0PCTEN/PL0VCTEN=0 | No at UEFI EL1/EL2 (gates EL0 access only) | 0 hits locally; accessors exist in asm (`.S:63-70`) but no caller in scoped trees. *Inference:* irrelevant unless UEFI ran at EL0, which it does not. |
| `CNTVOFF_EL2` (virtual offset) | **Impossible** for FD10 (physical poll ignores it); even for CNTVCT it biases value, never rate | 0 hits locally; FD10 never reads CNTVCT (§2). Offset cannot freeze a delta loop in any case — delta cancels constant offset. |
| `CNTP_CTL.EN=0` pre-AP9 | No — gates compare interrupt generation, not counting | TimerDxe sets it only at `:434` (AP9); Stall pre-AP9 unaffected by construction (§3 above). |

Verdict on freeze: **no local mechanism found; residual is purely
external-firmware (EL3 `CNTCR`) and unprovable/undisprovable from
host sources.** No Silicium SEC/ArmPlatform timer-init code writes
any of these registers (grep set in `logs/phase-cntvct-freeze-evidence.log`:
`CNTCR|CNTKCTL|CNTVOFF|PL0PCTEN|PL0VCTEN|ArmWriteCntFrq|ArmGenericTimerSetTimerFreq|ArmGenericTimerEnableTimer` = 0 hits in
SiliciumPkg+QcomPkg+MooreaPkg+a71Pkg).

## 4. Volume math — hang vs slow

Per-newline cost = 10,000 µs (`PcdFrameBufferDelay`, harness-parsed).
Visible `'\n'`-terminated DEBUG lines (DEBUG_INFO+ERROR only, mask
`0x80000040`, DEBUGCAP §1; DXESEQ §1 ordering):

| Window | Lines | Stall total @10 ms |
|---|---|---|
| SEC success path | 0 glyph writes (WARN masked before writer) | 0 |
| DxeCore → GCD assert (pre-assert) | 2 (`Gcd.c:2512` + `:2513`, harness-counted between print and `:2518` ASSERT) | **20 ms** |
| → GCD primed + D7 print (DXESEQ D4/D7) | ~4 | ~40 ms |
| → AP9 ArmTimerDxe dispatch (est: + HOB dump ~24 lines D9 + AP1–AP8 `Loading driver`/`InstallProtocolInterface` ~28) | ~60 | ~600 ms |

Wrong-frequency case: actual delay scales by
`CNTFRQ_read / CNTFRQ_actual`. At ⅓ actual rate each 10 ms becomes
30 ms real: pre-assert 60 ms, to-AP9 ~1.8 s. Even ÷10 gives
200 ms / ~6 s — **bounded seconds, screen keeps progressing**.
Criterion: *slow* = later lines appear within seconds of waiting;
*frozen* = hard stop inside the first `'\n'` (first GCD line glyphs
drawn direct to WT framebuffer, flush at `FrameBufferSerialPortLib.c:276`
never runs, interrupts left disabled) — complete first line
`CoreInitializeMemoryServices:` only, no `BaseAddress…` line, no
ASSERT (FBSERIAL §4). A photographed ASSERT line exonerates this
path entirely (same writer, same Stall).

## 5. Harness

`scripts/test-cntvct.py` (stdlib only; snapshot-first
`tmp/phase-cntvct/snap/`, then live feed/uefi trees, so post-cleanup
PASS reads live): stall tokens (delta loop, MIN decrement, 56-bit
mask, no compare-reg, no protocol), freq tokens (`ArmReadCntFrq` →
`mrs cntfrq_el0`, no `PcdArmArchTimerFreq`), instance tokens
(Phy `ArmReadCntPct` → `mrs cntpct_el0` vs Virt `cntvct_el0` contrast,
`USE_PHYSICAL_TIMER=1`, DSC mappings, BASE inf, FD10 built-DxeCore.inf
Phy-only ground truth when present), pre-AP9 tokens (TimerDxe installs
TimerArch/no Stall calls, FB single delay site, SEC zero delay calls,
no freeze-register writes), volume math (delay=10000 µs parsed,
GCD lines counted live =2 → 20 ms; 60-line est → 600 ms / 1800 ms @⅓).

Seed `--seed`: copies `AArch64ArchTimerSupport.S` to
`tmp/phase-cntvct/seed-AArch64ArchTimerSupport.S`, flips the CNTFRQ
read token `mrs x0, cntfrq_el0` → `mrs x0, cntvct_el0`; CNTFRQ check
FAILs rc1 (1 check), production sha256 unchanged, seed copy removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-cntvct.py` | PASS rc0, pre-cleanup | `logs/phase-cntvct-harness.log` |
| `python3 scripts/test-cntvct.py --seed` | FAIL as required rc1 | `logs/phase-cntvct-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-cntvct-harness-postclean.log` |

Evidence: `logs/phase-cntvct-inventory.log` (snapshot/PcdArmArchTimerFreq=0/
FD10 built Phy tokens), `logs/phase-cntvct-freeze-evidence.log`
(freeze-token grep = 0 hits + TimerDxe init excerpt),
`logs/phase-cntvct-deps.log` (TimerDxe/counter-lib infs, DSC tokens),
`logs/phase-cntvct-volume.log` (GCD line numbers, delay PCD).

## Cleanup

Scratch only `tmp/phase-cntvct/`; deleted before finish, verified
absent (`logs/phase-cntvct-cleanup.log`), harness re-run PASS
post-cleanup. No paths written besides this audit,
`scripts/test-cntvct.py`, and `logs/phase-cntvct-*.log`.
