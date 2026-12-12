# FDSCRIPT1 audit — STATIC safety audit of `scripts/fd-build-windows11.sh`: DEFECTS-NAMED (no CRITICAL, no uefi writes)

Lane FDSCRIPT1. Static only: full text read + `bash -n` + token greps (`logs/phase-fdscript1-evidence.log`). Audited script NEVER executed (no build path, no dry-run — see D4: no such mode exists to run). No edits to script. Scratch `tmp/phase-fdscript1/` only, deleted at end verified absent. Python stdlib harness `nice -n 10`.

Live sha256 actual: `f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e` (21520 B, 314 lines) — MATCHES expected. `bash -n` rc=0.

**uefi-write ops in script text: NONE.** No literal `/home/signalss/a71/uefi` in script; that tree is only a config-supplied rsync SOURCE (var name `MU_SILICIUM_SRC` below), read via `rsync -a ... "$SRC/" "$UEFI/"` (L159) into scratch. CRITICAL finding: none.

## Dimension table

| # | Dimension | Verdict | Evidence (line quotes) |
|---|---|---|---|
| 1 | Syntax / `set -euo pipefail` | PASS | L61 `set -euo pipefail`; `bash -n` rc0. Unguarded failures abort via `fail()` L104 `fail() { echo "BLOCKED: $*"; exit 1; }` and `set -e`. Intentional exceptions only: nonfatal modem L217 (`apply_patch memmap-modem ... nonfatal`, cleanup L174 `|| true`), `git log` fallback L302 `|| echo 0`, explicit `\|\| fail` guards L263, L306. `-u` safe: guarded expansions `${UNIXNU_PACKAGES:+...}` L298, `${FD11_ALLOW_NO_HEAP2:-}` L109. NOTE: no CHECK_ONLY/dry-run/help mode (grep: only `$1` is function-local L163) → D4. |
| 2 | Disk gate | FAIL (DEFECT-1) | ABSENT: no `7441920000`, no `DISK_MIN`, no `df` in canonical script (grep proof in evidence log). Standard used by `scripts/build-fd14.sh` L22 `DISK_MIN=7441920000`, enforced L295-299 `STOP disk gate ... exit 3`; FD12/FD16 lanes gate ≥7441920000 pre-build. Canonical alone starts rsync+build (L157-159, L304) with zero free-space check → disk-full mid-build risk, scratch corruption only. |
| 3 | Parallelism gotcha | FAIL (DEFECT-2) | L304 `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b "${FD_BUILD_TYPE:-DEBUG}" -t CLANGPDB -n 4 \` hardcoded; no `-n 2`, no `MAKEFLAGS` token in canonical. Per FD12BUILD-AUDIT L111: canonical `-n 4` ignores `MAKEFLAGS`. `MAKEFLAGS=-j2` would only cap BootShim `make` L293, not EDK2. Tmp-copy `-n 2` path ABSENT in canonical; carried by wrappers/tmp-copies: FD12BUILD tmp edits L111-112, `build-fd14.sh` L142-143 `rep('-t CLANGPDB -n 4', '-t CLANGPDB -n 2', "cap-n2")`. **Script alone != J2-safe.** No env override for job count. |
| 4 | Feed safety | PASS destructive / NOTE assert (DEFECT-3) | Resolution: config loader L87-93, gates L134 `[ -n "${MU_EDK2_DIR:-}" ] \|\| fail ...`, L135 GenFw exists, exports L296 `EDK_TOOLS_PATH="$MU_EDK2_DIR/BaseTools"`, L298 `PACKAGES_PATH=...:$MU_EDK2_DIR:...`, L300 PATH. Script contains NO `mu_basecore-8f10084c` literal (grep False) — expected-name symlink preserved only via config value (live: basename `mu_basecore-8f10084c`, islink True, realpath basename `mu_basecore-89034cbb`, FD12 SR2/SR3). NO `board.toml`, NO `ln -s`, NO rm/repoint of feed (grep False all). NOTE: no basename/symlink/HEAD assert — silently accepts any `MU_EDK2_DIR` with a GenFw file; name≠commit caveat (FD12 SR3) means basename assert catches repoint accidents only, not commit identity. `PACKAGES_PATH` L298 lists `$UEFI` root first and feed later (dual-root; MODE-A lanes verified single-root from build-log token, script itself does not enforce Gate 8). Feed-safety relies on EDK2 confining writes to `WORKSPACE=$UEFI` scratch + `CONF_PATH` scratch (L295-297), measured untouched in FD12/FD16 lanes — not script-enforced read-only. |
| 5 | Destructive ops inventory | PASS (1 LOW note D5) | Complete inventory below. All `rm`/`cp` targets scratch-contained except final FD `cp` to repo `out/` (L311, intended output, overwrites prior canonical FD). No `mv`, no `dd`, no `cp --force` (`cp -a` L282 overwrites same-name files inside scratch only). No writes to `/home/signalss/a71/uefi` originals. |
| 6 | Patch stack vs FD16 actual | NOTE divergence (FAIL as FD16 recipe) | Canonical stack order (all `fatal` except modem): L179 windows-acpi → L187 mu-sister-sync → L197 fv-trim-fix → L203 moorea-fixed-acpi → L206 memmap-msa → L207 memmap-fwregions → L208 memmap-reserved → L209 memmap-reserved2 → L212 gic-timer-fix → L217 memmap-modem (nonfatal) → L221 memmap-heap-fix (assert L222 `{"DXE Heap", 0x9A917000`) → L229 memmap-heap2-fix (gated L109-111, L228-232) → L236 xhci-input → L243 dwc3-host LAST, vendor staging L282 `cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"` + recheck L283-290. So heap-fix, heap2, dwc3 vendor staging PRESENT in canonical. ABSENT (grep False all): `el3-cnt-enable`, `merged9`, `sec-dxe-trace`, `fd14-stack`, `PATCH_CNT`, `PATCH_TRACE`. Default DSDT is merged8 L99 `...:-$ROOT/acpi/merged8/a71-merged8.dsl}}}` (per `patches/fd11-defaults.patch` on disk, itself never applied by script — records merged6→merged8 default + heap2-landed, already reflected live). FD16 actual (FD16BUILD-AUDIT L26-31): canonical FD12 stack + `fd14-stack.patch` copy-only changes + el3-cnt-enable on scratch copy + merged9 DSL default + heap-fix/heap2, trace stripped, all via tmp-copies/wrappers (`build-fd14.sh` carries fd14-stack mechanism L7/L25, merged9 default L135, trace+cnt L98-116 — FD16 stripped trace from its copy). **Honest divergence: script is FD12-era (FD11) base; FD14/15/16 deltas live in wrappers/tmp-copies. Running canonical alone yields FD12-class FD (merged8 default), NOT FD16.** `sec-dxe-trace` correctly absent in both canonical and FD16. |
| 7 | XBL keeper | PASS | L132 `[ -n "${A71_STOCK_XBL:-}" ] \|\| fail "A71_STOCK_XBL unset..."`, L133 `[ -f "$A71_STOCK_XBL" ] \|\| fail`, sole use L275 `python3 scripts/extract-stock-drivers.py "$A71_STOCK_XBL" "$UEFI/Binaries/a71/QcomPkg/Drivers"` — input arg, output into scratch `$UEFI`. No write/redirection/`rm`/`cp` targeting XBL path in script. Live keeper (`tmp/stockxbl/xbl.elf` name-only here; config var `A71_STOCK_XBL`) exists 4194304 B. Downstream `extract-stock-drivers.py` internals out of scope this lane. |
| 8 | Env/secret hygiene | PASS / NOTE | Sourcing L87-93: `if [ -f config/a71.env ]; then while IFS='=' read -r k v; do case "$k" in ''\|'#'*) continue;; esac; [ -n "${!k:-}" ] && continue; export "$k=$v"; done < config/a71.env; fi` — already-exported vars win (L90), no `set -a`, no echo of values. Config var NAMES only (this audit): `A71_STOCK_XBL`, `MU_EDK2_DIR`, `MU_SILICIUM_SRC`, `A71_CLANG_BIN`. Script env names: `FD11_SCRATCH, FD11_VENDOR_DWC3, FD11_ALLOW_NO_HEAP2, MERGED8_DSDT, MERGED7_DSDT, MERGED6_DSDT, FD_BUILD_TYPE, UNIXNU_PACKAGES`. Fail messages print paths (L133, L135) — paths already public in FD12/FD16 audits, no secret-named vars present. NOTE (not counted): loader does not validate `k` is a shell identifier / strip inline comments or quotes; invalid `k` makes `export` fail closed under `set -e`. |

## Destructive-ops inventory (complete, grep-proven)

| Line | Op | Quoted | Target scope |
|---|---|---|---|
| 157 | `rm -rf` | `rm -rf "$UEFI" "$WORK"` | Scratch only, pre-guarded L154-156 (`case "$SCRATCH" in "$ROOT"/tmp/phase-fd11\|.../phase-fd11prep...`) + L155/L156 exact `$SCRATCH/uefi`, `$SCRATCH/work`. `SCRATCH` default L64 `$ROOT/tmp/phase-fd11`, env-overridable but guard-constrained. |
| 174 | `find -delete` | `find "$UEFI/.../MemoryMapLib" \( -name '*.rej' -o -name '*.orig' \) -delete 2>/dev/null \|\| true` | Scratch tree, `.rej/.orig` only, nonfatal path only. |
| 257 | `rm -f` | `rm -f "$MOOREA_DIR/CSRT.aml" "$MOOREA_DIR/MCFG.aml"` | Scratch `$UEFI/Silicium-ACPI/.../Moorea` (L252). |
| 292 | `rm -f` | `rm -f "$UEFI/BootShim/BootShim.elf" "$UEFI/BootShim/BootShim.bin"` | Scratch. |
| 255 | `cp` ×7 | `cp "$MOOREA_FIXED/$t.aml" "$MOOREA_DIR/$t.aml"` | Repo `acpi/moorea-fixed` (read) → scratch (write). |
| 266 | `cp` | `cp "$SCRATCH/DSDT.aml" "$UEFI/Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml"` | Scratch→scratch (iasl output L263). |
| 272 | `cp` | `cp "$MU_EDK2_DIR/BaseTools/Conf/$n.template" "$CONF/$n.txt"` (only if missing) | Feed template (read) → scratch `CONF`. |
| 282 | `cp -a` (overwrite) | `cp -a "$FD11_VENDOR_DWC3"/. "$UEFI/Binaries/"` | Repo vendor staging (read) → scratch; overwrites same-name scratch files only. Comment L278-279 asserts extract writes no `Xhci*` files. |
| 311 | `cp` | `cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"` | Scratch FD → repo `out/` (intended output; overwrites prior file — D5). |
| 159 | `rsync -a` | `rsync -a --exclude Build --exclude .git --exclude __pycache__ "$SRC/" "$UEFI/"` | `$SRC` (default `$ROOT/tmp/reference/mu-silicium` L138; config may point at originals tree) READ → scratch write. Originals never written by this line. |
| 166 | `patch` | `patch --batch -p1 -d "$UEFI" -i "$pf"` | Scratch tree only (all `apply_patch` calls L179-243). |
| 263/275/293/304 | `iasl`/`extract`/`make`/`build` | `iasl -vw 6035 -p "$SCRATCH/DSDT" ...`; `python3 scripts/extract-stock-drivers.py "$A71_STOCK_XBL" "$UEFI/Binaries/..."`; `make -C "$UEFI/BootShim" ...`; EDK2 `build ... -n 4` | Outputs scratch-directed (`WORKSPACE`/`CONF_PATH` L295-297); EDK2 `PACKAGES_PATH` includes feed root read-resolve (see D#4 NOTE). |
| — | `mv` / `dd` / `cp --force` / `>` redir to files | ABSENT (grep `False`) | Only `2>/dev/null` stderr sinks L125, L131, L174, L302. |
| 158,265,269,310 | `mkdir -p` | `$SCRATCH`, `$UEFI/.../a71`, `$WORK/edk2-conf`, `$ROOT/out` | Scratch + repo `out/` only. |

## Defects named (spec for follow-up fix lane — NO edit applied this lane)

| ID | Sev | Lines | Defect | Minimal fix spec |
|---|---|---|---|---|
| DEFECT-1 | MEDIUM | absent (cf. `build-fd14.sh` L22, L295-299) | No disk-free gate; canonical alone can rsync+build into a full disk. | Add preflight before L157: `df -B1` avail ≥ `7441920000` else `fail`/exit 3 naming avail+threshold (mirror build-fd14.sh). |
| DEFECT-2 | MEDIUM | L304 | EDK2 `-n 4` hardcoded, ignores `MAKEFLAGS`/env; script alone not J2-safe under lane caps. | `FD_JOBS="${FD_JOBS:--n 4}"`-style env knob (default preserved) or `-n "${FD_JOBS:-4}"`; wrappers set 2. Never rely on `MAKEFLAGS` for EDK2. |
| DEFECT-3 | LOW | L134-135, L296-300 | Feed expected-name/symlink not asserted; any `MU_EDK2_DIR` with GenFw silently accepted (wrong/mixed feed risk). | Assert `basename "$MU_EDK2_DIR"` == `mu_basecore-8f10084c` (explicit override env to bypass) + GenFw `-x` not just `-f`. Note name≠commit (MODE-A SR3) — provenance still via build-log token. |
| DEFECT-4 | LOW | absent (whole script) | No check/dry-run mode; any invocation past preflight L104-151 commits to `rm -rf`+rsync+patch+build. No safe static validation entry point (this lane had to not run it). | Add `--check`-only early exit after preflight block (L151) printing PASS + planned stack, before L154 guard/`rm`. |
| DEFECT-5 | LOW | L310-312 | Final `cp` overwrites canonical `out/SILICIUM_UEFI-windows11.fd` in place, no backup/atomic rename; FD12/14/16 lanes avoided this via tmp-copy redirect. | Write `cp` to temp name in `out/` then `mv` rename, or refuse overwrite without `FD_FORCE_OUT=1`. |
| NOTE-6 | NOTE | L99, L179-243 | Patch-stack divergence vs FD16 (missing fd14-stack copy changes, el3-cnt-enable, merged9 default) — correct for FD11/FD12 base, trap if canonical mistaken for FD16 builder. | No code fix required here; document in header that FD14/15/16 deltas live in `build-fd14.sh`/tmp-copies, or fold FD16 stack into canonical in a dedicated lane. |

Counts: 5 defects (2 MEDIUM, 3 LOW) + 1 NOTE. CRITICAL: 0. uefi originals writes: 0.

## Verdict

**DEFECTS-NAMED** — safe against originals (copy-only scratch method, guarded `rm -rf`, no feed repoint/`board.toml`/`dd`/`mv`), but not safe to run bare under current lane caps: add disk gate (DEFECT-1) and job cap (DEFECT-2) before any canonical-alone build; feed assert / check-mode / output-overwrite are LOW hardening. Follow-up fix lane only; nothing edited here.

## Harness

`scripts/test-fdscript1.py` (stdlib): live `bash -n` rc0, pinned sha, L61 `set -euo pipefail`, disk-gate absence canon vs `7441920000` in build-fd14, `-n 4` present / `-n 2`+`MAKEFLAGS` absent canon vs `-n 2` in build-fd14, feed-name absence in script vs live symlink basename/realpath, no `board.toml`/`ln -s`/uefi-literal/`dd`/`mv`, rm-scope + cp tokens, XBL lines, patch-order indexes increasing + FD16 deltas absent, config var names, audit-token match. Seed `--seed`: audit copy in `tmp/phase-fdscript1/` with sha token flipped must FAIL rc1 (seed copy removed, production untouched).

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-fdscript1.py` | PASS rc0 pre-cleanup | `logs/phase-fdscript1-harness.log` |
| `python3 scripts/test-fdscript1.py --seed` | FAIL as required rc1 | `logs/phase-fdscript1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fdscript1-harness-postclean.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fdscript1-seed-postclean.log` |

Cleanup: `tmp/phase-fdscript1/` deleted entirely, verified absent (`logs/phase-fdscript1-cleanup.log`). Deliverables ONLY: `FDSCRIPT1-AUDIT.md`, `scripts/test-fdscript1.py`, `logs/phase-fdscript1-*.log`. Canonical script untouched. No builds, no QEMU, no script execution.
