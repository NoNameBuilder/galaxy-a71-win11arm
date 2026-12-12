# FDFIX1 audit — FDSCRIPT1 defects fixed in `scripts/fd-build-windows11.sh` (2 MEDIUM + 3 LOW, 0 CRITICAL)

Lane FDFIX1. STATIC+STUB only: `bash -n`, stubbed-gate invocations that STOP at the disk gate or die at a logging `rm` shim, grep proofs. The build path was NEVER executed (no rsync/patch/make/EDK2/cp ran for real; every dangerous tool in stub PATH was a scratch shim logging to `tmp/phase-fdfix1/` and exiting 9). No QEMU/emulation, no EDK2 build/pack. Scratch only `tmp/phase-fdfix1/`, removed by the harness each run and verified absent at lane end.

Live sha256 BEFORE edit: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` — MATCHES expected (314 lines, 21520 B). Live sha256 AFTER fix: `ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8` (342 lines, 23504 B). The old sha `f047066b…5695e` is superseded: push/build lanes must re-pin to `ecb0eca0…ea8f8`; `scripts/test-fdscript1.py` (pinning the old sha and the DEFECT-1/2 absences) is superseded by `scripts/test-fdfix1.py`. Historical FD12/FD16-era tmp/work copies are unaffected (they are copies of the old text, made before this edit).

## Per-defect fixes (before -> after)

| ID | Sev | Before (FDSCRIPT1) | After (new lines) |
|---|---|---|---|
| DEFECT-1 disk gate | MEDIUM | absent: no `7441920000`, no `df` | L66-75: `DISK_MIN=7441920000`; `disk_avail() { df -B1 "$ROOT" 2>/dev/null \| awk 'NR==2 {print $4}'; }`; `is_uint() { [[ "$1" =~ ^[0-9]+$ ]]; }`; `_avail="$(disk_avail \|\| true)"`; non-numeric -> `DISK-GATE-STOP: avail not numeric: '$_avail' (gate_B=$DISK_MIN)` exit 3 (L72); `< DISK_MIN` -> `DISK-GATE-STOP: avail_B=$_avail < gate_B=$DISK_MIN` exit 3 (L73); pass echoes `DISK-GATE-PASS avail_B=$_avail gate_B=$DISK_MIN` (L74). Idiom mirrors `build-fd14.sh` L22/L36-37/L75-77 (FUZZFIX6), plus `\|\| true` so a failing/garbage `df` still reaches the quoted STOP instead of dying silently under `set -e`. |
| DEFECT-2 parallelism | MEDIUM | L304 old: `-t CLANGPDB -n 4` hardcoded, no env knob | L331: `-t CLANGPDB -n "${FD_JOBS:-2}" \` (decision below). |
| DEFECT-3 feed assert | LOW | L135 old: GenFw `-f` only; any `MU_EDK2_DIR` accepted | L148: `[ -x "$MU_EDK2_DIR/BaseTools/Source/C/bin/GenFw" ] \|\| fail "GenFw not executable ..."`; L149-152: basename (trailing-slash stripped, bash `${_mu_name##*/}`, no new external dep) must equal `mu_basecore-8f10084c`, else `fail "MU_EDK2_DIR basename mismatch: ... (expected-name feed; set FD11_ALLOW_ANY_MU_EDK2_DIR=1 to bypass; name != commit provenance)"`. Override env name follows the existing `FD11_ALLOW_NO_HEAP2=1` precedent. |
| DEFECT-4 check mode | LOW | absent: any invocation past preflight commits to `rm -rf`+build | L172-178, after ALL preflight (disk gate, heap2 gate, patch/input/DWC3 checks, now ending L168) and before SCRATCH guard/`rm` (L181-184): `case "${1:-}" in --check) echo "CHECK PASS: ..."; echo "CHECK planned stack: ..."; echo "CHECK ONLY: no rm/cp/build performed"; exit 0;; esac`. No-arg invocation semantics unchanged. |
| DEFECT-5 output overwrite | LOW | old L311: direct `cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"` overwrites in place | L338-339: `cp "$FD" "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$"` then `mv "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$" "$ROOT/out/SILICIUM_UEFI-windows11.fd"`. Chosen over the spec's refuse-without-`FD_FORCE_OUT=1` alternative because it preserves valid-path overwrite semantics/outputs exactly (same final path, same sha/stat/echo lines L340-342); a mid-copy failure now leaves the previous final FD intact (temp dotfile may remain — accepted minimal limitation, no trap added). |
| NOTE-6 (doc only) | NOTE | FD14/15/16 divergence undocumented in header | L61-62 comment: FD14/15/16 deltas live in `scripts/build-fd14.sh` / tmp-copies, this script is the FD11/FD12 base. Comment only, zero behavior. |

### DEFECT-2 decision: `FD_JOBS` default 2 (not the audit's `:-4` example)

FDSCRIPT1 DEFECT-2 spec offered two forms (`FD_JOBS="${FD_JOBS:--n 4}"`-style default preserved, or `-n "${FD_JOBS:-4}"`; "wrappers set 2"). That leaves the canonical-alone default ambiguous against the audit's own verdict ("Script alone != J2-safe", "add ... job cap ... before any canonical-alone build"). Per lane instruction for ambiguous specs, the default is **2**: lane caps are J2 standing, FUZZFIX6/FD12BUILD tmp-copy precedent is EDK2 `-n 2`, and `MAKEFLAGS` does not cap EDK2 `build -n`. Historical canonical direct runs were `-n 4`; they are restored exactly by `FD_JOBS=4`. Wrappers that forced `-n 2` via tmp-copy edits become redundant (see reconciliation).

## Gate order proof

Disk gate L66-75 sits immediately after `ROOT=$PWD` (L65), before every copy/build/destructive step: first `rm -rf "$UEFI" "$WORK"` is L184, first `rsync -a` L186, EDK2 `build` L331 (harness asserts byte offsets gate < rm < rsync < build). Pre-gate external calls, quoted honestly: shebang `#!/usr/bin/env bash` (L1) and L64 `cd "$(dirname "$0")/.."` — `dirname` is the ONLY external command before the gate (`cd`/`[[`/`echo` are builtins); stub-log proof for the small/garbage cases shows first-words exactly `['dirname', 'df', 'awk']` and nothing else. No `cp`/`rm`/`rsync`/`patch`/`make`/`build` tool is reachable before the gate.

## Wrapper reconciliation (`scripts/build-fd14.sh`, NOT edited this lane)

Two anchors in the FD14 wrapper key on text this fix intentionally changes; both will fail closed (assert count != 1 / patch hunk mismatch) until the wrapper is updated in a follow-up lane. This is stated, not hidden:

1. Cap rep: `build-fd14.sh` L143 `rep('-t CLANGPDB -n 4', '-t CLANGPDB -n 2', "cap-n2")` — canonical count of `-t CLANGPDB -n 4` is now 0 (grep-proven), so `prepare_workcopy`/`tmp_edits` would assert-fail. Reconciliation: drop the cap-n2 rep (canonical `FD_JOBS:-2` default is already the J2 cap) and, for explicitness, export `FD_JOBS=2` when invoking the workcopy (its `env -u` list does not unset `FD_JOBS`, so an inherited value would otherwise pass through). The L141-142 cap-comment rep (`\nbuild -p ...`, count still 1) may stay or go.
2. Output rename: `build-fd14.sh` embedded fallback L118-119 reps the old 4-line block starting `cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"` (count now 0), and `patches/fd14-stack.patch` hunk 4 (L43-46) removes that same old `cp` line — its context no longer matches. Reconciliation: regenerate the patch hunk / fallback rep for the new two-line form (tmp `cp` to `.SILICIUM_UEFI-windows14.fd.tmp.$$` + `mv` to `SILICIUM_UEFI-windows14.fd`, then sha/stat/echo as before). Hunks 1-3 contexts (PATCH_HEAP vars, patch-missing gates, heap2 `fi` + xhci comment) are text-unchanged; only line offsets shifted, which `patch` handles. No patch was applied this lane (grep/count proof only, per caps).
3. Unaffected wrapper anchors, count 1 each: `cd "$(dirname "$0")/.."` root-pin rep, `SCRATCH="${FD11_SCRATCH:-...}"` rep, SCRATCH-guard rep, merged9-default rep. FD14's own independent disk gate (`build-fd14.sh` L295-299) is unchanged; the canonical gate now repeats inside the workcopy (double gate, harmless; a disk filling between wrapper gate and workcopy start now STOPs rc3 in the workcopy instead of mid-rsync).
4. FD12BUILD/FD16-era lanes used tmp-copy reps of the same `-n 4` and final-`cp` lines: their existing copies/artifacts are unaffected; future lanes copying the new canonical must update those anchors the same way (`FD_JOBS=2` env or default; redirect both tmp and `mv` destinations).

## Stub-test table (no build execution; `scripts/test-fdfix1.py`)

Stub PATH (scratch `tmp/phase-fdfix1_case/bin`, first in PATH): `df` stub (field-4 avail controlled), `dirname`/`awk` logging passthroughs to the real tools, and logging exit-9 shims for cp/rm/mv/mkdir/rsync/patch/iasl/make/build/python3/sha256sum/stat/git/find/dd/ln. Each run `timeout`-bounded inside the harness (15 s), `nice -n 10` ≤60 s total.

| Case | Setup | Result | Proof |
|---|---|---|---|
| (a) small free | df avail `12345`, invoke script bare | rc3, `DISK-GATE-STOP: avail_B=12345 < gate_B=7441920000` | stub log first-words `['dirname', 'df', 'awk']`; no cp/rm/rsync/patch/make/build/python3 called |
| (b) garbage df | df avail field `GARBAGE` | rc3, `DISK-GATE-STOP: avail not numeric: 'GARBAGE' (gate_B=7441920000)` (fail-closed) | same clean log; no forbidden tool |
| (c) big free | df avail `99999999999` + dummy preflight env in scratch (GenFw-x feed dir named `mu_basecore-8f10084c`, clang stub, src `a71.dsc`, 5 vendor files, stock file — all scratch dummies, exported vars win over `config/a71.env`) | `DISK-GATE-PASS`, then dies at first shim: rc9 | stub log first-words `['dirname', 'df', 'awk', 'rm']`; forbidden sequence exactly `['rm']`; no `BLOCKED:` preflight failure; real build never reached |
| (d) `--check` | big df + same dummy env, arg `--check` | rc0, `CHECK PASS` + planned stack (`-n 2` default shown) + `CHECK ONLY` | stub log `['dirname', 'df', 'awk']` only; exits before L181 guard/`rm` |
| static | `bash -n` | rc0 | sha pin `ecb0eca0…`, gate-order offsets, FD_JOBS/DEFECT-3/4/5 tokens, no uefi literal |

No LIMIT was needed: the script structure allowed safe (c) via dummy-env preflight + exit-9 shims.

## Behavior preservation (valid paths unchanged)

Diff stats: 314 -> 342 lines (+28 net: header comment 2, disk gate 10, DEFECT-3 5, DEFECT-4 block 10 incl. blank, atomic `mv` 1), 2 lines modified in place (build `-n` L331, final `cp` L338), no other line text changed. Patch stack order is identical (new L206 windows-acpi -> L214 mu-sister-sync -> L224 fv-trim-fix -> L230 moorea-fixed-acpi -> L233-236 memmap-msa/fwregions/reserved/reserved2 -> L239 gic-timer-fix -> L244 memmap-modem nonfatal -> L248 memmap-heap-fix -> L256 memmap-heap2-fix -> L263 xhci-input -> L270 dwc3-host LAST, vendor `cp -a` L309 unchanged). All `rm`/`cp` scopes identical to FDSCRIPT1 inventory except the final output (same `out/` destination, same-directory temp+rename); SCRATCH guards, rsync line, BootShim `make` line, exports (`WORKSPACE`/`EDK_TOOLS_PATH`/`PACKAGES_PATH` incl. feed basename asserted at L151), merged8 default, and final sha/stat/echo are untouched. Deliberate valid-path differences are exactly: (i) disk-gate PASS echo + STOP behavior, (ii) feed basename/`-x` assert (live config feed basename `mu_basecore-8f10084c` passes; bypass `FD11_ALLOW_ANY_MU_EDK2_DIR=1`), (iii) EDK2 jobs default 4 -> 2 (`FD_JOBS=4` restores; output FD content unaffected by job count), (iv) atomic output rename, (v) `--check` only when explicitly passed. Per FD12BUILD-AUDIT canonical chain, a valid run therefore performs the same steps and produces the same `out/SILICIUM_UEFI-windows11.fd` as before.

## Harness

`scripts/test-fdfix1.py` (stdlib): `bash -n` rc0, new-sha pin, gate tokens + gate<rm<rsync<build offsets, `FD_JOBS` grep + `-n 4` absence, DEFECT-3/4/5 token+order checks, no-uefi-literal, audit-token check, stub cases (a)-(d) above. `--seed`: audit copy in scratch with sha token flipped to zeros must FAIL rc1 (production audit untouched, seed copy removed with scratch).

| Run | Result | Log |
|---|---|---|
| `nice -n 10 timeout 60 python3 scripts/test-fdfix1.py` | PASS rc0 pre-cleanup | `logs/phase-fdfix1-harness.log` |
| `nice -n 10 timeout 60 python3 scripts/test-fdfix1.py --seed` | FAIL as required rc1 | `logs/phase-fdfix1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fdfix1-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fdfix1-seed-postclean.log` |
| evidence (`bash -n`, sha, gate/fix greps, wrapper anchor counts) | recorded | `logs/phase-fdfix1-evidence.log` |

Cleanup: harness removes `tmp/phase-fdfix1/` on every exit; lane end verifies absent (`logs/phase-fdfix1-cleanup.log`). Deliverables ONLY: `FDFIX1-AUDIT.md`, `scripts/test-fdfix1.py`, `logs/phase-fdfix1-*.log`, fixed `scripts/fd-build-windows11.sh`. Old `scripts/test-fdscript1.py` untouched (superseded). Wrapper `scripts/build-fd14.sh` and `patches/fd14-stack.patch` untouched (reconciliation above). No uefi writes added (none exist; literal absent), no other changes.
