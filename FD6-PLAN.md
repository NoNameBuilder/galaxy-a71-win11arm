# FD6 plan — FD5 stack + merged3 DSDT (prep lane BO, no build)

Host-only prep. No FD build in this lane; real FD6 build is the next
lane after merge3 settles. FD5 baseline: `FD5-REPORT.md` (artifact
`out/SILICIUM_UEFI-windows5.fd`, sha256 `b2aba292…`, PASS, descriptors
89). `scripts/fd-build-windows5.sh` untouched (sha256
`444fc6a28648…` before/after every harness run).

## Merged3 snapshot status

Timeline this lane (`logs/phase-fd6prep-inventory.log`):

- Lane start: `acpi/merged3/a71-merged3.dsl` **absent**.
- Delivered mid-run, then changed twice while the merge3 lane worked:
  `0c14dfbd…` (2240 lines) → `84b78fa8…` (2230 lines) → stable.
- Stable from 2026-12-11T17:22:33Z through both harness runs and final
  recheck: **2240 lines, 99533 B, sha256
  `0741819104512e9daf6be7a64b0452376f1c23017869ec2fff5a233b82072be9`**.
- Harness snapshots the DSL bytes into scratch and compiles/checks the
  snapshot, so a late merge3 edit cannot race iasl/checker. Live sha256
  after the READY run was unchanged (matches snapshot).
- **Real-build lane must re-snapshot the merged3 sha256 first.** If it
  differs from `07418191…`, the DSDT size/hash expectations below are
  recomputed from the live DSL (the FD6 harness recompiles on demand);
  everything else in this plan is unaffected.

## Stack (`scripts/fd-build-windows6.sh`, new, based on v5)

FD6 delta vs FD5 = **merged3 DSDT only**. No patch-stack change. The
SMMU `_HRV` / BTNS / GPIO / THTZ / PILC / SDC2 `_CID` items are
DSDT-side and already compiled into the merged3 AML source, so no new
FD patches are expected or added.

Fresh copy in `tmp/phase-fd6/` every run (`FD6_SCRATCH` override,
guarded to `tmp/phase-fd6`/`tmp/phase-fd6prep`), `config/a71.env`
sourced in-script (exported vars win, values not printed):

1. `patch -p1 patches/a71pkg-windows-acpi.patch` — fatal
2. `patch -p1 patches/a71pkg-moorea-fixed-acpi.patch` — fatal
3. `patch -p1 patches/a71pkg-memmap-msa.patch` — fatal
4. `patch -p1 patches/a71pkg-memmap-fwregions.patch` — fatal
5. `patch -p1 patches/a71pkg-memmap-reserved.patch` — fatal
6. `patch -p1 patches/a71pkg-memmap-reserved2.patch` — fatal
7. `patch -p1 patches/a71pkg-memmap-modem.patch` — **non-fatal**
   (comment-only/neutral; swept + skipped if it fails)
8. Copy `acpi/moorea-fixed/{APIC,DBG2,FACP,FACS,GTDT,IORT,PPTT}.aml`;
   delete `CSRT.aml`/`MCFG.aml`.
9. `iasl` on `MERGED3_DSDT` (default
   `$ROOT/acpi/merged3/a71-merged3.dsl`) → DSDT.aml at the v1 path.
10. v1 `fd-build.sh` tail on the phase-fd6 copy (EDK2 conf,
    `extract-stock-drivers.py`, BootShim make, `build -p
    Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -t CLANGPDB`).
11. Copy FD → `out/SILICIUM_UEFI-windows6.fd`; print sha256/size.

Clean-fail: missing `MERGED3_DSDT` exits 1 before any rsync/build,
naming the path, the merge3 lane hint, and the fallback
(`scripts/fd-build-windows5.sh` rebuilds FD5 unchanged). Verified by
harness probe (below), in both READY and PENDING runs. Same clean-fail
convention as v4/v5 for every other required input.

## Dry-run (`scripts/test-fd6-stack.py`, this lane)

Stdlib harness, modeled on `scripts/test-fd4-stack.py`. Modes:
`MODE=READY` (merged3 present) / `MODE=PENDING-MERGED3` (absent).
Results (`logs/phase-fd6prep-stack.log`,
`logs/phase-fd6prep-pending.log`):

- **READY run: PASS exit 0, 40 PASS / 0 FAIL.**
  - Clean-fail probe (`MERGED3_DSDT`=nonexistent under
    `tmp/phase-fd6prep/`, 30s timeout): exit 1, names `MERGED3_DSDT`,
    missing path, merge3 hint, windows5 fallback hint. **Verified.**
  - iasl on merged3 snapshot: **0 errors, 0 warnings, 69 remarks**;
    DSDT.aml **12577 B**, sha256
    `f103cd360d1d5ab874dd36f830f3ee39f775f3d9844b9c4291aef1fcd2553791`.
  - Checker v7 (`scripts/check-acpi.py`, sha256 `ac4d5fe1…` unchanged
    during run) on snapshot: exit 0, `SUMMARY pass=51 fail=0 warn=21`,
    RESULT PASS (counts recorded; see FD5/FD4-stack convention).
  - Stack apply on touched-file mirror copies from pristine Mu source
    (`/home/signalss/a71/uefi` read-only): **rc=0 for all 7 patches**
    (windows-acpi, moorea-fixed-acpi, memmap-msa, memmap-fwregions,
    memmap-reserved, memmap-reserved2, memmap-modem). Modem applied
    clean (offset hunk), so non-fatal path untested but armed. No
    `.rej`; one `.orig` backup on MemoryMapLib.c (offset apply) —
    recorded only, matching real-build tolerance.
  - Moorea-fixed AML sizes match FD5 anchors; patched AcpiTables.inf
    drops CSRT/MCFG and references DSDT + all 7 Moorea tables;
    a71.dsc/a71.fdf references intact.
  - v5 script sha256 identical before/after; v6 differs from v5 and
    contains `MERGED3_DSDT`, the default merged3 path,
    `a71pkg-memmap-reserved2.patch`, `SILICIUM_UEFI-windows6.fd`;
    `bash -n` clean on both.
- **PENDING run: PASS exit 0** (`--merged3-dsl` override to a
  nonexistent scratch path; no files moved): clean-fail probe passes,
  iasl/checker skipped, stack apply still rc=0 per patch.

No full FD build was run in this lane (by design). No device/flashing.

## Exact real-build command (next lane)

From project root (`/home/signalss/galaxy-a71-win11arm`):

```bash
bash scripts/fd-build-windows6.sh 2>&1 | tee logs/phase-fd6-build.log
```

Output: `out/SILICIUM_UEFI-windows6.fd` (sha256/size printed at end).
Optional `MERGED3_DSDT=/path/to/other.dsl` override; default is the
merged3 path above. Re-snapshot merged3 sha256 into the build log
before running (see snapshot caveat).

## FD6 harness expectations (next lane: adapt `test-fd5.py`)

Create `scripts/test-fd6.py` from `scripts/test-fd5.py` with defaults
changed only where noted; all other logic/assertions carry over
**verbatim**, including the memmap part (descriptor count **89**,
heap 8-segment partition, IPA/GPU carves, 6 reserved2 carves,
modem-inside-PIL-Reserved, DT classification counts
{21 RESERV-OK, 9 NO-CONV-SAFE, 0 SPLIT-NEEDED, 1 OUTSIDE-DRAM},
`--seed` negative control, `--memmap-c` built-tree mode):

- `--fd` default → `out/SILICIUM_UEFI-windows6.fd`
- `--dsdt-aml` default → `tmp/phase-fd6/DSDT.aml`
- `--merged-dsl` default → `acpi/merged3/a71-merged3.dsl`
- `--memmap-workdir` default → `tmp/phase-fd6/memmap-harness`

Expected table outcomes vs FD5 (`FD5-REPORT.md` table):

- **DSDT differs**: 12577 B / sha256 `f103cd36…` (at merged3 snapshot
  `07418191…`), **not** FD5's 12563 B / `dcfebbd1…`. Recompute from
  the live merged3 DSL at build time if its sha256 moved.
- **Other 8 tables identical** to FD5 (size + sha256): APIC 724 B
  `93bafa3b…`, DBG2 348 B `91ec9472…`, FACP 276 B `e5e1cad2…`,
  FACS 64 B `8a2f3c6d…`, GTDT 156 B `723f7568…`, IORT 1921 B
  `23de5c3c…`, PPTT 414 B `b9519214…`, SSDT 61 B `b388c764…`.
  CSRT/MCFG still absent. Overall FD sha256 will differ from FD5
  (`b2aba292…`) due to the DSDT change.
- Memmap/descriptor assertions: unchanged (stack identical to FD5).

## Residuals for FD7

- **GIC-PCD patch (lane BM)**: include only if real/proven; not in
  FD6 scope, not in merged3 snapshot expectations above.
- **UKE UFS port (lane BK)**: outcome is Windows-side, not FD; no FD6
  impact either way.
- No Windows boot proof: host-only build + byte-level harness only;
  nothing flashed or booted (unchanged FD5 residual).

## Files produced by this lane

- `scripts/fd-build-windows6.sh` — new (sha256 `48472d8c…` at close)
- `scripts/test-fd6-stack.py` — new stdlib dry-run harness
  (READY PASS + PENDING PASS)
- `FD6-PLAN.md` — this file
- `logs/phase-fd6prep-inventory.log`,
  `logs/phase-fd6prep-stack.log`, `logs/phase-fd6prep-pending.log`

Scratch `tmp/phase-fd6prep/` removed at end of lane (harness also
self-cleans its mirror each run).
