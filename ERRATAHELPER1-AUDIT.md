# ERRATAHELPER1 audit — ErrataPatchesLib.c helper segment :11-42 live read

Lane ERRATAHELPER1. LIGHT: no builds, no device/flash, no QEMU/network.
Python stdlib grep/read only, `nice -n 10`, ≤30s. Scratch only
`tmp/phase-erratahelper1/` (seed copy inside, removed by harness; dir
deleted at end, verified absent). Logs: `logs/phase-erratahelper1-*.log`.
LIVE tree read-only (hash spot pinned in harness).

Prior anchor (read first): ERRATAPATCH1-AUDIT.md — helper `:15-42`
quoted verbatim, guard ±4 `:11-19`, loop `:22` `[Base,End)`, read `:24`,
match `:27` `(Instruction & ~0x1F) != 0xD5381020`, write `:32`,
flush `:35-36`, macro-guard `:15`. All re-read live below.

Live def path (LIVE = `/home/signalss/a71/uefi`):
`Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c`
(63 lines, 1618 B, sha256 `93abd8ce8412034885ed2295b2833dbd7c7eee12781d6848faa6cb6c4afbe37a`).

## Verdict

`ERRATAHELPER-SEGMENT-NAMED` — full `:11-42` quote below, MATCH
ERRATAPATCH1 tokens, no headline drift. **Boot priority note:**
helper guarded `:15` `#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1`;
ERRATAPATCH1 chain value `= 0` means helper body compiles out in a71
build (source claim, not re-audited here).

## Task 1 — full segment :11-42 (every nonblank line verbatim)

Blank lines in live file at `:12,14,25,30,33,37` omitted only as blank
lines; every nonblank line `:11-42` quoted, line-number prefix added:

```
11: #include <Library/AssemblyUtilsLib.h>
13: #include "ShellCode.h"
15: #if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1
16: VOID
17: ApplyReadActlrEl1Patch (
18:   IN EFI_PHYSICAL_ADDRESS Base,
19:   IN EFI_PHYSICAL_ADDRESS End)
20: {
21:   // Go thru Winload Memory
22:   for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {
23:     // Get Current Instruction
24:     UINT32 Instruction = ARM64_INSTRUCTION (Current);
26:     // Verify Instruction | mrs x?, actlr_el1
27:     if ((Instruction & ~0x1F) != 0xD5381020) {
28:       continue;
29:     }
31:     // Replace Instruction | mov x?, #0x0
32:     ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);
34:     // Flush Cache
35:     WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
36:     InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);
38:     // Show Progress
39:     DEBUG ((EFI_D_WARN, "[WINLOAD] Patched ACTLR_EL1 Instruction at 0x%p\n", Current));
40:   }
41: }
42: #endif
```

Nonblank count: 26 (`:11,13,15-24,26-29,31-32,34-36,38-42`).
Drift vs ERRATAPATCH1 helper/guard±4 quotes: NONE.

## Task 2 — flush calls :35-36 verbatim

| Line | Verbatim | Token class |
|---|---|---|
| `:35` | `WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);` | cache-maint API name as written |
| `:36` | `InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);` | cache-maint API name as written |

Both args `(VOID *)Current, ARM64_INSTRUCTION_LENGTH` as written;
`:34` comment `// Flush Cache` precedes, `:39` DEBUG follows.

## Task 3 — alignment / step

Loop increment lines verbatim (only step line in segment):

```
22:   for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {
```

- Step token: `ARM64_INSTRUCTION_LENGTH` (`Current += …` `:22`;
  also flush length `:35-36`). Segment lines with token: `[22,35,36]`.
- Numeric step value: not in segment (macro body outside `:11-42`);
  4-byte value not asserted from segment alone.
- Unaligned-End handling lines: NONE — no align token; no
  End/Base alignment mask, rounding, or
  `Current < End` clamp beyond `:22` `[Base,End)` test. `~0x1F` at
  `:27`/`:32` masks instruction dest-reg bits, not addresses.

## UNRESOLVED / gaps

- `ARM64_INSTRUCTION` / `ARM64_INSTRUCTION_LENGTH` macro bodies not
  chased (outside segment); numeric instruction length not proven here.
- Compiled/boot effect (macro `= 0` chain) carried from ERRATAPATCH1
  only; no build/device in scope (CAPS).

## Harness

`scripts/test-erratahelper1.py` (stdlib): pinned sha+len+lines for
Qcom `ErrataPatchesLib.c`; live asserts every nonblank `:11-42`,
guard `:15`, loop/read/match/write `:22/:24/:27/:32`, flush
`:35-36`, step token lines `[22,35,36]`, unaligned-End `NONE`
tokens absent, audit tokens. `--seed` flips `W` of
`WriteBackInvalidateDataCacheRange` in tmp copy
(`tmp/phase-erratahelper1/seed-erratahelper.c`, removed by harness)
→ pinned sha FAIL rc1, production untouched. Exit 0/1/2. Runs:
`logs/phase-erratahelper1-harness.log` (PASS rc0),
`logs/phase-erratahelper1-seed.log` (FAIL rc1), plus post-cleanup pair.

## Cleanup

Scratch `tmp/phase-erratahelper1/` deleted after runs and verified absent
(`logs/phase-erratahelper1-cleanup.log`); post-cleanup harness PASS
(`logs/phase-erratahelper1-harness-postclean.log`) + `--seed` FAIL rc1
(`logs/phase-erratahelper1-seed-postclean.log`); LIVE tree sha unchanged
(harness pin).
