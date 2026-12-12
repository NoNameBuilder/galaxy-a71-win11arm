# SECENTRYLD1 audit — SecEntry load segment read

Lane SECENTRYLD1 (LIGHT, read-only). Python stdlib read/grep only,
`nice -n 10`, ≤30 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-secentryld1/` (seed copy during seeded run,
deleted at end, verified absent). Logs `logs/phase-secentryld1-*.log`.
Trees read-only; hash spot stable in harness.

**VERDICT: `SECENTRYLD-SEGMENT-NAMED`** — live tail `:50-:73` quoted full
below; `ldr x1, =ASM_PFX (SecEntry)` `:63` + `blr x1` `:70` MATCH
MODENTRY1 verbatim. `MainEntryPoint` defined same file `ASM_PFX (...):`
`:42`, reached `b :38/:40`. Arg setup: `mov x0, x19` `:64` before `blr`.

## Read first (quoted)

MODENTRY1-AUDIT.md (`MODENTRY-ORDER-NAMED`): file 1885 B / 73 lines,
sha256 `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39`;
sequence `:63 ldr x1, =ASM_PFX (SecEntry)` (load, in `MainEntryPoint`),
`:64 mov x0, x19`, `:70 blr x1`; branch sites `:38/:40 b ASM_PFX
(MainEntryPoint)`; first call `:23 bl ASM_PFX (PlatformAssemblyInitialize)`.

PLATASM1-AUDIT.md caller context: `bl PlatformAssemblyInitialize :23`
inside `ASM_FUNC (_ModuleEntryPoint)` `:15`; live order `:23 < :63 < :70`;
`:20 mov x19, x0` saves previous-stage x0 (may be clobbered by `:23`).

## Task 1 — live tail segment `:50-:73` (FULL, verbatim)

Live file:
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S`

| size | lines | sha256 |
|---:|---:|---|
| 1885 B | 73 | `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39` |

MATCH MODENTRY1 hash spot. Segment `:50-:73` (24/24 lines):

```
50:   // Set Stack Pointer
51:   mov   sp, x2
52:
53:   // Clear Stack
54:   mov   x3, xzr
55: 0:stp   x3, x3, [x0], #16
56:   cmp   x0, x2
57:   b.lt  0b
58:
59:   // Set Jump Location. SecEntry takes the previous stage's argument in x0,
60:   // which is where the PCS puts the first parameter: it was being passed in x1
61:   // and SecEntry then published the address of SecEntry itself as the device
62:   // tree, so UniXNURamDiskDxe rejected it and no initrd volume ever appeared.
63:   ldr   x1, =ASM_PFX (SecEntry)
64:   mov   x0, x19
65:
66:   // Clear Frame Pointer
67:   mov   x29, xzr
68:
69:   // Jump to C Code
70:   blr   x1
71:
72:   // Do Infinite Spin
73:   b     .
```

| Claim (MODENTRY1) | Live actual | Result |
|---|---|---|
| `:63 ldr x1, =ASM_PFX (SecEntry)` | `:63  ldr   x1, =ASM_PFX (SecEntry)` | **MATCH** |
| `:70 blr x1` | `:70  blr   x1` | **MATCH** |
| `:64 mov x0, x19` | `:64  mov   x0, x19` | **MATCH** |
| file sha `1cb5a130...e39` | `1cb5a130...e39` (1885 B / 73 L) | **MATCH** |

`ldr` form as written: `ldr x1, =ASM_PFX (SecEntry)` — `=` literal-class
operand: pseudo-instruction loading the *address* of symbol `SecEntry`
(`ASM_PFX`-prefixed) into `x1`, not a `[reg]` memory operand. `x1` is
scratch/callee-address register here; transfer is indirect `blr x1 :70`
(never a direct `bl SecEntry`). Comment `:59-:62` records why: first
parameter belongs in `x0` (PCS); prior bug passed address in `x1`.

## Task 2 — `MainEntryPoint` definition (grep scoped `SiliciumPkg/Sec`)

Scope: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/`
(case-sensitive substring per line). Files walked ×7, hit lines ×3,
hit files ×1 (all in `AArch64/ModuleEntryPoint.S`).

| # | Class | Site | Verbatim |
|---:|---|---|---|
| 1 | branch (EL1 path) | `Sec/AArch64/ModuleEntryPoint.S:38` | `  b     ASM_PFX (MainEntryPoint)` |
| 2 | branch (EL2 path) | `Sec/AArch64/ModuleEntryPoint.S:40` | `  b     ASM_PFX (MainEntryPoint)` |
| 3 | **definition (label)** | `Sec/AArch64/ModuleEntryPoint.S:42` | `ASM_PFX (MainEntryPoint):` |

Definition is same-file label `:42` (no `ASM_FUNC`, colon label form),
immediately after `:38/:40` branches. First lines at definition
(label + next 4, classes):

```
42: ASM_PFX (MainEntryPoint):
43:   // Get Stack Details
44:   MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))
45:   MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))
46:
```

I.e. label → comment → stack-base `MOV64` → stack-size `MOV32` → blank;
then `:48 add x2, x0, x1`, `:51 mov sp, x2` (Task 1 segment head).
Definition ×1, branch sites ×2, no other `MainEntryPoint` hit in Sec scope.

## Task 3 — register flow `x19` + arg setup before `blr :70`

`x19` tokens: whole file ×2; in `:23-:73` span ×1 (`:64` only — save
`:20` precedes span, quoted as predecessor). Quoted lines (≤8):

| Line | Verbatim | Role |
|---:|---|---|
| 20 (pre-span save) | `  mov   x19, x0` | save previous-stage x0 (device tree arg) |
| 63 | `  ldr   x1, =ASM_PFX (SecEntry)` | load callee address into x1 |
| 64 | `  mov   x0, x19` | restore first argument into x0 (PCS arg0) |
| 67 | `  mov   x29, xzr` | clear frame pointer (touches neither x0/x1/x19) |
| 70 | `  blr   x1` | indirect transfer to SecEntry |

Arg setup before `blr :70` is exactly two `mov` lines in `:59-:70`
window (`:64`, `:67`); only `:64` sets an argument register. Order:
`:63` (x1 = &SecEntry) < `:64` (x0 = x19 saved arg) < `:67` (x29=0) <
`:70 blr x1`. No `x19` restore needed after (callee-saved, dead).

## Harness

`scripts/test-secentryld1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-read asserts size/lines/sha, FULL `:50-:73` segment verbatim,
`:63 ldr`/`=`-form/`:70 blr`/`:64 mov x0, x19`, `MainEntryPoint` def
`:42` + branches `:38/:40` + first-lines `:43-:46`, Sec-scope grep
counts (7 files / 3 hits / 1 file), `x19` ×2 whole / ×1 in `:23-:73`,
arg order `:63 < :64 < :70`, MODENTRY1/PLATASM1 quoted tokens, verdict
token, in-run hash stability. `--seed`: `.S` copied to
`tmp/phase-secentryld1/seed-ModuleEntryPoint.S`, `SecEntry`→`SecEntr9`
flip, checks against seed copy must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-secentryld1.py` | PASS rc0 fails=0 | `logs/phase-secentryld1-harness.log` |
| `python3 scripts/test-secentryld1.py --seed` | FAIL as required rc1 | `logs/phase-secentryld1-seed.log` |
| cleanup verify absent | `tmp/phase-secentryld1/` absent | `logs/phase-secentryld1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-secentryld1-final.log` |

Cleanup: `tmp/phase-secentryld1/` deleted entirely, verified absent
before final run. Deliverables ONLY: this audit,
`scripts/test-secentryld1.py`, `logs/phase-secentryld1-*.log`.

## Verdict

`SECENTRYLD-SEGMENT-NAMED` — live `:50-:73` MATCH MODENTRY1 (`:63`, `:70`
verbatim, sha `1cb5a130...e39`); `ldr` form `ldr x1, =ASM_PFX (SecEntry)`
(`=` label-address pseudo-load into x1, indirect `blr x1`); `MainEntryPoint`
definition same-file label `:42` (branches `:38/:40`, Sec scope 7 files /
3 hits / 1 file); `x19` save `:20` / restore `mov x0, x19 :64` is arg0
setup before `blr :70`. No gaps.
