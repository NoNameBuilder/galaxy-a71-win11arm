# MAINENTRY1 audit — MainEntryPoint body segment :42-:50 read

Lane MAINENTRY1 (LIGHT, read-only). Python stdlib read only,
`nice -n 10`, ≤30 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-mainentry1/` (seed copy during seeded run,
deleted at end, verified absent). Logs `logs/phase-mainentry1-*.log`.
Trees read-only; hash spot stable in harness.

**VERDICT: `MAINENTRY-BODY-NAMED`** — live `:42-:50` quoted full
below; `ASM_PFX (MainEntryPoint):` `:42` MATCH SECENTRYLD1.
Token census in segment: `sp`/`mrs`/`msr`/`bl`/`b`/`mov` word-boundary
×0 each. Fallthrough `:50` is comment-class (`// Set Stack Pointer`),
next instruction `:51 mov sp, x2` (outside segment).

## Read first (quoted)

SECENTRYLD1-AUDIT.md (`SECENTRYLD-SEGMENT-NAMED`): file 73 lines,
sha256 `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39`;
segment `:50-:73` quoted (`:50 // Set Stack Pointer`, `:51 mov sp, x2`,
`:63 ldr x1, =ASM_PFX (SecEntry)`, `:70 blr x1`); `MainEntryPoint`
definition `:42 ASM_PFX (MainEntryPoint):`, first lines `:43 // Get
Stack Details`, `:44 MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))`,
`:45 MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))`, `:46` blank.

MODENTRY1-AUDIT.md (`MODENTRY-ORDER-NAMED`): sequence `:33 bl
ASM_PFX (ArmEnableVFP)`, `:37 1:bl ASM_PFX (SetupExceptionLevel1)`,
`:38 b ASM_PFX (MainEntryPoint)`, `:39 2:bl ASM_PFX (SetupExceptionLevel2)`,
`:40 b ASM_PFX (MainEntryPoint)`; then `:63 ldr x1, =ASM_PFX (SecEntry)`,
`:70 blr x1`.

## Task 1 — live segment `:42-:50` (FULL, verbatim)

Live file:
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S`

| size | lines | sha256 |
|---:|---:|---|
| 1885 B | 73 | `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39` |

MATCH SECENTRYLD1 hash spot. Segment `:42-:50` (9/9 lines):

```
42: ASM_PFX (MainEntryPoint):
43:   // Get Stack Details
44:   MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))
45:   MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))
46:
47:   // Set Stack End Address
48:   add   x2, x0, x1
49:
50:   // Set Stack Pointer
```

| Claim (SECENTRYLD1) | Live actual | Result |
|---|---|---|
| `:42 ASM_PFX (MainEntryPoint):` definition label | `:42 ASM_PFX (MainEntryPoint):` | **MATCH** |
| `:43 // Get Stack Details` | `:43   // Get Stack Details` | **MATCH** |
| `:44 MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))` | `:44   MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))` | **MATCH** |
| `:45 MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))` | `:45   MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))` | **MATCH** |
| `:46` blank | `:46` (blank) | **MATCH** |
| `:50 // Set Stack Pointer` (segment head there) | `:50   // Set Stack Pointer` | **MATCH** |
| file sha `1cb5a130...e39` | `1cb5a130...e39` (1885 B / 73 L) | **MATCH** |

Lines `:47-:49` newly quoted here live vs SECENTRYLD1 head:
`:47 // Set Stack End Address`, `:48 add x2, x0, x1`, `:49` blank.

## Task 2 — token census in segment `:42-:50`

Method: word-boundary (`\b<token>\b`, case-sensitive) per line in
`:42-:50` only. Counts are live actuals from harness recompute.

| Token | Count | Lines |
|---|---:|---|
| `sp` | ×0 | — |
| `mrs` | ×0 | — |
| `msr` | ×0 | — |
| `bl` | ×0 | — |
| `b` | ×0 | — |
| `mov` | ×0 | — |

Note: `MOV64`/`MOV32` at `:44/:45` are macros, not the `mov` token
(`\bmov\b` ×0; word-boundary excludes the `64`/`32` suffix).
`mov sp` is `:51`, immediately after segment (Task 3).

Setup-class lines in segment (non-blank, non-comment, non-label
instructions; 3/3, ≤10 quoted):

| Line | Verbatim | Class |
|---:|---|---|
| 44 | `  MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))` | stack-base load macro |
| 45 | `  MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))` | stack-size load macro |
| 48 | `  add   x2, x0, x1` | stack-end add (x2 = x0+x1) |

## Task 3 — fallthrough + branch-to-MainEntryPoint sites

Fallthrough at segment end:

| Line | Verbatim | Class |
|---:|---|---|
| 50 | `  // Set Stack Pointer` | **comment** (not label, not instruction) |
| 51 (next, outside segment) | `  mov   sp, x2` | instruction (fallthrough target) |

Execution entering `:42` falls through `:43-:49` to `:50` comment,
then `:51 mov sp, x2`. No branch/label at `:50` diverts flow.

Branch sites `:38/:40`, context ±2 re-quoted live (MATCH MODENTRY1):

`:38` ±2 = `:36-:40`:

```
36:   EL1_OR_EL2 (x0)
37: 1:bl    ASM_PFX (SetupExceptionLevel1)
38:   b     ASM_PFX (MainEntryPoint)
39: 2:bl    ASM_PFX (SetupExceptionLevel2)
40:   b     ASM_PFX (MainEntryPoint)
```

`:40` ±2 = `:38-:42`:

```
38:   b     ASM_PFX (MainEntryPoint)
39: 2:bl    ASM_PFX (SetupExceptionLevel2)
40:   b     ASM_PFX (MainEntryPoint)
41:
42: ASM_PFX (MainEntryPoint):
```

| Claim (MODENTRY1) | Live actual | Result |
|---|---|---|
| `:38 b ASM_PFX (MainEntryPoint)` | `:38   b     ASM_PFX (MainEntryPoint)` | **MATCH** |
| `:40 b ASM_PFX (MainEntryPoint)` | `:40   b     ASM_PFX (MainEntryPoint)` | **MATCH** |
| `:37 1:bl ...SetupExceptionLevel1`, `:39 2:bl ...SetupExceptionLevel2` | as quoted above | **MATCH** |

## Harness

`scripts/test-mainentry1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-read asserts size/lines/sha + hash stability, FULL `:42-:50`
verbatim, word-boundary census (all ×0), setup lines `:44/:45/:48`
exact, `:50` comment-class + `:51 mov sp, x2`, branch contexts
`:36-:40` and `:38-:42` exact, SECENTRYLD1/MODENTRY1 quoted tokens,
verdict token. `--seed`: `.S` copied to
`tmp/phase-mainentry1/seed-ModuleEntryPoint.S`,
`MainEntryPoint`→`MainEntryPoins` flip, checks against seed copy
must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-mainentry1.py` | PASS rc0 fails=0 | `logs/phase-mainentry1-harness.log` |
| `python3 scripts/test-mainentry1.py --seed` | FAIL as required rc1 | `logs/phase-mainentry1-seed.log` |
| cleanup verify absent | `tmp/phase-mainentry1/` absent | `logs/phase-mainentry1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-mainentry1-final.log` |

Cleanup: `tmp/phase-mainentry1/` deleted entirely, verified absent
before final run. Deliverables ONLY: this audit,
`scripts/test-mainentry1.py`, `logs/phase-mainentry1-*.log`.

## Verdict

`MAINENTRY-BODY-NAMED` — live `:42-:50` MATCH SECENTRYLD1 label
`:42` and `:50` head (sha `1cb5a130...e39`); segment is label +
stack-details/base/size + end-address `add x2, x0, x1`; token census
`sp`/`mrs`/`msr`/`bl`/`b`/`mov` word-boundary ×0 each in segment;
`:50` comment-class fallthrough to `:51 mov sp, x2`; branch sites
`:38/:40` ±2 context MATCH MODENTRY1. No gaps.
