# SECDEF1 audit — SecEntry definition site + head read

Lane SECDEF1 (LIGHT, read-only). Python stdlib read/grep only,
`nice -n 10`, ≤45 s. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-secdef1/` (seed copy during seeded run,
deleted at end, verified absent). Logs `logs/phase-secdef1-*.log`.
Trees read-only; hash spots stable in harness.

**VERDICT: `SECDEF1-DEF-NAMED`** — definition
`SiliciumPkg/Sec/Sec.c:158-184` (signature `:159 SecEntry (`), EOF-capped
head quoted full below (27/30 lines available); SecEntry's first calls
are cache/vector setup (`:164/:167/:170/:173/:174/:180`), **not**
`PlatformInitialize`/`SerialPortInitialize`/`PrintFirmwareVersion`
(×0 each in `:158-:184`) — those SECFB1-order tokens live in `SecMain`
`:100/:104/:110`, reached by `SecMain (EntryArg);` `:183` at SecEntry
tail. Prototype `Sec/Sec.h:12-15`.

Live files:

| File | size | lines | sha256 |
|---|---:|---:|---|
| `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` | 5158 B | 184 | `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |
| `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.h` | 555 B | 38 | `bf90240a4f575a404d41cad76ce659e784c505d3c162d82fe633fa0cc7c1a3ca` |
| `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S` | 1885 B | 73 | `1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39` |

Sec.c sha MATCH SECFB1 pin `9977edb1…8754`; ModuleEntryPoint.S sha
MATCH SECENTRYLD1/MAINSP1 `1cb5a130…e39`.

## Read first (quoted)

SECENTRYLD1-AUDIT.md (`SECENTRYLD-SEGMENT-NAMED`): live tail `:50-:73`;
`:63 ldr x1, =ASM_PFX (SecEntry)` + `:64 mov x0, x19` + `:70 blr x1`
MATCH MODENTRY1; scope basis `SiliciumPkg/Sec/` files walked ×7
(case-sensitive substring per line). MAINSP1 boundary `:62` comment →
`:63 ldr` MATCH same load.

SECFB1-AUDIT.md (`SECFB-SECC-NAMED`): SecMain execution order
`PlatformInitialize` (:100) → `SerialPortInitialize` (:104) →
`PrintFirmwareVersion` (:110) → `InitializeMemory` (:118); definition
order note: "`SecEntry` (:159, call `SecMain (EntryArg);` :183)".

## Task 1 — grep `SecEntry` (Sec scope + Include)

Method: case-sensitive substring per line, live re-grep in harness.

Sec scope `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/`:
files walked ×7, hit lines ×7, hit files ×3, occurrences ×8
(`ModuleEntryPoint.S:61` carries ×2 on one line).

| File (rel. SiliciumPkg) | Hit lines | Verbatim hits |
|---|---:|---|
| `Sec/AArch64/ModuleEntryPoint.S` | ×4 lines (`:18/:59/:61/:63`) | `:18 // clobber x0. SecEntry receives it as its first argument…`; `:59 // Set Jump Location. SecEntry takes…`; `:61 // and SecEntry then published the address of SecEntry itself…`; `:63 ldr   x1, =ASM_PFX (SecEntry)` |
| `Sec/Sec.c` | ×2 lines (`:139/:159`) | `:139 // after SecEntry invalidated the FD and stack cache ranges…`; `:159 SecEntry (` |
| `Sec/Sec.h` | ×1 line (`:13`) | `:13 SecEntry (` |
| `Sec/AArch64/ArchSec.c`, `Sec/AArch64/Exception.S`, `Sec/AArch64/Helper.S`, `Sec/Sec.inf` | ×0 each | — |

Include scope `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/`:
files walked ×25, hit lines ×0, hit files ×0 (no `SecEntry` token
anywhere under Include; prototype is the Sec-local `Sec.h`, Task 3).

**Definition site (unique non-comment, non-ASM-reference):**

| Site | Verbatim signature lines |
|---|---|
| `Sec/Sec.c:158-162` (signature, 5 lines incl. `VOID`/`{`) | `:158 VOID` / `:159 SecEntry (` / `:160   IN UINT64  EntryArg` / `:161   )` / `:162 {` |

Full function span `:158-:184` = 27 lines (cap 40 stated, satisfied);
file ends `:184`, so Task 2 head is EOF-capped (see below). No other
C definition in Sec scope: `:139` is a comment mention, `Sec.h:13`
is the declaration (Task 3), ASM `:63` is the address load.

## Task 2 — head segment + first-call tokens

Definition first 30 lines requested; only 27 lines exist from `:158`
to EOF `:184`, quoted verbatim FULL (`:158-:184`, 27/27 available):

```
158: VOID
159: SecEntry (
160:   IN UINT64  EntryArg
161:   )
162: {
163:   // Disable Data Cache
164:   ArmDisableDataCache ();
165:
166:   // Invalidate Instruction Cache
167:   ArmInvalidateInstructionCache ();
168:
169:   // Enable Instruction Cache
170:   ArmEnableInstructionCache ();
171:
172:   // Invalidate Stack & UEFI FD D-Cache
173:   InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdCPUCoresStackBase), FixedPcdGet32 (PcdCPUCorePrimaryStackSize));
174:   InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdFdBaseAddress),     FixedPcdGet32 (PcdFdSize));
175:
176:   // Verify Exception Vector Table
177:   ASSERT (((UINTN)SecVectorTable & ARM_VECTOR_TABLE_ALIGNMENT) == 0);
178:
179:   // Enable new Exception Vector Table
180:   ArmWriteVBar ((UINTN)SecVectorTable);
181:
182:   // Enter Main SEC Function
183:   SecMain (EntryArg);
184: }
```

First-call token lines in SecEntry (≤6 quoted):

| Line | Verbatim | Class |
|---:|---|---|
| 164 | `  ArmDisableDataCache ();` | disable data cache |
| 167 | `  ArmInvalidateInstructionCache ();` | invalidate I-cache |
| 170 | `  ArmEnableInstructionCache ();` | enable I-cache |
| 173 | `  InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdCPUCoresStackBase), FixedPcdGet32 (PcdCPUCorePrimaryStackSize));` | invalidate stack D-cache |
| 174 | `  InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdFdBaseAddress),     FixedPcdGet32 (PcdFdSize));` | invalidate FD D-cache |
| 180 | `  ArmWriteVBar ((UINTN)SecVectorTable);` | install exception vectors |

MATCH vs SECFB1 (by delegation, headline preserved):

| SECFB1 token | In SecEntry `:158-:184` | In `SecMain` (same file) | Relation |
|---|---|---|---|
| `PlatformInitialize ();` | ×0 | `:100` ×1 | first call inside SecMain |
| `SerialPortInitialize ();` | ×0 | `:104` ×1 (`Status = SerialPortInitialize ();`) | after `:100` |
| `PrintFirmwareVersion ();` | ×0 | `:110` ×1 call (def `:40`) | after `:104` |
| `SecMain (EntryArg);` | `:183` ×1 | def `:93 SecMain (` | SecEntry tail delegates |

Order `:100 < :104 < :110` MATCH SECFB1 headline; SecEntry adds no
contrary call before delegation — its own head (`:164-:180`) is
cache/vector setup only, then `:183` enters SecMain. Boot-priority
read unchanged from SECFB1: none of the three tokens runs inside
SecEntry proper; all run only after SecEntry's cache/vector head via
the `:183` call.

## Task 3 — prototype + SecMain relation

Prototype (header):

```
12: VOID
13: SecEntry (
14:   IN UINT64  EntryArg
15:   );
```

Declaration block `Sec/Sec.h:12-15` verbatim: `:12 VOID`,
`:13 SecEntry (`, `:14   IN UINT64  EntryArg`, `:15   );`
(neighbour `:9 VOID` / `:10 SecVectorTable ();` is a different decl).
Harness asserts `:12/:13/:14/:15` exact. `SecEntry` ×1 line in
Sec.h; Include ×0 (Task 1) — no other prototype.

SecMain relation — grep `SecMain` in definition file `Sec/Sec.c`:
hit lines ×2, occurrences ×2:

| Line | Verbatim | Role |
|---:|---|---|
| 93 | `SecMain (` | SecMain definition (signature head; `VOID` `:92`, `IN UINT64 EntryArg` `:94`) |
| 183 | `  SecMain (EntryArg);` | sole call, SecEntry tail |

So SecEntry (`:159`) → SecMain (`:183` call → `:93` def), arg is the
same `EntryArg` (`IN UINT64`, `:160`/`:94`) received in `x0` per
SECENTRYLD1/MAINSP1 (`:63 ldr x1, =ASM_PFX (SecEntry)`, `:64 mov x0, x19`,
`:70 blr x1`). No other SecMain call site in Sec.c.

## Harness

`scripts/test-secdef1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-grep asserts size/lines/sha pins (×3 files, stable after run), Sec
scope counts (7 files / 7 hit lines / 3 hit files / 8 occurrences),
Include counts (25 files / 0 hits), definition signature `:158-:162`
exact + span `:158-:184` 27 lines to EOF, FULL head `:158-:184`
verbatim, first-call lines `:164/:167/:170/:173/:174/:180` exact,
SECFB1 tokens ×0 in SecEntry span + `:100/:104/:110` order in SecMain,
prototype `Sec.h:12/:13/:14/:15`, SecMain-in-Sec.c ×2 lines (`:93/:183`),
ASM `:63 ldr` / `:64 mov` / `:70 blr`, SECENTRYLD1/SECFB1 quoted tokens,
verdict token. `--seed`: Sec.c copied to
`tmp/phase-secdef1/seed-Sec.c`, `SecEntry (`→`SecEntr9 (` flip at
`:159`, checks against seed copy must FAIL rc1; seed deleted in-run.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-secdef1.py` | PASS rc0 fails=0 | `logs/phase-secdef1-harness.log` |
| `python3 scripts/test-secdef1.py --seed` | FAIL as required rc1 | `logs/phase-secdef1-seed.log` |
| cleanup verify absent | `tmp/phase-secdef1/` absent | `logs/phase-secdef1-cleanup.log` |
| post-cleanup rerun | PASS rc0 fails=0 | `logs/phase-secdef1-final.log` |

Cleanup: `tmp/phase-secdef1/` deleted entirely, verified absent
before final run. Deliverables ONLY: this audit,
`scripts/test-secdef1.py`, `logs/phase-secdef1-*.log`.

## Verdict

`SECDEF1-DEF-NAMED` — `SecEntry` defined once at `Sec/Sec.c:158-184`
(signature `:159 SecEntry (IN UINT64 EntryArg)`, span 27 lines ≤40 cap,
head EOF-capped 27/30); first calls are cache/vector setup
`:164/:167/:170/:173/:174/:180`; SECFB1 tokens
`PlatformInitialize`/`SerialPortInitialize`/`PrintFirmwareVersion`
×0 in SecEntry, ×1 order `:100/:104/:110` in SecMain reached via
`SecMain (EntryArg);` `:183` — MATCH by delegation; prototype
`Sec/Sec.h:12-15` (Include ×0/25 files); SecMain in def file ×2 lines
(`:93` def, `:183` call); Sec scope 7 files / 7 hit lines / 3 files.
No gaps.
