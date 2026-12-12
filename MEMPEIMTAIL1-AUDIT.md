# MEMPEIMTAIL1 audit — MemoryPeim loop-tail segment (:133-:158)

Lane MEMPEIMTAIL1 (LIGHT, read-only). Python stdlib read only,
`nice -n 10`, ≤30 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-mempeimtail1/` (seed copy there during seeded
run, deleted at end, verified absent). Logs
`logs/phase-mempeimtail1-*.log`. Tree read-only; sha256 spot in
every harness log.

**VERDICT: `MEMPEIMTAIL-SEGMENT-NAMED`** — live segment
`MemoryInitPei.c:133-158` **MATCH** HOBADD1 tokens: MMU-table fill
:136-:139, `Index++` :142, loop close :143, `ArmConfigureMmu` :146,
`BuildMemoryTypeInformationHob` :154 gated :153, `return EFI_SUCCESS;`
:157, function close `}` :158 = file EOF (158 lines).
`HobOnlyNoCacheSetting` condition :131 + `continue;` :132 sit just
**before** segment start (:133 `}` closes that `if`); x0 of that
token / `continue` inside :133-:158. `AddHob` :128 runs before the
:131-:132 branch, so branch skips only :136-:142 fill, not HOB.

File identity (live spot, from MEMPEIMHEAD1/HOBADD1 audits):

| Scope | Path | Bytes | Lines | sha256 |
|---|---|---|---|---|
| tail | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` | 4891 | 158 | `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb` |

sha spot: **MATCH** `dced274a…` prior claim.

## Read-first sources (quoted)

- `MEMPEIMHEAD1-AUDIT.md`: head :102-:135 verbatim incl. :131
  `if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {`,
  :132 `continue;`, :133 `}`, :135 `// Save Attributes`;
  sha `dced274a…`, 158 lines, def :102-158.
- `HOBADD1-AUDIT.md`: loop :126-143 quoted :136 `PhysicalBase`,
  :138 `Length`, :142 `Index++`, :143 `}`; :146 `ArmConfigureMmu`,
  :153-154 `FeaturePcdGet` → `BuildMemoryTypeInformationHob`,
  :157 `return EFI_SUCCESS;`, def ends :158; `AddHob` :128 before
  :131 continue.

## §1 Task 1 — tail segment live :133-:158 (MATCH, no drift)

Live read (26 lines verbatim, harness-pinned; nonblank quoted FULL):

```c
133:     }
134:
135:     // Save Attributes
136:     MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;
137:     MemoryTable[Index].VirtualBase  = MemoryDescriptor[i].Address;
138:     MemoryTable[Index].Length       = MemoryDescriptor[i].Length;
139:     MemoryTable[Index].Attributes   = MemoryDescriptor[i].ArmAttributes;
140:
141:     // Increase Memory Table Index
142:     Index++;
143:   }
144:
145:   // Configure MMU
146:   Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);
147:   if (EFI_ERROR (Status)) {
148:     DEBUG ((EFI_D_ERROR, "Failed to Configure MMU! Status = %r\n", Status));
149:     return Status;
150:   }
151:
152:   // Build Memory Type Info HOB
153:   if (FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)) {
154:     BuildMemoryTypeInformationHob ();
155:   }
156:
157:   return EFI_SUCCESS;
158: }
```

| Item | Live | Prior HOBADD1 | Match? |
|---|---|---|---|
| :133 | `    }` (closes :131 `if`) | MEMPEIMHEAD1 :133 | yes |
| :136-:139 | `PhysicalBase`/`VirtualBase`/`Length`/`Attributes` fill | HOBADD1 :136/:138 quoted | yes |
| :142-:143 | `Index++;` / `  }` loop close | HOBADD1 :142/:143 | yes |
| :146 | `Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);` | HOBADD1 :146 | yes |
| :147-:150 | `if (EFI_ERROR (Status)) {` … `return Status;` … `}` | — (new tail read) | — |
| :153-:155 | `if (FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)) {` / `BuildMemoryTypeInformationHob ();` / `}` | HOBADD1 :153-154 | yes |
| :157-:158 | `return EFI_SUCCESS;` / `}` | HOBADD1 :157-158, def ends :158 | yes |

## §2 Task 2 — cache branch (`HobOnlyNoCacheSetting`)

Condition line quoted (boundary context, just before segment):

```c
131:     if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {
132:       continue;
133:     }
```

- Inside :133-:158: `HobOnlyNoCacheSetting` x0, `continue` x0
  (harness-asserted actuals).
- Semantics from lines: :128 `AddHob (MemoryDescriptor[i]);` precedes
  :131 condition, so `continue` at :132 is **taken** only when
  `HobOption == HobOnlyNoCacheSetting`, and when taken skips the
  :136-:142 MMU-table fill + `Index++` for that region (next loop
  iteration); HOB already built at :128 regardless. When not taken,
  fall-through fills :136-:139 then :142.
- No other cache-class token in segment.

## §3 Task 3 — function end + EOF

```c
156:
157:   return EFI_SUCCESS;
158: }
```

Last 3 lines verbatim: :156 `` (blank), :157 `return EFI_SUCCESS;`,
:158 `}`. File EOF line count = 158 (harness actual `len(lines)==158`),
4891 bytes — arithmetic matches :158 def-end claim exactly; no lines
after function close.

## Gaps

- `ArmConfigureMmu` / `BuildMemoryTypeInformationHob` bodies not
  re-read (HOBADD1 scope); no runtime proof (no-builds cap).
- `HobOption` enum definition / other values not expanded here.

## Harness

`scripts/test-mempeimtail1.py` (stdlib, read-only): live re-read
sha pin (4891 B, 158 lines), :133-:158 verbatim (26), :136-:139 fill,
:142/:143/:146/:147-:149/:153/:154/:157/:158, last-3 :156-:158,
EOF 158, cache token/continue x0 in segment + :131/:132/:128 order,
prior-audit tokens (MEMPEIMHEAD1/HOBADD1), verdict token.
`--seed`: scratch copy `tmp/phase-mempeimtail1/seed-MemoryInitPei.c`,
`Index++;` → `IndexX++;` flip at :142, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-mempeimtail1.py` | PASS rc0 (pre-cleanup) | `logs/phase-mempeimtail1-harness.log` |
| `nice -n 10 python3 scripts/test-mempeimtail1.py --seed` | FAIL as required rc1 | `logs/phase-mempeimtail1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-mempeimtail1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-mempeimtail1-seed-postcleanup.log` |

Cleanup: `tmp/phase-mempeimtail1/` deleted entirely, verified absent
(`logs/phase-mempeimtail1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-mempeimtail1.py`,
`logs/phase-mempeimtail1-*.log`.

## Verdict

`MEMPEIMTAIL-SEGMENT-NAMED` — :133-:158 MATCH HOBADD1/MEMPEIMHEAD1;
cache branch :131 `HobOnlyNoCacheSetting` → :132 `continue` before
segment (x0 in segment, `AddHob` :128 precedes it); EOF 158 lines,
:157 `return EFI_SUCCESS;`, :158 `}`; gaps above.
