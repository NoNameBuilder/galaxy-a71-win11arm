# ARMPLATMMU1 audit — ArmPlatformPkg MemoryInitPeiLib ArmConfigureMmu caller

Lane ARMPLATMMU1 (LIGHT, read-only). Python stdlib read/grep only,
`nice -n 10`, ≤30 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-armplatmmu1/` (seed copy there during seeded
run, deleted in-run; dir removed at end, verified absent). Logs
`logs/phase-armplatmmu1-*.log`. Trees read-only; sha256 spot in logs.

**VERDICT: `ARMPLATMMU-CALLER-NAMED`** — second caller live
`Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c:36`
(segment :20-45 MATCH ARMMMU1, below) in `InitMmu` :24-40, no
for/while before the call in that function;
`InitMmu (MemoryTable);` :207 from `MemoryPeim` :60-215.
Arg compare vs Silicium `MemoryInitPei.c:146`: all 3 positions SAME,
full lines identical (method §3). Gaps §4.

Live files (sha256 spot):

| File | Bytes | Lines | sha256 |
|---|---|---|---|
| `Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c` | 7325 | 215 | `dc5e6ff9d3ae922d1e3b26daee38a4bbab7065754de791232090f13a4ed97af2` |
| `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` | 4891 | 158 | `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb` |

Roots under `/home/signalss/a71/uefi/` (Mu = `Mu_Basecore/`); task
shorthand `ArmPlatformPkg/MemoryInitPeiLib.c` resolves to the
`MemoryInitPei/MemoryInitPeiLib.c` path above (ARMMMU1 :34-36).

## Read-first sources (quoted)

- `ARMMMU1-AUDIT.md`: def
  `UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c:712-906`
  (name :714); caller #2 `ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c:36`
  in `STATIC InitMmu` :24-40, line
  `Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);`;
  caller #1 `MemoryInitPei.c:146` same tokens MATCH; sha
  `dc5e6ff9…` (this file) / `dced274a…` (Silicium).
- `HOBADD1-AUDIT.md`: Silicium `MemoryPeim` :102-158, descriptor loop
  :126-143 (`AddHob` :128) before `ArmConfigureMmu` :146 — contrast
  §2: Mu wrapper has no such in-function loop.

## §1 Segment :20-45 verbatim (Task 1)

**MATCH** ARMMMU1 :36 token. Every nonblank line :20-45 verbatim
(blanks at :23/:33/:41/:43/:45 omitted from quote, asserted by harness):

```c
20: BuildMemoryTypeInformationHob (
21:   VOID
22:   );
24: STATIC
25: VOID
26: InitMmu (
27:   IN ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable
28:   )
29: {
30:   VOID           *TranslationTableBase;
31:   UINTN          TranslationTableSize;
32:   RETURN_STATUS  Status;
34:   // Note: Because we called PeiServicesInstallPeiMemory() before to call InitMmu() the MMU Page Table resides in
35:   //      DRAM (even at the top of DRAM as it is the first permanent memory allocation)
36:   Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);
37:   if (EFI_ERROR (Status)) {
38:     DEBUG ((DEBUG_ERROR, "Error: Failed to enable MMU\n"));
39:   }
40: }
42: /*++
44: Routine Description:
```

## §2 Caller context (Task 2)

Enclosing function: `InitMmu`, span :24-40 (signature :24-29 quoted
in §1: `STATIC`/`VOID`/`InitMmu (`/`IN ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable`/`  )`;
open `{` :29, close `}` :40).

Preceding loop/guard lines in enclosing function (≤6): **none** —
`for (` x0 / `while (` x0 in :24-36 before the call, and x0 in whole
:24-40 (harness-asserted, token `for/while x0`). Call is the first
statement after locals :30-32 and comment :34-35. Only guard is
*after* the call :37-39 (`if (EFI_ERROR (Status))` → `DEBUG`,
no return — contrast Silicium :147-150 which returns `Status`).

Contrast HOBADD1: Silicium `MemoryPeim` loop inside same function
before :146:
`for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {` :126.

Distinct grand-caller context (not enclosing :36, for completeness,
≤6 lines): `MemoryPeim` :60-215 in same file calls the wrapper at
:207. Its two loops precede :207, not :36 directly:

```c
106:   while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {
142:     while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {
207:   InitMmu (MemoryTable);
```

## §3 Arg compare (Task 3)

Method: take text between outermost parens of each call line, split
on commas, strip whitespace per piece, compare positionwise (1-based).

Target `MemoryInitPeiLib.c:36`:
`  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);`
Silicium `MemoryInitPei.c:146` (ARMMMU1 quote):
`  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);`

| Pos | Target (:36) | Silicium (:146) | Token |
|---|---|---|---|
| 1 | `MemoryTable` | `MemoryTable` | SAME |
| 2 | `&TranslationTableBase` | `&TranslationTableBase` | SAME |
| 3 | `&TranslationTableSize` | `&TranslationTableSize` | SAME |

Full call lines identical verbatim. Note (declaration context, not
args): Mu locals :30-32 uninitialized in `InitMmu`; Silicium locals
`TranslationTableBase = NULL` / `TranslationTableSize = 0` at
`MemoryInitPei.c:111-112` in `MemoryPeim`.

## §4 Gaps

- DSC binding (which `MemoryInitPeiLib` instance the a71 build links)
  and build-map/binary proof not traced (no-builds cap).
- Runtime claim :34-35 (`PeiServicesInstallPeiMemory()` before
  `InitMmu()`, page table in DRAM) read statically only; not shown
  for the a71 caller chain here.
- Error path :37-39 logs only, continues with MMU state as returned;
  consequence not traced beyond this segment.

## Harness

`scripts/test-armplatmmu1.py` (stdlib, read-only): sha/bytes/lines
spots (both files), segment :20-45 verbatim incl blanks, :36 MATCH,
`InitMmu` sig :24-29 + open :29/close :40, `for/while x0` in
:24-36 and :24-40, guard :37-38, `MemoryPeim` :60/:106/:142/:207,
include :12, Silicium :146 + loop :126, arg-split compare all SAME,
prior-audit tokens (ARMMMU1/HOBADD1), verdict token, audit tokens.
`--seed`: scratch copy `tmp/phase-armplatmmu1/seed-MemoryInitPeiLib.c`,
`ArmConfigureMmu (` → `ArmConfigureMmuX (` at :36, must FAIL rc1
(seed + scratch deleted in-run).

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-armplatmmu1.py` | PASS rc0 (pre-cleanup) | `logs/phase-armplatmmu1-harness.log` |
| `nice -n 10 python3 scripts/test-armplatmmu1.py --seed` | FAIL as required rc1 | `logs/phase-armplatmmu1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-armplatmmu1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-armplatmmu1-seed-postcleanup.log` |

Cleanup: `tmp/phase-armplatmmu1/` deleted entirely, verified absent
(`logs/phase-armplatmmu1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-armplatmmu1.py`,
`logs/phase-armplatmmu1-*.log`.

## Verdict

`ARMPLATMMU-CALLER-NAMED` — `MemoryInitPeiLib.c:36` in `InitMmu`
:24-40 (segment :20-45 MATCH, `for/while x0` before call), args vs
`MemoryInitPei.c:146` all SAME / lines identical; gaps §4.
