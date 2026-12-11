# FD7 plan — merged4 DSDT + FD6 stack with GIC timer patch folded in

Host-only, no device/flashing, **no full build in this lane** (FD7 real
build is a later lane, after merge4). Lane CF prep: create the v7 build
script with the GIC patch folded in permanently, and dry-run the patch
stack + merged4 DSDT with a stdlib harness. Context: `FD6-REPORT.md`
(FD6 PASS `a0bf7b35…`, GIC applied there via a tmp-adapted script copy;
project v6 script had no GIC), `acpi/GIC-STACK-AUDIT.md` (lane BQ exact
3-insert edit instruction, followed here).

## Snapshot status

| Item | At lane start | Pre-harness recheck | Note |
|---|---|---|---|
| `scripts/fd-build-windows6.sh` | sha256 `48472d8c1601066dfc8903bc50d1f1ab76838237b21e19704f03c55e4426163e` | identical | BO base verified; **not edited by this lane** (rechecked unchanged after harness too) |
| `acpi/merged4/a71-merged4.dsl` | **absent** (`acpi/merged4/` empty) | **present**, sha256 `e044df831bb59b2df2bb385270d0947dc01ac3d9a3e709327edbd46e447db9b9`, 124475 B, 2805 lines | CD lane delivered merge4 mid-run; snapshot+recheck semantics applied (below) |
| `scripts/fd-build-windows5.sh` | sha256 `444fc6a2…` | unchanged (read-only reference) | not edited |
| `scripts/fd-build-windows7.sh` (new) | absent | sha256 `5c3bda84ff684eba7eb5e828890467966679fdca28420794b81fc4b0773e4076`, 9539 B, mode 755 | this lane |
| `patches/a71pkg-gic-timer-fix.patch` | sha256 `e5638f51…` | unchanged | read-only input |

Snapshot detail: `logs/phase-fd7prep-snapshot.log`; pre-harness and
pre/post-validator rechecks of the merged4 sha256 (all `e044df83…`,
unchanged during the harness run) in `logs/phase-fd7prep-harness.log`
and `logs/phase-fd7prep-validator.log`; lane-end recheck in
`logs/phase-fd7prep-final-recheck.log`. The harness snapshots the DSL
bytes at start and compiles/checks the snapshot, so a concurrent
merge4-lane edit cannot race iasl/validator; MODE is fixed at harness
start (`MODE=merged4-present` in the run below).

## v7 script: `scripts/fd-build-windows7.sh`

Clone of the v6 script structure (`scripts/fd-build-windows6.sh`,
sha `48472d8c…`, untouched), deltas only:

1. **DSDT source**: `MERGED4_DSL="${MERGED4_DSDT:-$ROOT/acpi/merged4/a71-merged4.dsl}"`
   (env > `config/a71.env` > default, same convention as v5/v6).
   Fail-clean if missing, naming the path + merge4 hint + FD6 fallback:
   `MERGED4_DSDT missing: $MERGED4_DSL (FD7 DSDT source not delivered
   yet: wait for merge4 lane to land acpi/merged4/a71-merged4.dsl, or
   set MERGED4_DSDT to the merged4 DSL path; to rebuild FD6 unchanged
   use scripts/fd-build-windows6.sh)`.
2. **GIC patch folded in** (BQ exact 3 insertions into v6, after the
   reserved2 line): `PATCH_GIC=…/a71pkg-gic-timer-fix.patch` after the
   `PATCH_MODEM=` line; `[ -f "$PATCH_GIC" ] || fail …` after the modem
   exists-check; apply + grep asserts immediately after the
   `apply_patch memmap-reserved2 … fatal` line (see stack diagram).
3. **Output**: `out/SILICIUM_UEFI-windows7.fd`. Scratch:
   `FD7_SCRATCH` default `$ROOT/tmp/phase-fd7` (guard also allows
   `tmp/phase-fd7prep[/…]`, which the harness clean-fail probe uses).

## Stack diagram (9 steps: 8 patch files + moorea-fixed AML copy)

In `fd-build-windows7.sh` order (each fatal unless noted):

```
1. windows-acpi        patches/a71pkg-windows-acpi.patch        (a71.dsc/.fdf, creates AcpiTables.inf)
2. moorea-fixed-acpi   patches/a71pkg-moorea-fixed-acpi.patch   (AcpiTables.inf; drops CSRT/MCFG refs)
3. memmap-msa          patches/a71pkg-memmap-msa.patch          (MemoryMapLib.c)
4. memmap-fwregions    patches/a71pkg-memmap-fwregions.patch    (75 descriptors)
5. memmap-reserved     patches/a71pkg-memmap-reserved.patch     (78)
6. memmap-reserved2    patches/a71pkg-memmap-reserved2.patch    (89)
7. gic-timer-fix       patches/a71pkg-gic-timer-fix.patch       (a71.dsc ONLY; fatal; grep-asserted)
8. memmap-modem attempt patches/a71pkg-memmap-modem.patch       (MemoryMapLib.c comment-only; NON-FATAL)
9. moorea-fixed AML copy APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT.aml; delete CSRT.aml/MCFG.aml
   + iasl $MERGED4_DSL -> DSDT.aml; BootShim make; stock DXE extract; EDK2 build; cp -> windows7.fd
```

**Order statement (modem position):** in the v6 script the modem apply
line sits *after* the reserved2 line (v6 lines 102→105). Per BQ edit 3
the gic apply is inserted immediately after reserved2 and before the
modem attempt, so FD7 order is **reserved2 -> gic -> modem-attempt**:
gic is the **last fatal patch**, modem non-fatal attempt follows. This
is the BQ-tested clean position (BQ primary order had modem before a
LAST gic; the files are disjoint — gic touches `a71.dsc` only, modem
touches `MemoryMapLib.c` only — and BQ verified all-rc0 in both orders,
descriptors stay 89). Immediately after the gic apply, the script
grep-asserts in the copied tree, fail-clean on mismatch:

```bash
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum|19" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerVirtIntrNum|19 missing in a71.dsc"
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerHypIntrNum|16" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerHypIntrNum|16 missing in a71.dsc"
```

## Dry-run result: `scripts/test-fd7-stack.py` — PASS

Stdlib harness, modeled on `scripts/test-fd6-stack.py` (BO pattern,
that file not edited). Run log: `logs/phase-fd7prep-harness.log`.

- `RESULT: PASS MODE=merged4-present clean-fail=verified`, exit 0.
- **Clean-fail verified**: `MERGED4_DSDT` override → nonexistent path
  under `tmp/phase-fd7prep/` → v7 script exit **1**, message names
  `MERGED4_DSDT`, the missing path, the merge4 lane hint, and the
  `fd-build-windows6.sh` fallback. (Probe never starts a build: the
  MERGED4 check precedes rsync/iasl/build in the script.)
- **Stack rc per patch (minimal mirror, pristine copies from the Mu
  source tree, touched files derived from patch `+++` headers):**
  windows-acpi=0, moorea-fixed-acpi=0, memmap-msa=0,
  memmap-fwregions=0, memmap-reserved=0 (1 offset hunk), reserved2=0,
  **gic-timer-fix=0**, memmap-modem=0 (offset hunk; non-fatal in the
  build script, rc0 expected in mirror per BQ/FD6). No `.rej` (one
  `.orig` backup from the offset modem/reserved hunks, tolerated as in
  the build script).
- **PCD asserts PASS**: mirrored `a71.dsc` sets
  `PcdArmArchTimerVirtIntrNum|19` (line 74) and
  `PcdArmArchTimerHypIntrNum|16` (line 75); effective chain
  (ArmPkg.dec ← MooreaPkg.dsc.inc ← a71.dsc) Sec=17 (MooreaPkg.dsc.inc:52),
  Intr=18 (:53), Virt=19, Hyp=16.
- **Descriptor count == 89** parsed from mirrored `MemoryMapLib.c`.
- **iasl on merged4 snapshot: 0 errors / 0 warnings / 85 remarks**;
  DSDT.aml 14196 B, sha256 `f397eb84b3b3be655c92afb15a69ed4d30e54eb5a4b23ae7b07d9ad6a87f13d2`
  (vs FD6 merged3 DSDT 12577 B `f103cd36…`; **+1619 B**).
- **Validator v7** (`scripts/check-acpi.py` sha `ac4d5fe1…`, unchanged)
  subprocess on the snapshot: SUMMARY parsed, **exit 1, pass=62
  fail=2 warn=38, RESULT FAIL** — recorded only in this harness (parsed
  SUMMARY required; exit≠0 is not a harness failure, fd6 pattern).
  Detail in `logs/phase-fd7prep-validator.log`: both FAILs are
  `irq-complete` on the IPA nodes (`_SB.GSI` missing SPI 311,
  `_SB.IPA` missing SPI 432). That is merged4 DSL content owned by the
  merge4/CD lane, not a script/stack defect; FD7 build lane must
  recheck the validator summary on the then-current merged4 bytes
  before building (see Residuals).
- **Regression PASS**: v6 script sha256 identical before/after
  (`48472d8c…`); v7 contains MERGED4+gic lines, order
  reserved2 < gic < modem verified in script text, `bash -n` clean on
  both v6 and v7.

## Real FD7 build command (next lane, not run here)

From the project root, after rechecking the merged4 sha256 (CD lane may
still be editing) and the validator summary:

```bash
bash scripts/fd-build-windows7.sh
# -> out/SILICIUM_UEFI-windows7.fd  (scratch tmp/phase-fd7/, iasl on
#    $MERGED4_DSDT default acpi/merged4/a71-merged4.dsl, sha+size printed)
```

Command is ready (script `bash -n` clean, stack dry-run PASS, merged4
present at snapshot `e044df83…` with iasl 0/0). It was **not executed**
in this lane per spec (no full build; FD7 build lane runs after merge4
settles). If the IPA validator FAILs above are still present at build
time, they do not block the EDK2 build (iasl 0/0 is the build gate);
they remain a merge4-content residual to track, not an FD7 script fix.

## Harness carry-over: `scripts/test-fd6.py` → future `scripts/test-fd7.py`

The real-build lane needs the artifact harness (adapt `test-fd6.py`,
read-only here; this lane's `test-fd7-stack.py` is the prep dry-run,
not a substitute):

- **Part (a) tables — DSDT size/hash change only.** Compiled-on-demand
  DSDT source swaps merged3 → `acpi/merged4/a71-merged4.dsl`. At this
  snapshot that yields 14196 B `f397eb84…` vs FD6 12577 B `f103cd36…`
  (+1619 B); the real-build lane must recompute from the then-current
  merged4 bytes, not hardcode the snapshot. The other **8 tables are
  expected byte-identical to FD6** (APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT
  moorea-fixed + SSDT; shas in FD6-REPORT §Tables), CSRT/MCFG absent.
  Discrimination seed: running part (a) against the **FD6 artifact
  must FAIL exactly the 2 DSDT asserts** (size + sha256) and nothing
  else — same shape as FD6-vs-FD5.
- **Part (b) memmap — unchanged.** Same 4-patch tmp stack (msa →
  fwregions → reserved → reserved2) on pristine `MemoryMapLib.c`:
  89 descriptors, heap partition, 6 reserved2 carves, modem in-stock,
  DT classification SPLIT-NEEDED == 0 ({21 RESERV-OK, 9 NO-CONV-SAFE,
  0 SPLIT-NEEDED, 1 OUTSIDE-DRAM}); `--memmap-c` on the built tree;
  `--seed` (CDSP SEC +0x1000) must FAIL. No FD7 delta touches memmap.
- **Part (c) GIC — same asserts, different discrimination.** Source-based
  tmp stack (windows-acpi → moorea-fixed-acpi → gic LAST among its
  inputs) resolving Virt=19/Hyp=16/Sec=17/Intr=18 is unchanged and must
  PASS on the FD7 tree (built `a71.dsc` lines 74–75, as FD6's was).
  Note: FD6 already carried GIC (tmp-inserted), so FD7-vs-FD6 artifact
  discrimination is **DSDT-only, not GIC**; the gic-dropped `--seed`
  (Virt 19→27) is what must still FAIL part (c). FD size stays
  0x300000; FD hash will differ from FD6 `a0bf7b35…` by the DSDT delta
  alone (GIC PCDs were already in FD6).

## FD8 residuals

- **UKE Windows-side**: `patches/uke-ufs-sm7150-port.patch` exists in
  the tree but is a Windows driver port item, not an FD DSDT/PCD/stack
  input; not in the FD7 build stack. FD8/Windows-side lane owns it
  (carried from FD6-REPORT §NOT included).
- **Final image**: FD8 owns final bootable-image assembly/packaging
  and any on-device Windows boot proof. All FD lanes to date are
  host-only byte-level verification (build + harness); nothing flashed
  or booted, and FD7 is no exception.
- **Validator IPA FAILs** (above): merge4-content residual; fix or
  explicitly accept in the merge4/FD7-build lane before claiming a
  clean merged4.
- **Confirm merged4 recipe contents from MERGE4-REPORT when landed**
  (e.g. whether `pep0-lpi-fix` and the BTNSPON BP patch are folded
  into merged4). This lane audited only iasl 0/0 + validator summary
  on the snapshot bytes, not DSL item-by-item contents. Standing
  caveats from FD6/MERGE3 ( `_TMP` stubs, PEP stub bodies, no
  BAT1/charger, UCS0 pin104 stub, BTNS `_DSD` semantics, PEP0 IRQ 613
  dropped, SVMJ `_HRV` contradiction, reserved2 allocator-only) are
  unchanged unless MERGE4-REPORT says otherwise.

## Files produced by this lane

- `scripts/fd-build-windows7.sh` — v7 build script (GIC folded in, merged4 DSDT, windows7.fd output)
- `scripts/test-fd7-stack.py` — stdlib stack dry-run harness (above)
- `FD7-PLAN.md` — this file
- `logs/phase-fd7prep-snapshot.log`, `logs/phase-fd7prep-v7-generate.log`,
  `logs/phase-fd7prep-harness.log`, `logs/phase-fd7prep-validator.log`,
  `logs/phase-fd7prep-validator-pre.log`, `logs/phase-fd7prep-final-recheck.log`

Scratch `tmp/phase-fd7prep/` removed at end of lane (harness rebuilds
its mirror on re-run). No full build run; `out/` untouched;
`scripts/fd-build-windows6.sh` untouched (sha `48472d8c…` at start,
pre-harness, post-harness and lane end).
