# FD11BUILD2 audit — canonical-defaults rebuild (lane FD11BUILD2)

Host-only build, no device ops, no flash, no boot.img pack, no git ops.
Scratch only `tmp/phase-fd11build2/` (+ script-internal `tmp/phase-fd11`
tree), both deleted at end and verified absent. `tmp/stockxbl/` untouched.
Sources: `FD11DEFINT-AUDIT.md` (live script sha `f047066b…`),
`FD11IASL-AUDIT.md` (prior FD sha `5989059b…`, 3145728 B),
`acpi/FD11VENDOR-AUDIT.md`, `config/a71.env` (var names only, sourced;
values not copied into deliverables).

## Verdict

**BUILD rc0 with canonical defaults (no `MERGED8_DSDT`, no
`FD11_ALLOW_NO_HEAP2`). New FD sha differs from prior; decompressed
inner FV differs by only 8 bytes, all 97 module sizes/offsets, DSDT and
heap counts identical. NOT a flash-fix: heap2 patch present is
comment-only, GCD paradox open, device photo pending. Do not flash
from this lane's evidence alone.**

## Snapshot at start (`logs/phase-fd11build2-snapshot.log`, 2026-12-11T22:14:49+02:00)

| Item | State |
|---|---|
| `patches/memmap-heap2-fix.patch` | **present**, 1445 B, sha256 `490c5228…10777f` |
| `acpi/merged8/a71-merged8.dsl` | **present**, 161791 B, sha256 `4109e684…aba4d4` |
| `vendor/dwc3-host` | **5 files**: `Binaries/a71/QcomPkg/Drivers/XhciDxe/{XhciDxe.efi,XhciDxe.inf}`, `XhciPciEmulationDxe/{XhciPciEmulationDxe.efi,XhciPciEmulationDxe.inf,XhciPciEmulationDxe.depex}` |
| `scripts/fd-build-windows11.sh` | sha256 `f047066b…5695e` (== FD11DEFINT post-patch) |
| Prior `out/SILICIUM_UEFI-windows11.fd` | sha256 `5989059b…250da1`, 3145728 B (copied to scratch `old.fd` for compare, deleted at cleanup) |
| `config/a71.env` var names | `A71_CLANG_BIN`, `A71_STOCK_XBL`, `MU_EDK2_DIR`, `MU_SILICIUM_SRC` (names only) |

Heap2 patch content check: added lines in `MemoryMapLib.c` are `//`
comment lines only (GCD-AUDIT NEGATIVE note); no code line changed.

## Command / env-absent proof / rc

```bash
set -a; source config/a71.env; set +a
bash scripts/fd-build-windows11.sh > logs/phase-fd11build2-build.log 2>&1
```

(MERGED8_DSDT/MERGED7_DSDT/MERGED6_DSDT/FD11_ALLOW_NO_HEAP2 explicitly
unset in the invoking shell before sourcing config.)

| Item | Value |
|---|---|
| Env-absent proof | `logs/phase-fd11build2-envproof.log`: pre-build and post-source both `UNSET`, `env \| grep` finds none of the four vars |
| rc | **0** (`BUILD_RC=0 2026-12-11T22:15:49+02:00`, EDK2 `- Done -`, 34 s) |
| Build log | `logs/phase-fd11build2-build.log`, 1926351 B, sha256 `a9002408…80f` |
| Heap2 gate | `PATCH memmap-heap2-fix applied`; no `WARN heap2-gate` (patch present, no override) |
| DWC3 | `PATCH dwc3-host applied` |
| DSDT source | default merged8 per live script; `AML Output: …/tmp/phase-fd11/DSDT.aml - 16357 bytes` |

## Old vs new artifact (`logs/phase-fd11build2-compare.log`, `-fvparse.log`, `-innerdiff.log`)

| Item | Old (FD11IASL) | New (FD11BUILD2) |
|---|---|---|
| sha256 | `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` | `b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82` |
| Size | 3145728 B | 3145728 B |
| Identical? | — | **No** |
| Raw FD diff (`cmp -l`) | — | 1057976 differing bytes; first at byte 8414 (1-based) |
| Decompressed inner FV diff | — | **8 bytes only**, offsets 247560–247567, inside PcdDxe FFS (off 217440, size 91426) |
| Inner modules | 97 | 97, all GUID/name sizes + offsets identical |
| Compressed FV_IMAGE FFS | 1137523 B | 1137306 B (−217 B; LZMA cascade from the 8-byte inner diff) |

Functionally identical at FV/module level; raw bytes differ because
the LZMA stream diverges after the 8-byte inner difference.

## FV verification (independent parse, test-fd10fv patterns)

| Check | Result |
|---|---|
| Outer/inner `_FVH` | both intact |
| XhciDxe `B7F50E91-A759-412C-ADE4-DCD03E7F7C28` | **present**, UI `XhciDxe`, 98352 B |
| XhciPciEmulationDxe `BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1` | **present**, 41266 B |
| UiApp `462CAA21-…` | present, 136288 B |
| DisplayReEnablerDxe `BB137A47-…` | absent (GUID + UI string) |
| AcpiTables FFS | present, 20418 B |
| DSDT.aml in FV | **16357 B, sha256 `76b4f20f…68b` == merged8 expected** |
| Raw `DXE Heap\0` / `DXE Heap Upper` | **2 / 0** |
| FVMAIN free | 1776 B (FvLength 9232384; GenFv log agrees) |
| FVMAIN_COMPACT free | 1504608 B (52% full; GenFv log agrees; prior harness value 1504392, +216 from smaller compressed FV) |

## Harness / seed

`scripts/test-fd11build2.py` (stdlib): script canonical-default tokens,
live FV asserts above with embedded new sha/size/free constants,
build-log tokens (incl. heap2 applied, no WARN).

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fd11build2.py` | **PASS rc0** | `logs/phase-fd11build2-harness.log` |
| `--seed` (header byte 0x28 flip in tmp copy) | **FAIL rc1**, 2 asserts (sha + outer `_FVH` `b'\xa0FVH'`) | `logs/phase-fd11build2-seed.log` |
| Post-cleanup harness | **PASS rc0** | `logs/phase-fd11build2-harness-postclean.log` |
| Post-cleanup seed | **FAIL rc1**, same 2 asserts | `logs/phase-fd11build2-seed-postclean.log` |

Harness/seed self-clean `tmp/phase-fd11build2/seed/`.

## State / deliverables / cleanup

- Heap2 patch is comment-only → binary functionally identical to prior
  build at module level (8-byte inner / LZMA-cascade raw diff above).
  **NOT a flash-fix**: GCD paradox open, photo evidence pending.
- Deliverables: `out/SILICIUM_UEFI-windows11.fd` (overwritten, new sha
  above), this audit, `scripts/test-fd11build2.py`,
  `logs/phase-fd11build2-*.log` (snapshot, envproof, build, compare,
  fvparse, innerdiff, harness, seed, harness-postclean,
  seed-postclean, cleanup).
- Cleanup (`logs/phase-fd11build2-cleanup.log`): `tmp/phase-fd11build2/`
  (3.1M) and `tmp/phase-fd11/` (962M) deleted, verified absent after
  post-cleanup harness/seed runs; `tmp/stockxbl/` untouched.
