# WEBQAZ2 audit — qaz6750 MemoryInitPeiLib.c listed-unfetched (fetch 1/3)

Lane WEBQAZ2. Caps respected: webfetch raw text only (1 fetch, cap 3);
no emulation/QEMU, no builds, no git clone/ops, no binaries.
Scratch only `tmp/phase-webqaz2/` (harness seed + fetch copy,
self-removed and verified absent at lane end). Harness
`scripts/test-webqaz2.py`; logs `logs/phase-webqaz2-*.log`.
Deliverables only: this audit, `scripts/test-webqaz2.py`,
`logs/phase-webqaz2-*.log`.

## Verdict (answer first)

**NO-NEW-LEAD** — token `WEBQAZ2-VERDICT-NO-NEW-LEAD`.

1-line reason: fetched `MemoryInitPeiLib.c` (1 fetch, complete)
contains no `Heap` / `DXE Heap` descriptor and no `0x` base at all
(it delegates the map to `ArmPlatformGetVirtualMemoryMap`), so no
heap-region line exists to compare against the A71 pristine
`0x97700000+0x04500000` Conv token — scoped to the fetched file.

## 0. Prior-record context (read, not re-derived)

- `WEBQAZ-AUDIT.md` fetch 5 (line 49): tree page
  `https://github.com/qaz6750/edk2-sm7150/tree/main/sm7150Pkg/Library/MemoryInitPeiLib`
  — "`MemoryInitPeiLib.c` listed but **not fetched (cap exhausted)**".
- `WEBQAZ-AUDIT.md` §3 fetch 5 (lines 136–140): the
  `sm7150Pkg/Library/MemoryInitPeiLib` directory lists 2 entries:
  `MemoryInitPeiLib.c`, `PeiMemoryAllocationLib.inf`.
- `WEBQAZ-AUDIT.md` §3 (lines 142–144): "`MemoryInitPeiLib.c` is
  therefore a listed-but-unfetched candidate for a future lane".
- Exact listed path reconstructed verbatim from those fetch-5 tree
  sections: `sm7150Pkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.c`
  — the only candidate path listed; no second candidate path is
  listed in `WEBQAZ-AUDIT.md` (no alternate-path hunt applies).
- `WEBQAZ-AUDIT.md` §6 verdict `WEBQAZ-VERDICT-NO-NEW-LEAD`
  (cap 5/5 there): no Windows claim in fetched pages, no device
  named, generic SM7150. This lane does not re-fetch those pages.
- A71 pristine heap token (per `WEBQAZ-AUDIT.md` §0/§5):
  `DXE Heap` `0x97700000+0x04500000`, 7th field `Conv`,
  single unsplit descriptor.

## 1. Fetch log (1/3, cap not exhausted)

| # | URL | Status/result |
|---|---|---|
| 1 | https://raw.githubusercontent.com/qaz6750/edk2-sm7150/main/sm7150Pkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.c | 200; complete file returned (see §2). Raw URL = `raw.githubusercontent.com/qaz6750/edk2-sm7150/main/` + exact listed path `sm7150Pkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.c` |

No 404, so no alternate-path try and no repo-tree fallback fetch
(step 3 condition — file 404ing both tries — did not occur).
Fetches used: 1 of ≤3.

## 2. Completeness (fetched file, scratch copy measured)

- Bytes received/as-counted: **2106 bytes**.
- Lines: **74 lines**; last line is `}` (closing brace of
  `MemoryPeim`), i.e. the file ends cleanly — not truncated.
- Analysis log: `logs/phase-webqaz2-fetch.log`.

## 3. Hit lines (verbatim, full lines) + count per token

| Token | Lines | Occurrences | Verbatim hit line(s) |
|---|---|---|---|
| `MemoryMap` | 1 | 1 | L61: `  ArmPlatformGetVirtualMemoryMap (&MemoryTable);` |
| `VirtualMemoryMap` | 1 | 1 | L61 (same line as above) |
| `Memory Map` (spaced) | 1 | 1 | L60: `  // Get Virtual Memory Map from the Platform Library` |
| `memory map` (spaced, lowercase) | 1 | 1 | L69: `        // Optional feature that helps prevent EFI memory map fragmentation.` |
| `DRAM` | 1 | 2 | L44: `  //      DRAM (even at the top of DRAM as it is the first permanent memory allocation)` |
| `REGION` (`ARM_MEMORY_REGION_DESCRIPTOR`) | 2 | 2 | L35: `  IN ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable` ; L58: `  ARM_MEMORY_REGION_DESCRIPTOR *MemoryTable;` |
| `MemoryTable` | 5 | 5 | L35, L45, L58, L61, L66 (L35/L58/L61 quoted above; L45: `  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);` ; L66: `  InitMmu (MemoryTable);`) |
| `Heap` | 0 | 0 | absent — no line |
| `DXE Heap` | 0 | 0 | absent — no line |
| `0x` (any hex literal) | 0 | 0 | absent — no line |
| `0x80000000` | 0 | 0 | absent — no line |
| `0x97700000` | 0 | 0 | absent — no line |
| `0x04500000` | 0 | 0 | absent — no line |
| `Windows` | 0 | 0 | absent — no line (scoped to this file) |
| `GCD` | 0 | 0 | absent — no line (scoped to this file) |
| `Conv` | 0 | 0 | absent — no line (scoped to this file) |

Context (not a heap descriptor): the only memory-map source in
this file is the platform-library delegation at L60–L61 quoted
above, plus the MMU use at L66 `  InitMmu (MemoryTable);`. No
numeric DRAM base, no region base/size literal, and no named
region appears anywhere in the 74 fetched lines.

## 4. Comparison vs A71 pristine heap `0x97700000+0x04500000` Conv

| Token | qaz6750 `MemoryInitPeiLib.c` (fetch 1) | A71 pristine (bounded recap) | Match/differ/absent |
|---|---|---|---|
| Fetched path | `sm7150Pkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.c` | — (listed-unfetched in `WEBQAZ-AUDIT.md` fetch 5) | exact listed path fetched, 200 |
| `DXE Heap` descriptor name/base/size/7th field | absent — `Heap` 0 lines, `DXE Heap` 0 lines, no heap-region line in fetch 1 | `DXE Heap` `0x97700000` `0x04500000` `Conv` unsplit | **absent** (no heap-region line to match/differ) |
| Heap tokens `0x97700000` / `0x04500000` | absent — 0 lines each; no `0x` literal at all in fetch 1 | `0x97700000+0x04500000` Conv | absent scoped |
| Any `0x80000000`-style base | absent — `0x` 0 lines in fetch 1 | numeric bases in A71 map (bounded recap) | absent scoped |
| Memmap source | delegation only: `ArmPlatformGetVirtualMemoryMap (&MemoryTable);` (L61) | A71 `MemoryMapLib.c` (bounded recap) | differ in form — delegation, no table contents in this file |

## 5. Verdict

**NO-NEW-LEAD** — token `WEBQAZ2-VERDICT-NO-NEW-LEAD`.

Reason (1 line, scoped to the fetched file): the sole
listed-unfetched file `MemoryInitPeiLib.c` is a generic PEI
memory-init shim that obtains its map from
`ArmPlatformGetVirtualMemoryMap` and contains zero `Heap`,
zero `0x` bases and zero region descriptors with
base/size values, so it supplies no transferable heap/GCD lead
against the A71 pristine `0x97700000+0x04500000` Conv token.
The delegation target (`ArmPlatformGetVirtualMemoryMap`
provider) was not fetched this lane (outside the step-1/3
conditions); no repo-wide absence is claimed.

## 6. Harness

`scripts/test-webqaz2.py` (stdlib): asserts audit contains
verdict token `WEBQAZ2-VERDICT-NO-NEW-LEAD`, flipped-token
description `WEBQAZ2-VERDICT-NO-NEW-LEAK`, fetched-path token
`sm7150Pkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.c`, raw URL
`https://raw.githubusercontent.com/qaz6750/edk2-sm7150/main/sm7150Pkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.c`,
heap tokens `0x97700000` / `0x04500000`, verbatim hit line
`ArmPlatformGetVirtualMemoryMap (&MemoryTable);`, and
`tmp/phase-webqaz2/`. Seed: copy of this audit under
`tmp/phase-webqaz2/seed/` with first verdict token flipped to
`WEBQAZ2-VERDICT-NO-NEW-LEAK` must FAIL the verdict-token count
(normal run asserts this discriminator; `--seed-only` exits 1,
expected). Scratch self-removed; verified absent post-cleanup.
Logs: `logs/phase-webqaz2-fetch.log`,
`logs/phase-webqaz2-harness.log`,
`logs/phase-webqaz2-seed.log`,
`logs/phase-webqaz2-harness-postcleanup.log`,
`logs/phase-webqaz2-seed-postcleanup.log`.
