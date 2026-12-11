# GIC timer patch into FD6 stack — integration dry-run (lane BQ)

Host-only, no device/flashing, **no FD build**. Minimal mirror in
`tmp/phase-gicstack/` (removed at end of lane), source tree
`/home/signalss/a71/uefi` read-only. Context: `acpi/GIC-AUDIT.md`
(31 items, 2 FIX), `FD5-REPORT.md`, `patches/a71pkg-gic-timer-fix.patch`.

## Snapshots (taken at lane start, re-checked at end — unchanged)

| File | sha256 | Note |
|---|---|---|
| `scripts/fd-build-windows6.sh` (BO lane) | `48472d8c1601066dfc8903bc50d1f1ab76838237b21e19704f03c55e4426163e` | existed at start; **not edited by this lane** |
| `acpi/merged3/a71-merged3.dsl` (BN lane) | `0741819104512e9daf6be7a64b0452376f1c23017869ec2fff5a233b82072be9` | 2240 lines; **snapshot only** |
| `scripts/fd-build-windows5.sh` (reference) | `444fc6a286489d6fca69383c7c6b7a81be44734086bfce2aec5aa2c3f5d7a0f1` | read-only, not edited |

## Mirror

Touched paths extracted from patch `---`/`+++` headers, copied from the
source tree preserving relative paths (union over the 8 stack patches):

- `Platforms/Samsung/a71Pkg/a71.dsc` — windows-acpi, gic-timer-fix
- `Platforms/Samsung/a71Pkg/a71.fdf` — windows-acpi
- `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` — msa, fwregions, reserved, reserved2, modem
- `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf` — **absent in source**; created by windows-acpi (`@@ -0,0 +1,19 @@`), patched by moorea-fixed-acpi. Mirror pre-creates its parent dir.

Parse-only context (not patch-touched, copied for the effective-PCD chain):
`Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc`, `Mu_Basecore/ArmPkg/ArmPkg.dec`.

## Order verdict

**Primary order (gic-timer-fix LAST) applies clean — use it for FD6.**

```
windows-acpi -> moorea-fixed-acpi -> memmap-msa -> memmap-fwregions
  -> memmap-reserved -> memmap-reserved2 -> memmap-modem (non-fatal attempt)
  -> gic-timer-fix LAST
```

All 8 patches `patch --batch -p1` **rc=0** on first attempt
(`logs/phase-gicstack-stacked.log`): windows-acpi, moorea-fixed-acpi,
msa, fwregions, reserved (1 offset hunk, still rc=0), reserved2,
modem (rc=0, comment-only), gic-timer-fix. No `.rej` files.

Alternative order (gic-timer-fix right after windows-acpi, before
moorea-fixed-acpi) also applies all-rc0 (`logs/phase-gicstack-altorder.log`,
`--alt-order`) — expected: the gic hunk sits at `a71.dsc:63` context,
the windows-acpi hunk at `a71.dsc:127`; disjoint. No conflict either way;
LAST is recommended because it keeps the FD5/FD6 step numbering and puts
the PCD assert immediately after the fatal apply, before the AML copy.

## Stacked-tree coherence (asserts in harness)

Final mirrored `a71.dsc` (stacked tree): Virt/Hyp land at lines 74–75.

| Check | Result |
|---|---|
| `a71.dsc` sets `PcdArmArchTimerVirtIntrNum\|19` (line 74) | PASS |
| `a71.dsc` sets `PcdArmArchTimerHypIntrNum\|16` (line 75) | PASS |
| Effective `PcdArmArchTimerSecIntrNum == 17` (MooreaPkg.dsc.inc:52) | PASS |
| Effective `PcdArmArchTimerIntrNum == 18` (MooreaPkg.dsc.inc:53) | PASS |
| Effective `PcdArmArchTimerVirtIntrNum == 19` (a71.dsc wins over ArmPkg.dec:276 `27`) | PASS |
| Effective `PcdArmArchTimerHypIntrNum == 16` (a71.dsc wins over ArmPkg.dec:275 `26`) | PASS |
| `MemoryMapLib.c` descriptor count == **89** (`DESC_RE` shape as in `scripts/test-fd5.py`) | PASS (89) |
| Patch-created `AcpiTables.inf` exists after stack | PASS |

The gic patch touches only `a71.dsc`; memmap descriptors stay at the
FD5 count 89 (75 → 78 reserved → 89 reserved2), so the stacked tree is
coherent with the FD5 memmap verdict.

## Negative control

Harness internal control: same stack **minus gic-timer-fix** → Virt/Hyp
fall back to ArmPkg.dec defaults (27/26), exactly the 4 PCD asserts FAIL,
all patch rc=0 and descriptor count still 89 (failure isolated to the
gic patch). Overall harness PASS requires primary PASS **and** seed FAIL.
Standalone `--seed-only` run: exit 1, same 4 FAILs
(`logs/phase-gicstack-seed.log`).

## Harness: `scripts/test-gic-stack.py`

Stdlib, standalone. Source tree: `--mu-src` > env `MU_SILICIUM_SRC` >
`config/a71.env` > default `/home/signalss/a71/uefi` (documented in the
docstring). Rebuilds the mirror from patch headers every run under
`tmp/phase-gicstack/<mode>/uefi`, applies the stack logging rc per patch,
asserts rc0 + PCDs + descriptor 89, runs the internal gic-dropped
negative control, prints a `MODE:` line, exits 0 PASS / 1 FAIL / 2 BLOCKED.

| Run | Log | Exit |
|---|---|---|
| stacked (gic LAST) + internal control | `logs/phase-gicstack-stacked.log` | 0 PASS |
| rerun stacked | `logs/phase-gicstack-stacked-rerun.log` | 0 PASS |
| alt-order (gic after windows-acpi) | `logs/phase-gicstack-altorder.log` | 0 PASS |
| `--seed-only` (gic dropped) | `logs/phase-gicstack-seed.log` | 1 FAIL (expected) |

## Exact edit instruction for the FD6 real-build lane (BO)

**FD6 real-build lane applies this to `scripts/fd-build-windows6.sh` — this
lane did not edit it.** Current FD6 anchors (sha `48472d8c…`, lines 22–28,
46–52, 94–105 of the snapshot; identical structure to v5 lines 22–28,
46–52, 94–105). If the BO sha has moved, re-anchor on the quoted strings.

v5/FD6 context (quoted):

```bash
PATCH_MODEM="$ROOT/patches/a71pkg-memmap-modem.patch"
MEMMAP_C_REL="Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
```
```bash
[ -f "$PATCH_RES2" ] || fail "patch missing: $PATCH_RES2"
[ -f "$PATCH_MODEM" ] || fail "patch missing: $PATCH_MODEM"
```
```bash
apply_patch memmap-reserved2 "$PATCH_RES2" "$MEMMAP_C_REL" fatal
# 7. Modem negative patch (comment-only, neutral anywhere in stack):
apply_patch memmap-modem "$PATCH_MODEM" "$MEMMAP_C_REL" nonfatal
```

Additions (3 edits):

1. After the `PATCH_MODEM=` line:
   ```bash
   PATCH_GIC="$ROOT/patches/a71pkg-gic-timer-fix.patch"
   ```
2. After the `[ -f "$PATCH_MODEM" ] || fail ...` line:
   ```bash
   [ -f "$PATCH_GIC" ] || fail "patch missing: $PATCH_GIC"
   ```
3. Immediately after the `apply_patch memmap-reserved2 ... fatal` line
   (before the modem step; gic touches `a71.dsc` only, disjoint from
   both memmap steps, so this is the same clean position as tested LAST):
   ```bash
   # 6b. GIC arch-timer PPIs (acpi/GIC-AUDIT.md items 14-15): Virt 27->19,
   # Hyp 26->16 in a71.dsc. Dry-run: acpi/GIC-STACK-AUDIT.md (all rc0, desc 89).
   apply_patch gic-timer-fix "$PATCH_GIC" "Platforms/Samsung/a71Pkg/a71.dsc" fatal
   grep -q "gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum|19" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerVirtIntrNum|19 missing in a71.dsc"
   grep -q "gArmTokenSpaceGuid.PcdArmArchTimerHypIntrNum|16" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerHypIntrNum|16 missing in a71.dsc"
   ```

No other FD6 changes needed. Then FD6 real build + `scripts/test-gic-stack.py`
against its tree remain the BO lane's verification.

## Files produced by this lane

- `scripts/test-gic-stack.py` — stdlib harness (above)
- `acpi/GIC-STACK-AUDIT.md` — this file
- `logs/phase-gicstack-stacked.log`, `logs/phase-gicstack-stacked-rerun.log`,
  `logs/phase-gicstack-altorder.log`, `logs/phase-gicstack-seed.log`

Scratch `tmp/phase-gicstack/` removed at end of lane; harness rebuilds it
on re-run. No script edits, no patch edits, no FD build.
