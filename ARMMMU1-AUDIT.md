# ARMMMU1 audit — ArmConfigureMmu definition + callers census

Lane ARMMMU1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-armmmu1/` (seed copy there during seeded run,
deleted at end, verified absent). Logs `logs/phase-armmmu1-*.log`.
Trees read-only; sha256 spot in every harness log.

**VERDICT: `ARMMMU-DEF-NAMED`** — definition live
`Mu_Basecore/UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c:712-906`
(name :714, closing `}` :906); prototype
`Mu_Basecore/UefiCpuPkg/Include/Library/ArmMmuLib.h:15-21`.
Callers x2 scoped: Silicium `MemoryInitPei.c:146` **MATCH**
MEMPEIMTAIL1 (drift headline: no drift, sha `dced274a…` MATCH) +
Mu `ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c:36`.
First-15 def lines (:714-:728): `GetHobList`/`BuildStackHob`/`Hob` x0
each (whole def :712-:906 also x0; first HOB-class token in file is
outside def, `GetFirstGuidHob` in `ArmMmuBaseLibConstructor` :938).

| Role | Path:lines | Span |
|---|---|---|
| Definition | `UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c:712-906` | `EFI_STATUS`/`EFIAPI` :712-713, name :714, `}` :906 |
| Prototype | `UefiCpuPkg/Include/Library/ArmMmuLib.h:15-21` | `EFI_STATUS`/`EFIAPI` :15-16, name :17, `);` :21 |
| Caller (Silicium) | `SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:146` | in `MemoryPeim` :102-158, after loop :126-143 |
| Caller (Mu) | `ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c:36` | in `InitMmu` :24-40, called :207 |

Live files (sha256):

| File | Bytes | Lines | sha256 |
|---|---|---|---|
| `SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` | 4891 | 158 | `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb` |
| `Mu_Basecore/UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c` | 33384 | 1074 | `bf3be06245f00c6d1b24b94eb0068f607387780966297070836799fea2aa3521` |
| `Mu_Basecore/UefiCpuPkg/Include/Library/ArmMmuLib.h` | 5029 | 135 | `4571fbc4375caa5e753a2921d84eab6b28165813d6bb2247be7ca5fb8c009adb` |
| `Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c` | 7325 | 215 | `dc5e6ff9d3ae922d1e3b26daee38a4bbab7065754de791232090f13a4ed97af2` |

Roots under `/home/signalss/a71/uefi/` (Mu = `Mu_Basecore/`).

## Read-first sources (quoted)

- `MEMPEIMTAIL1-AUDIT.md`: :145 `// Configure MMU`, :146
  `Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);`,
  segment :133-158, file 4891 B / 158 lines, sha `dced274a…`.
- `HOBADD1-AUDIT.md`: `MemoryPeim` def `MemoryInitPei.c:102-158`,
  loop :126-143 (`AddHob` :128 before :131 `continue`), :146
  `ArmConfigureMmu` after loop, `BuildMemoryTypeInformationHob` :154.

## §1 Scoped grep + definition (Task 1)

Scopes scanned (stdlib walk, exts `.c/.h/.s/.S/.inf/.dec/.dsc/.uni`,
skip `.git`/`Build`; ArmPkg nestled inside Mu_Basecore, so Mu counts
include ArmPkg files — ArmPkg hits x0, no double-count of hits):

| Scope | Root | Files scanned | `ArmConfigureMmu` hits |
|---|---|---|---|
| ArmPkg | `Mu_Basecore/ArmPkg` | 183 | 0 |
| SiliciumPkg | `Silicon/Silicium/SiliciumPkg` | 96 | 1 |
| Mu trees (Mu_Basecore) | `Mu_Basecore` | 6955 | 5 |

Distinct hits across union = 6 (Mu 5 + Silicium 1, ArmPkg subset x0):
1 definition name, 1 prototype, 2 callers, 2 DEBUG strings in def.
Whole-`uefi/` `.c/.h` census (extra check, excl. `Build`/`.git`):
same 6 hits, no seventh site.

Definition signature verbatim (def :712-:719; note header :20 has
two spaces before `OPTIONAL`, def :717 has one — quoted as-is):

```c
712: EFI_STATUS
713: EFIAPI
714: ArmConfigureMmu (
715:   IN  ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable,
716:   OUT VOID                          **TranslationTableBase OPTIONAL,
717:   OUT UINTN                         *TranslationTableSize OPTIONAL
718:   )
719: {
```

Prototype `ArmMmuLib.h:15-21`:

```c
15: EFI_STATUS
16: EFIAPI
17: ArmConfigureMmu (
18:   IN  ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable,
19:   OUT VOID                          **TranslationTableBase OPTIONAL,
20:   OUT UINTN                         *TranslationTableSize  OPTIONAL
21:   );
```

Link evidence (static, no build map): Silicium caller includes
`<Library/ArmMmuLib.h>` `MemoryInitPei.c:8`, its `.inf:28` lists
`ArmMmuLib`; both `ArmMmuPeiLib.inf:16,21` (`ArmMmuLib|PEIM`) and
`ArmMmuBaseLib.inf:16,21` (`ArmMmuLib`) source
`AArch64/ArmMmuLibCore.c`. Which instance the a71 DSC binds is gap §4.

## §2 Callers (Task 2) — 2 sites, ≤8 quoted

Drift headline: **MATCH** — live `MemoryInitPei.c:146` byte-identical
to MEMPEIMTAIL1 :146, sha `dced274a…` MATCH, segment :133-158 intact.

| # | Site | Class | Line verbatim |
|---|---|---|---|
| 1 | `SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:146` | direct, in `MemoryPeim` after loop; checked `:147-150` | `  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);` |
| 2 | `Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c:36` | direct, in `STATIC InitMmu` :24-40 (wrapper; `InitMmu (MemoryTable);` :207 from its `MemoryPeim`) | `  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);` |

Non-caller hits accounted (x4): prototype `ArmMmuLib.h:17`; definition
name `ArmMmuLibCore.c:714`; DEBUG strings
`"ArmConfigureMmu: The MaxAddress 0x%lX is not supported by this MMU configuration.\n"`
at `ArmMmuLibCore.c:781` and `:809` (inside def, dual/single-regime
branches). No other caller class in scopes (ArmPkg x0 — note caller
#2 is `ArmPlatformPkg`, not `ArmPkg`).

## §3 First-body tokens (Task 3)

Definition first 15 lines from name line (:714-:728) verbatim:

```c
714: ArmConfigureMmu (
715:   IN  ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable,
716:   OUT VOID                          **TranslationTableBase OPTIONAL,
717:   OUT UINTN                         *TranslationTableSize OPTIONAL
718:   )
719: {
720:   VOID        *TranslationTable;
721:   UINTN       MaxAddressBits;
722:   UINT64      MaxAddress;
723:   UINTN       T0SZ;
724:   UINTN       RootTableEntryCount;
725:   UINT64      TCR;
726:   EFI_STATUS  Status;
727:
728:   ASSERT (ArmReadCurrentEL () < AARCH64_EL3);
```

HOB-list consume tokens in :714-:728: `GetHobList` x0, `BuildStackHob`
x0, `Hob` x0 (harness-asserted actuals). Whole def :712-:906 also
`GetHobList` x0 / `BuildStackHob` x0 / `Hob` x0 — def consumes only
its `MemoryTable` argument (:715), allocates translation table via
`AllocatePages (1)` :834 (x1 in def, x0 in first-15), fills via
`FillTranslationTable` loop :860-867. So no HOB-list consumption at
MMU-configure entry; HOBs for these regions were already built by
caller loop (`AddHob` :128, HOBADD1) before :146.

Def end verbatim: :901 `return EFI_SUCCESS;`, :903
`FreeTranslationTable:`, :905 `return Status;`, :906 `}`.

## §4 Gaps

- DSC binding (ArmMmuPeiLib vs ArmMmuBaseLib instance for a71) and
  build-map/binary proof not traced (no-builds cap); both INFs source
  same `ArmMmuLibCore.c:712-906`, so def identity unaffected.
- AArch32/other-arch `ArmConfigureMmu` variant: x0 in scoped
  `.c/.h` census; only `AArch64/ArmMmuLibCore.c` in either INF
  `[Sources.AARCH64]`. Not searched outside requested scopes.
- Runtime behaviour (EL3 `EFI_UNSUPPORTED` :729-731, page-table fill)
  read statically only; no execution proof.

## Harness

`scripts/test-armmmu1.py` (stdlib, read-only): sha pins (4 files),
scoped re-grep counts + exact hit sites (ArmPkg 183/0, SiliciumPkg
96/1@`MemoryInitPei.c:146`, Mu_Basecore 6955/5), def signature
:712-:719 + first15 :714-:728 verbatim, params :715-:717, proto
:15-:21, def end :901/:903/:905/:906, caller :146 verbatim MATCH +
ArmPlatform :36/InitMmu :24-28/:207, include/inf tokens, first15 +
whole-def `GetHobList`/`BuildStackHob`/`Hob` x0, prior-audit tokens,
verdict token. `--seed`: scratch copy
`tmp/phase-armmmu1/seed-MemoryInitPei.c`, `ArmConfigureMmu (` →
`ArmConfigureMmuX (` at :146, must FAIL rc1 (seed file removed in-run).

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-armmmu1.py` | PASS rc0 (pre-cleanup) | `logs/phase-armmmu1-harness.log` |
| `nice -n 10 python3 scripts/test-armmmu1.py --seed` | FAIL as required rc1 | `logs/phase-armmmu1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-armmmu1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-armmmu1-seed-postcleanup.log` |

Cleanup: `tmp/phase-armmmu1/` deleted entirely, verified absent
(`logs/phase-armmmu1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-armmmu1.py`,
`logs/phase-armmmu1-*.log`.

## Verdict

`ARMMMU-DEF-NAMED` — def `ArmMmuLibCore.c:712-906` (name :714,
params `*MemoryTable`/`**TranslationTableBase`/`*TranslationTableSize`),
proto `ArmMmuLib.h:15-21`; callers x2 (`MemoryInitPei.c:146` MATCH
no-drift + `MemoryInitPeiLib.c:36` via `InitMmu`); first-15
`GetHobList`/`BuildStackHob`/`Hob` x0; gaps §4.
