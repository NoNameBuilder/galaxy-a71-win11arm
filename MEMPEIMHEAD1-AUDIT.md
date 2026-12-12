# MEMPEIMHEAD1 audit — MemoryPeim head segment (:102-:135)

Lane MEMPEIMHEAD1 (LIGHT, read-only). Python stdlib read only,
`nice -n 10`, ≤30 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-mempeimhead1/` (seed copy there during seeded
run, deleted at end, verified absent). Logs
`logs/phase-mempeimhead1-*.log`. Tree read-only; sha256 spot in
every harness log.

**VERDICT: `MEMPEIMHEAD-SEGMENT-NAMED`** — live segment
`MemoryInitPei.c:102-135` **MATCH** all priors: signature
:102-106, first body :108-114, sole caller `GetMemoryMap` :120
(GETMEMMAP1), `ValidateMemoryMap` :123 (VALIDMAP1), loop :126
`AddHob` :128 (HOBADD1). Order 120<123<126<128 (+3/+3/+2).
Params dead: `UefiMemoryBase`/`UefiMemorySize` x1 each (decl only).

File identity (live spot, from GETMEMMAP1 audit):

| Scope | Path | Bytes | Lines | sha256 |
|---|---|---|---|---|
| caller | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` | 4891 | 158 | `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb` |

## Read-first sources (quoted)

- `GETMEMMAP1-AUDIT.md`: sole scoped caller `MemoryInitPei.c:120`
  in `MemoryPeim`, loop :126, def :102-158; caller lines quoted
  :120 `GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);`,
  :123 `ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);`,
  :126 `for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {`.
- `HOBADD1-AUDIT.md`: loop :126-132 quoted :126 guard, :128
  `AddHob (MemoryDescriptor[i]);`, :131 `HobOption` check, :132
  `continue;`; `MemoryPeim` :102-158, `ValidateMemoryMap` :123.
- `VALIDMAP1-AUDIT.md` (Task 3 cross-check): sole call :123
  `ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);`,
  order `120 < 123 < 126 < 128`.

## §1 Task 1 — head segment live :102-:135 (MATCH, no drift)

Live read (34 lines verbatim, harness-pinned):

```c
102: EFI_STATUS
103: EFIAPI
104: MemoryPeim (
105:   IN EFI_PHYSICAL_ADDRESS UefiMemoryBase,
106:   IN UINT64               UefiMemorySize)
107: {
108:   EFI_STATUS                    Status                                              = EFI_SUCCESS;
109:   ARM_MEMORY_REGION_DESCRIPTOR  MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT] = {0};
110:   EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor                                    = NULL;
111:   VOID                         *TranslationTableBase                                = NULL;
112:   UINTN                         TranslationTableSize                                = 0;
113:   UINT8                         MemoryDescriptorCount                               = 0;
114:   UINTN                         Index                                               = 0;
115:
116:   // Show Entry Message
117:   DEBUG ((EFI_D_WARN, "MMU In\r"));
118:
119:   // Get Memory Map
120:   GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);
121:
122:   // Validate Memory Map
123:   ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);
124:
125:   // Go thru each Memory Region
126:   for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {
127:     // Add HOB
128:     AddHob (MemoryDescriptor[i]);
129:
130:     // Verify Memory Region HOB Option
131:     if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {
132:       continue;
133:     }
134:
135:     // Save Attributes
```

| Item | Live | Prior | Match? |
|---|---|---|---|
| signature :102-104 | `EFI_STATUS` / `EFIAPI` / `MemoryPeim (` | GETMEMMAP1/HOBADD1 def :102-158 | yes |
| param :105 | `IN EFI_PHYSICAL_ADDRESS UefiMemoryBase,` | HOBADD1 dead-param :105 | yes |
| param :106 | `IN UINT64               UefiMemorySize)` | HOBADD1 dead-param :106 | yes |
| open :107 | `{` | — | — |
| first body :108-:114 | `Status = EFI_SUCCESS;` … `Index = 0;` | GETMEMMAP1 :110/:113 | yes |
| caller :120 | `GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);` | GETMEMMAP1 :120 verbatim | **yes** |
| loop :126/:128 | guard / `AddHob (MemoryDescriptor[i]);` | HOBADD1 :126-132 | yes |

Dead params: `UefiMemoryBase` x1, `UefiMemorySize` x1 in whole
file (decl lines only; harness-asserted).

## §2 Task 2 — count/pointer flow (:120 ±8 = :112-:128)

| Var | Decl | Out-param :120 | Validate :123 | Loop :126/:128 |
|---|---|---|---|---|
| `MemoryDescriptorCount` (UINT8) | :113 `= 0;` | `&MemoryDescriptorCount` | `MemoryDescriptorCount` (bare) | :126 `i < MemoryDescriptorCount` |
| `MemoryDescriptor` (ptr) | :110 `= NULL;` | `&MemoryDescriptor` | `MemoryDescriptor` (bare) | :128 `MemoryDescriptor[i]` |

Count-variable lines in :112-:128 (harness actual): [113, 120, 123, 126].
Pointer-variable lines (excl. count substring) in :112-:128: [120, 123, 128];
decl at :110 (just outside ±8 window, quoted §1).
Flow: both outs filled at :120 → count guards loop :126, pointer
indexed :128/:131/:136.

## §3 Task 3 — Validate order (MATCH VALIDMAP1 :123)

```c
119:   // Get Memory Map
120:   GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);
121:
122:   // Validate Memory Map
123:   ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);
124:
125:   // Go thru each Memory Region
126:   for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {
```

Line arithmetic: 120<123<126<128; 123−120=3, 126−123=3, 128−126=2.
Order `GetMemoryMap → ValidateMemoryMap → loop → AddHob` confirmed
live; VALIDMAP1 :123 sole-call quote **MATCH**, no headline drift.

## Gaps

- Segment beyond :135 (:136-:158 MMU/HOB tail) and `ValidateMemoryMap`
  body not re-read here (HOBADD1/VALIDMAP1 scope); no runtime proof.
- Caller of `MemoryPeim` (Sec) not re-traced (GETMEMMAP1 §2/HOBADD1).

## Harness

`scripts/test-mempeimhead1.py` (stdlib, read-only): live re-read
sha pin (4891 B, 158 lines), :102-:135 verbatim (34), signature
:105/:106 + dead x1 each, first body :108/:109, :110/:113 decls,
:120/:123/:126/:128 verbatim, vicinity token lines [113,120,123,126]
+ [120,123,128], order arithmetic + actual line finds, prior-audit
tokens (GETMEMMAP1/HOBADD1/VALIDMAP1), verdict token. `--seed`:
scratch copy `tmp/phase-mempeimhead1/seed-MemoryInitPei.c`,
`&MemoryDescriptorCount);` → `&MemoryDescriptorCountX);` flip at
:120, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-mempeimhead1.py` | PASS rc0 (pre-cleanup) | `logs/phase-mempeimhead1-harness.log` |
| `nice -n 10 python3 scripts/test-mempeimhead1.py --seed` | FAIL as required rc1 | `logs/phase-mempeimhead1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-mempeimhead1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-mempeimhead1-seed-postcleanup.log` |

Cleanup: `tmp/phase-mempeimhead1/` deleted entirely, verified absent
(`logs/phase-mempeimhead1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-mempeimhead1.py`,
`logs/phase-mempeimhead1-*.log`.

## Verdict

`MEMPEIMHEAD-SEGMENT-NAMED` — :102-:135 MATCH GETMEMMAP1 caller
:120, VALIDMAP1 :123, HOBADD1 loop :126-132; signature params
:105/:106 dead; count `MemoryDescriptorCount` :113→:120→:123→:126,
pointer `MemoryDescriptor` :110→:120→:123→:128; gaps above.
