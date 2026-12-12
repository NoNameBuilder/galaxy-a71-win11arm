# SCRIPTDIFF audit — fd-build-windows10 vs fd-build-windows11 + FD11 defaults fix

Lane SCRIPTDIFF. Host-only static + tmp patch test, NO FD build, NO git ops,
live scripts NOT edited (patch file only). Scratch only `tmp/phase-scriptdiff/`
(deleted at end).
Sources read in full: `scripts/fd-build-windows10.sh` (224 lines),
`scripts/fd-build-windows11.sh` (308 lines), `FD11IASL-AUDIT.md`,
`FD10-REPORT.md`, `HEAP2INT-AUDIT.md`, `acpi/FD11VENDOR-AUDIT.md`.
Full unified diff (237 lines) captured in lane scratch during analysis;
`config/a71.env` key names inventoried only (no values).

## 1. Diff table win10 → win11

Patch-apply stack, win10 (12 labels, in order):

`1 windows-acpi → 2 mu-sister-sync(+PCD asserts) → 3 fv-trim-fix(+asserts) →
4 moorea-fixed-acpi → 5 memmap-msa → 6 memmap-fwregions → 7 memmap-reserved →
8 memmap-reserved2 → 8b gic-timer-fix(+asserts) → 9 memmap-modem(nonfatal) →
9b memmap-heap-fix(fatal + `DXE Heap` grep) → 10 xhci-input(fatal + UiApp grep; last)`

Patch-apply stack, win11 (14 labels): identical 1–9, 9b, 10 in the same
relative order, with two insertions:

`… → 9b memmap-heap-fix → 9c memmap-heap2-fix(fatal, guarded) → 10 xhci-input →
11 dwc3-host(fatal + 4 INF greps; LAST)`

| # | Area (win11 line) | win10 | win11 | Type |
|---|---|---|---|---|
| 9b | heap-fix (216–217) | present, fatal + grep (169–170) | unchanged | **unchanged** (task-listed, not new) |
| 9c | heap2 slot (222–226) | absent | `if [ -f "$PATCH_HEAP2" ]` → fatal apply after 9b; else loud WARN | **added patch step** |
| G | heap2 pre-copy gate (70, 101–106) | absent | `PATCH_HEAP2` var; fails BEFORE copy/build (`rsync` at 154) if patch absent and `FD11_ALLOW_NO_HEAP2 != 1` | **added gate** |
| 11 | dwc3-host (237–241) | absent (xhci-input was last) | fatal apply after xhci-input; INF greps in DXE.inc + APRIORI.inc (XhciPciEmulationDxe, XhciDxe) | **added patch step** |
| 11a | dwc3 patch var/check (69, 111) | absent | `PATCH_DWC3` + presence `fail` | added check |
| V1 | vendor env default (98) | absent | `FD11_VENDOR_DWC3="${FD11_VENDOR_DWC3:-$ROOT/vendor/dwc3-host/Binaries}"` | **added default** |
| V2 | vendor pre-copy check (137–146) | absent | dir + 5 files exist fail-clean, refill spec (edk2-sm7150 + mu_aloha commits) in message | added check |
| V3 | vendor cp (276–284) | absent | `cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"` after extract-stock-drivers, then 5-file post-copy re-check under `$UEFI` | **added step** |
| I | iasl compile line (257) | `iasl -p …` (188) | `iasl -vw 6035 -p …` + 2-line comment (merged8 TAS256X HID); `\|\| fail` preserved | changed |
| M1 | merged DSDT chain (95) | `MERGED7 > MERGED6 > default merged6` (70) | `MERGED8 > MERGED7 > MERGED6 > default merged6` (live) | changed (chain extended; default stale → §3) |
| M2 | DSDT-missing fail msg (121) | merged6/7 wording (86) | merged8/7/6 wording, points back to windows10 script | changed doc |
| S | scratch (62, 149) | `FD10_SCRATCH`, `tmp/phase-fd10` guard | `FD11_SCRATCH`, `tmp/phase-fd11` (+prep) guard | changed naming |
| O | output (305–308) | `out/SILICIUM_UEFI-windows10.fd` | `out/SILICIUM_UEFI-windows11.fd` | changed naming |
| — | all other steps (moorea AML cp, edk2-conf, extract-stock, BootShim, build flags, PCD/fv-trim/gic asserts) | — | byte-identical logic | unchanged |

Counts: patch-apply labels **12 → 14 (+2: 9c heap2, 11 dwc3), removed 0**;
common-step order unchanged. Non-patch functional additions grouped as:
heap2 gate, DWC3 presence, vendor default+pre-check, vendor cp+post-check,
`iasl -vw 6035`, MERGED8 chain head. No win10 step was dropped or reordered.

## 2. Defaults audit

Invocation evidence: FD11IASL built with
`set -a; source config/a71.env; set +a` then
`FD11_ALLOW_NO_HEAP2=1 MERGED8_DSDT=$PWD/acpi/merged8/a71-merged8.dsl bash scripts/fd-build-windows11.sh`
(FD11IASL-AUDIT.md §Build). FD10 built with only
`MERGED7_DSDT=$PWD/acpi/merged7/a71-merged7.dsl bash scripts/fd-build-windows10.sh`
(FD10-REPORT.md §Build). `config/a71.env` keys (names only):
`A71_STOCK_XBL, MU_EDK2_DIR, MU_SILICIUM_SRC, A71_CLANG_BIN` — no `MERGED*`,
no `FD11_*`. The win11 script itself sources that config (85–91, exported wins),
so FD11IASL's explicit `source` was redundant; the two inline vars were not.

| Env var | win11 default / fail behaviour (live) | Manual in FD11IASL? | Quality / verdict |
|---|---|---|---|
| `MERGED8_DSDT` | Chain head (95), no standalone default. Absent + MERGED7/6 absent ⇒ silently resolves **merged6** (stale DSDT for FD11, no warning). Only failure path is resolved-file-missing at 121 | **Yes** — supplied manually; without it FD11IASL would have compiled merged6 | Fail message itself good (lists resolved path + how to set), but default silently wrong ⇒ **fix (§3a)** |
| `MERGED7_DSDT`, `MERGED6_DSDT` | Optional chain links; absent falls through. Same 121 fail if final path missing | No (MERGED7 was manual in the *FD10* invocation, same stale-default pattern) | OK as explicit-force overrides; kept |
| `FD11_ALLOW_NO_HEAP2` | No default; unset/anything ≠ exact `1` ⇒ gate fires if patch absent (104). `=1` bypasses, slot then WARNs (225) | **Yes** — `=1`, because patch was absent at that time | Gate logic sound. **Now obsolete for real builds**: `patches/memmap-heap2-fix.patch` present (comment-only NEGATIVE, HEAP2INT stacking rc0 fuzz 1) ⇒ gate passes unset (HEAP2INT sim + §3 gate-sim). Live docs stale in 3 places: header 31–36 ("ABSENT… BLOCKED until lands… never a real build"), gate comment+msg 101–105 ("GCD verdict pending"), slot 218–225 ("GCD verdict pending") ⇒ **doc fix (§3b), override kept** |
| `FD11_VENDOR_DWC3` | Default `$ROOT/vendor/dwc3-host/Binaries` (98, FD11VENDOR) | No | Missing dir/file ⇒ fail-clean naming path + refill spec (138, 145). OK, no fix |
| `FD11_SCRATCH` | Default `$ROOT/tmp/phase-fd11` (62); unsafe-path guard fail-clean (149) | No | OK |
| `A71_STOCK_XBL` | **No default.** Unset ⇒ fail (127) naming var + UFSDxe GUID expectation; bad path ⇒ fail (128) | Via config only | Fail-clean quality good. No repo-sensible default (host/config-owned path) ⇒ no fix |
| `MU_EDK2_DIR` | **No default.** Unset ⇒ fail (129); missing GenFw ⇒ fail (130) | Via config only | Good; config-owned ⇒ no fix |
| `A71_CLANG_BIN` | **No default.** Unset ⇒ fail (131); missing clang ⇒ fail (132) | Via config only | Good; config-owned ⇒ no fix |
| `MU_SILICIUM_SRC` | Default `$ROOT/tmp/reference/mu-silicium` (133); missing a71.dsc ⇒ fail (134) naming searched path | Via config (overrides default) | Good ⇒ no fix |
| `FD_BUILD_TYPE` | Default `DEBUG` (`${…:-DEBUG}`, ×2) | No | OK |
| `UNIXNU_PACKAGES` | Optional `${UNIXNU_PACKAGES:+…}` append (292); unset is fine | No | OK (silent by design) |

Proven missing defaults from the FD11IASL invocation: exactly **one
functional** (`MERGED8_DSDT` defaulting to merged6) and **one stale-doc**
(heap2 override). Nothing else in that invocation lacked a default —
config-sourced vars already have an in-script config path and defaults
would be host-specific guesses.

## 3. Patch `patches/fd11-defaults.patch` (vs live win11, 6 hunks, 103 lines)

No step changes: gate condition (104), slot apply (223), stack order,
vendor lines, `iasl` line all remain as context/untouched logic.

| Hunk (live lines) | Change | Rationale |
|---|---|---|
| Header delta (11–12) | "default merged6 path" → "merged8" | Doc consistency with new default |
| Header DSDT + heap2 (28–36) | DSDT default → merged8 + fail-listing note; heap2 rewritten: landed comment-only, gate passes without override, override retained dry/back-compat only | §3a + §3b |
| Resolution (93–95) | **Only functional line**: innermost default `$ROOT/acpi/merged6/…` → `$ROOT/acpi/merged8/a71-merged8.dsl`; comment updated | (a) absent all `MERGED*` ⇒ merged8 default if file exists (it does); existing existence check then fails **listing the expected merged8 path**. Explicit `MERGED8/7/6_DSDT` still win (backward compat) |
| Gate (101–105) | Comment + fail wording: landed comment-only, restore-or-dry-override; gate `if` line untouched | (b) gate proven to pass without override now; override kept working |
| DSDT fail msg (121) | `default acpi/merged6/…` → `default acpi/merged8/a71-merged8.dsl (set MERGED6_DSDT=… to force merged6)` | (a) fail lists expected path; merged6 still forceable |
| Slot 9c (218–225) + iasl comment (253–254) | WARN/comment: landed, override = backward-compat only; comment "default merged6" → "merged8" | (b) + doc consistency |

Intentional behaviour change, stated plainly: with all `MERGED*` unset and
`acpi/merged8/a71-merged8.dsl` missing, the patched script now fails listing
that path instead of silently falling back to a present merged6. FD11 builds
should not silently ship the stale DSDT; forcing merged6 remains one env var away.

Verification (logs/phase-scriptdiff-*.log):

| Check | Result |
|---|---|
| `patch --dry-run -p1` vs live + fresh tmp apply | rc0 both; tmp result `cmp`-identical to hand-patched copy |
| `bash -n` live + patched | rc0 / rc0 |
| Dry-gate sim (verbatim extracted `fail()`/default/gate/existence lines, tmp mini-scripts): absent-env+landed heap2 ⇒ rc0 merged8; absent heap2 no override ⇒ rc1 BLOCKED; absent heap2 `=1` ⇒ rc0; absent-env default missing ⇒ rc1 listing merged8 path; `MERGED6_DSDT=` force ⇒ rc0 merged6 | all as expected |
| Harness `scripts/test-scriptdiff.py` | **PASS rc0** (`logs/phase-scriptdiff-harness.log`) |
| Harness `--seed` (default line removed in tmp copy) | **FAIL rc1**, exactly 1 assert (`logs/phase-scriptdiff-seed.log`) |
| Live script untouched | sha256 `d983760f…25629` before and after (same as FD11IASL) |

## 4. Canonical verdict

**Yes — `fd-build-windows11.sh` supersedes `fd-build-windows10.sh` for all
future FD11 builds**, as a strict superset (all 12 win10 steps retained in
order + heap2 9c + dwc3 11 + vendor staging + `iasl -vw 6035`, which merged8
TAS256X requires). Two qualifications:

1. **As-is (live)**, that supersession still needs the manual
   `MERGED8_DSDT=…` from FD11IASL unless `patches/fd11-defaults.patch` is
   applied. With the patch applied, the canonical future invocation is
   simply `bash scripts/fd-build-windows11.sh` (config-sourced vars only;
   no `MERGED8_DSDT`, no `FD11_ALLOW_NO_HEAP2` — heap2 patch now present).
   Note FD11IASL's artifact was built *without* heap2 and is explicitly
   not a flash-fix; a future real build now includes the comment-only
   heap2 note (no code change expected from it, HEAP2INT).
2. **Remaining win10-only value**: exact FD10-baseline reproduction /
   device bisect (the win11 script's own fail message points back to it),
   and a known-device-booted fallback if dwc3/vendor ever regresses.
   Win10's own merged6-default staleness (FD10 needed manual `MERGED7_DSDT`)
   is the same pattern, left untouched — out of scope for a win11 patch.

## Deliverables / cleanup

- `patches/fd11-defaults.patch` (this lane's only script change; not applied live)
- `SCRIPTDIFF-AUDIT.md` (this file)
- `scripts/test-scriptdiff.py` (stdlib harness; PASS / seed-FAIL above,
  post-cleanup re-runs PASS / FAIL-same in `logs/phase-scriptdiff-*-postclean.log`)
- `logs/phase-scriptdiff-*.log` (inventory, verify, harness, seed,
  harness-postclean, seed-postclean, cleanup)
- Scratch `tmp/phase-scriptdiff/` deleted at lane end (verified in cleanup log)
