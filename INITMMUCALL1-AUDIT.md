# INITMMUCALL1 audit — MemoryInitPeiLib.c InitMmu call segment read

Lane INITMMUCALL1 (LIGHT, read-only). Python stdlib read only,
`nice -n 10`, ≤30s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-initmmucall1/` (seed copy there during seeded
run, deleted in-run; dir removed at end, verified absent). Logs
`logs/phase-initmmucall1-*.log`. Tree read-only; sha256 spot in logs.

**VERDICT: `INITMMUCALL-SEGMENT-NAMED`** — live segment :195-215
quoted FULL below (§1, every nonblank line verbatim); `:207` token
`InitMmu (MemoryTable);` MATCH ARMPLATMMU1; grand-caller
`MemoryPeim` signature :58-64, span to close :215; while :106/:142
MATCH; EOF :215 `}` total 215 lines.

Live file (sha256 spot):

| File | Bytes | Lines | sha256 |
|---|---|---|---|
| `Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c` | 7325 | 215 | `dc5e6ff9d3ae922d1e3b26daee38a4bbab7065754de791232090f13a4ed97af2` |

sha **MATCH** `dc5e6ff9…af2` (ARMPLATMMU1). Root
`/home/signalss/a71/uefi/` (Mu = `Mu_Basecore/`); task shorthand
`ArmPlatformPkg/MemoryInitPeiLib.c` resolves to path above.

## Read-first sources (quoted)

- `ARMPLATMMU1-AUDIT.md` §1 segment :20-45: `:36`
  `Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);`
  in `InitMmu` :24-40; grand-caller :88-95:
  `106:   while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {`,
  `142:     while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {`,
  `207:   InitMmu (MemoryTable);`, `MemoryPeim` :60-215, sha `dc5e6ff9…af2`.
- `ARMMMU1-AUDIT.md` caller #2, same :36 line/args
  `MemoryTable` / `&TranslationTableBase` / `&TranslationTableSize`,
  `InitMmu (MemoryTable);` :207 from its `MemoryPeim`.

## §1 Segment :195-215 verbatim FULL (Task 1)

**MATCH** ARMPLATMMU1 `:207` token. Every nonblank line :195-215
verbatim (15 nonblank; blanks at :195/:199/:202/:205/:208/:213 —
6 blanks — omitted from quote, asserted by harness):

```c
196:         Found = TRUE;
197:         break;
198:       }
200:       NextHob.Raw = GET_NEXT_HOB (NextHob);
201:     }
203:     ASSERT (Found);
204:   }
206:   // Build Memory Allocation Hob
207:   InitMmu (MemoryTable);
209:   if (FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)) {
210:     // Optional feature that helps prevent EFI memory map fragmentation.
211:     BuildMemoryTypeInformationHob ();
212:   }
214:   return EFI_SUCCESS;
215: }
```

InitMmu call in segment: **1 line** (`:207` above), **1 arg line**
verbatim `MemoryTable` (paren content, count 1). Chain: `MemoryPeim`
passes its local `MemoryTable` to `InitMmu`, which forwards it as
arg 1 to `ArmConfigureMmu` at :36 (ARMMMU1/ARMPLATMMU1).

## §2 Enclosing context (Task 2)

Grand-caller `MemoryPeim` signature, same file
`Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c:58-64`
verbatim (span: signature :58-64, body open `{` :64, close `}` :215;
prior-audit span :60-215 = name line to close, MATCH):

```c
58: EFI_STATUS
59: EFIAPI
60: MemoryPeim (
61:   IN EFI_PHYSICAL_ADDRESS  UefiMemoryBase,
62:   IN UINT64                UefiMemorySize
63:   )
64: {
```

While-loop lines re-quoted live (both **MATCH** ARMPLATMMU1 §2):

```c
106:   while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {
142:     while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {
```

Both loops precede `:207` inside `MemoryPeim` (not inside `InitMmu`
:24-40, which has no loop — ARMPLATMMU1 §2).

## §3 EOF confirm (Task 3)

Last line verbatim `:215: }`. Total line count **215** (live
`splitlines()`, arithmetic `215 - 195 + 1 = 21` segment lines:
15 nonblank + 6 blank). Bytes 7325, sha MATCH above. InitMmu call
arg lines in segment: 1 (`:207`, arg `MemoryTable` — §1).

## §4 Gaps

- DSC binding / build-map proof not traced (no-builds cap).
- Runtime behaviour of `InitMmu` error path (:37-39, ARMPLATMMU1)
  and HOB loops :106/:142 read statically only; not executed.

## Harness

`scripts/test-initmmucall1.py` (stdlib, read-only): sha/bytes spot,
segment :195-215 verbatim incl blanks (15 nonblank/6 blank), :207
MATCH + call count/arg count, `MemoryPeim` sig :58-64/open/close,
while :106/:142 verbatim, EOF :215 + total 215, audit tokens,
prior-audit tokens (ARMPLATMMU1/ARMMMU1). `--seed`: scratch copy
`tmp/phase-initmmucall1/seed-MemoryInitPeiLib.c`,
`InitMmu (MemoryTable);` → `InitMmuX (MemoryTable);` at :207, must
FAIL rc1 (seed + scratch deleted in-run).

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-initmmucall1.py` | PASS rc0 (pre-cleanup) | `logs/phase-initmmucall1-harness.log` |
| `nice -n 10 python3 scripts/test-initmmucall1.py --seed` | FAIL as required rc1 | `logs/phase-initmmucall1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-initmmucall1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-initmmucall1-seed-postcleanup.log` |

Cleanup: `tmp/phase-initmmucall1/` deleted entirely, verified absent
(`logs/phase-initmmucall1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-initmmucall1.py`,
`logs/phase-initmmucall1-*.log`.

## Verdict

`INITMMUCALL-SEGMENT-NAMED` — `MemoryInitPeiLib.c:195-215` FULL
quote (§1), `:207 InitMmu (MemoryTable);` MATCH (1 call, 1 arg),
`MemoryPeim` sig :58-64 span to :215, while :106/:142 MATCH, EOF
:215 `}` total 215 lines, sha `dc5e6ff9…af2` MATCH; gaps §4.
