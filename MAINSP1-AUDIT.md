# MAINSP1 audit — post-MainEntryPoint stack segment `:51-:62` read

Lane MAINSP1 (LIGHT, read-only). Python stdlib read only,
`nice -n 10`, ≤30 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-mainsp1/` (seed copy during seeded run,
deleted at end, verified absent). Logs `logs/phase-mainsp1-*.log`.
Trees read-only; hash spot stable in harness.

**VERDICT: `MAINSP-SEGMENT-NAMED`** — live `:51-:62` quoted full
below; `:51 mov sp, x2` MATCH MAINENTRY1 fallthrough token.
Token census in segment: `mov` ×2 (`:51/:54`), `sp` ×1 (`:51`),
`b` ×1 (`:57`), `mrs`/`msr`/`bl`/`add` ×0 each. Boundary `:62`
comment-class, next line `:63 ldr x1, =ASM_PFX (SecEntry)`
MATCH SECENTRYLD1; `62+1=63`, `63-51=12`.

## Read first (quoted)

MAINENTRY1-AUDIT.md (`MAINENTRY-BODY-NAMED`): file 1885 B / 73 lines,
sha256 `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39`;
segment `:42-:50` verbatim (`:42 ASM_PFX (MainEntryPoint):`,
`:44 MOV64 (x0, FixedPcdGet64 (PcdCPUCoresStackBase))`,
`:45 MOV32 (x1, FixedPcdGet32 (PcdCPUCorePrimaryStackSize))`,
`:48 add x2, x0, x1`); fallthrough `:50 // Set Stack Pointer`
comment → `:51 mov sp, x2` outside segment.

SECENTRYLD1-AUDIT.md (`SECENTRYLD-SEGMENT-NAMED`): same file/sha;
segment `:50-:73` quoted (`:51 mov sp, x2`, `:62 // tree, so
UniXNURamDiskDxe rejected it and no initrd volume ever appeared.`,
`:63 ldr x1, =ASM_PFX (SecEntry)`, `:70 blr x1`).

## Task 1 — live segment `:51-:62` (FULL, verbatim)

Live file:
`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S`

| size | lines | sha256 |
|---:|---:|---|
| 1885 B | 73 | `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39` |

MATCH MAINENTRY1/SECENTRYLD1 hash spot. Segment `:51-:62` (12/12 lines):

```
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
```

| Claim (MAINENTRY1) | Live actual | Result |
|---|---|---|
| `:51 mov sp, x2` (fallthrough instruction) | `:51   mov   sp, x2` | **MATCH** |
| file sha `1cb5a130...e39` | `1cb5a130...e39` (1885 B / 73 L) | **MATCH** |

Lines `:52-:62` newly quoted here as segment vs MAINENTRY1 `:51`
token / SECENTRYLD1 `:50-:73` tail: clear-stack body `:53-:57`,
blanks `:52/:58`, SecEntry-arg comment `:59-:62`.

## Task 2 — token census in segment `:51-:62`

Method: word-boundary (`\b<token>\b`, case-sensitive) per line in
`:51-:62` only. Counts/lines are live actuals from harness recompute.

| Token | Count | Lines |
|---|---:|---|
| `mov` | ×2 | 51, 54 |
| `sp` | ×1 | 51 |
| `mrs` | ×0 | — |
| `msr` | ×0 | — |
| `bl` | ×0 | — |
| `b` | ×1 | 57 |
| `add` | ×0 | — |

Note: `b` ×1 is `:57 b.lt` (`.` is a word boundary; the `0b`
operand is not a `\bb\b` hit — `0` is a word char, no boundary
before `b`). `\bbl\b` ×0: no `bl`/`blr` in segment. `add` is
`:48`, immediately before segment, not counted here.

Setup-class lines in segment (non-blank, non-comment, non-label
instructions; 5/5, ≤10 quoted):

| Line | Verbatim | Class |
|---:|---|---|
| 51 | `  mov   sp, x2` | set stack pointer (x2 = stack end from `:48 add`) |
| 54 | `  mov   x3, xzr` | clear-stack zero value |
| 55 | `0:stp   x3, x3, [x0], #16` | store pair, post-increment (numeric-label loop head `0:`) |
| 56 | `  cmp   x0, x2` | clear loop bound check |
| 57 | `  b.lt  0b` | branch back to `0:` while x0 < x2 |

## Task 3 — boundary `:62` → `:63` SecEntry load

| Line | Verbatim | Class |
|---:|---|---|
| 62 (last segment line) | `  // tree, so UniXNURamDiskDxe rejected it and no initrd volume ever appeared.` | **comment** (not label, not instruction) |
| 63 (next, outside segment) | `  ldr   x1, =ASM_PFX (SecEntry)` | instruction (SecEntry address load) |

| Claim (SECENTRYLD1) | Live actual | Result |
|---|---|---|
| `:62 // tree, so UniXNURamDiskDxe rejected it and no initrd volume ever appeared.` | `:62   // tree, so UniXNURamDiskDxe rejected it and no initrd volume ever appeared.` | **MATCH** |
| `:63 ldr x1, =ASM_PFX (SecEntry)` | `:63   ldr   x1, =ASM_PFX (SecEntry)` | **MATCH** |

Order arithmetic: segment length `62-51+1=12` lines; SecEntry
load immediately after segment, `63 = 62+1`; load is 12 lines
after segment head, `63-51=12`. Flow reaching `:62` (comment,
no label/branch diverts) falls through to `:63 ldr` next line.

## Harness

`scripts/test-mainsp1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-read asserts size/lines/sha + hash stability, FULL `:51-:62`
verbatim, `:50` predecessor comment, word-boundary census
(`mov` ×2 `:51/:54`, `sp` ×1 `:51`, `b` ×1 `:57`,
`mrs`/`msr`/`bl`/`add` ×0), setup lines `:51/:54/:55/:56/:57`
exact, `:62` comment-class + `:63 ldr` + boundary arithmetic,
MAINENTRY1/SECENTRYLD1 quoted tokens, verdict token. `--seed`:
`.S` copied to `tmp/phase-mainsp1/seed-ModuleEntryPoint.S`,
`mov   sp, x2`→`mov   sp, x9` flip, checks against seed copy
must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-mainsp1.py` | PASS rc0 fails=0 | `logs/phase-mainsp1-harness.log` |
| `python3 scripts/test-mainsp1.py --seed` | FAIL as required rc1 | `logs/phase-mainsp1-seed.log` |
| cleanup verify absent | `tmp/phase-mainsp1/` absent | `logs/phase-mainsp1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-mainsp1-final.log` |

Cleanup: `tmp/phase-mainsp1/` deleted entirely, verified absent
before final run. Deliverables ONLY: this audit,
`scripts/test-mainsp1.py`, `logs/phase-mainsp1-*.log`.

## Verdict

`MAINSP-SEGMENT-NAMED` — live `:51-:62` MATCH MAINENTRY1 `:51
mov sp, x2` token (sha `1cb5a130...e39`); segment is set-SP +
clear-stack loop (`mov x3,xzr`/`stp`/`cmp`/`b.lt 0b`) + SecEntry-arg
comment `:59-:62`; token census `mov` ×2, `sp` ×1, `b` ×1,
`mrs`/`msr`/`bl`/`add` ×0 word-boundary in segment; `:62`
comment-class boundary to `:63 ldr x1, =ASM_PFX (SecEntry)`
MATCH SECENTRYLD1 (`63=62+1`, `63-51=12`). No gaps.
