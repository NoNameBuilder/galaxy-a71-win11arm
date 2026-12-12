#!/usr/bin/env bash
# FD14 builder (FD14SCRIPT): FD12 canonical stack + sec-dxe-trace (T01-T07)
# after heap-fix/heap2 + el3-cnt-enable (CNTFIX1 slot) + merged9 DSDT default.
# Works on COPIES only: live scripts/fd-build-windows11.sh and the Mu tree
# /home/signalss/a71/uefi are never edited. Workdir fixed scratch:
# tmp/phase-fd14script/ (build stage, inner scratch, pack work-dir).
# Stack mechanism: PRIMARY patches/fd14-stack.patch applied to the copied
# script when present at runtime; FALLBACK embedded python transforms below
# (identical insertions) when that file is absent. Merged9 substitution and
# FD12BUILD tmp-copy edits are embedded transforms with per-anchor asserts.
# Modes: (none)=full build+pack+verify, --dry-run, --check-only.
set -eu
# FUZZFIX6: fail closed rc1 (no rc127 leak) if a core command needed below
# is missing from PATH (dirname at ROOT resolution, df/awk disk gate, cp/...
# FUZZFIX26: command -v alone passes a sole non-executable PATH entry
# (permission-denied dump / bypass later); require regular + executable.
for _need in dirname df awk cp mkdir rm grep head cut tail cmp patch python3 bash; do
  _p=$(command -v "$_need" 2>/dev/null || true)
  if [ -z "$_p" ] || [ ! -f "$_p" ] || [ ! -x "$_p" ]; then
    echo "STOP CHECK_ONLY_FAIL required command missing: $_need" >&2; exit 1
  fi
done
unset _need _p
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
WORKDIR="$ROOT/tmp/phase-fd14script"
DISK_MIN=7441920000
FD_OUT="$ROOT/out/SILICIUM_UEFI-windows14.fd"
IMG_OUT="$ROOT/out/Mu-a71-boot14-fd14.img"
STACK_PATCH="${FD14_STACK_PATCH:-$ROOT/patches/fd14-stack.patch}"
STACK_MECH="unset"
SRC_TREE=""
MISSING=()

guard_workdir() {
  case "$WORKDIR" in
    "$ROOT"/tmp/phase-fd14script) ;;
    *) echo "STOP: unsafe WORKDIR $WORKDIR" >&2; exit 2 ;;
  esac
}
# FUZZFIX26: -P keeps one unwrapped line per filesystem (avail stays $4 on
# line 2 even for long device names that GNU df wraps without -P).
disk_avail() { df -P -B1 "$ROOT" 2>/dev/null | awk 'NR==2 {print $4}'; }
is_uint() { [[ "$1" =~ ^[0-9]+$ ]]; }
# FUZZFIX26: length-aware avail < DISK_MIN. Plain [ -lt ] overflows int64 on
# huge avail values (>9223372036854775807) and dumps "integer expected".
avail_lt_gate() {
  local a="$1" g="$DISK_MIN"
  while [ ${#a} -gt 1 ] && [ "${a#0}" != "$a" ]; do a="${a#0}"; done
  if [ ${#a} -ne ${#g} ]; then [ ${#a} -lt ${#g} ]; return; fi
  [[ "$a" < "$g" ]]
}
need_file() {
  if [ -f "$1" ]; then echo "PREREQ OK $1"; else echo "PREREQ MISSING $1"; MISSING+=("$1"); fi
}
need_cmd() {
  local _p; _p=$(command -v "$1" 2>/dev/null || true)
  if [ -n "$_p" ] && [ -f "$_p" ] && [ -x "$_p" ]; then echo "PREREQ OK cmd $1"; else echo "PREREQ MISSING cmd $1"; MISSING+=("cmd:$1"); fi
}
resolve_src_tree() {
  if [ -n "${MU_SILICIUM_SRC:-}" ]; then SRC_TREE="$MU_SILICIUM_SRC";
  elif [ -f "$ROOT/tmp/reference/mu-silicium/Platforms/Samsung/a71Pkg/a71.dsc" ]; then SRC_TREE="$ROOT/tmp/reference/mu-silicium";
  else SRC_TREE="/home/signalss/a71/uefi"; fi
  echo "SRC_TREE=$SRC_TREE"
}
prereq_check() {
  MISSING=()
  need_file "$ROOT/scripts/fd-build-windows11.sh"
  need_file "$ROOT/scripts/pack-bootimg.py"
  need_file "$ROOT/patches/sec-dxe-trace.patch"
  need_file "$ROOT/patches/el3-cnt-enable.patch"
  need_file "$ROOT/patches/memmap-heap-fix.patch"
  need_file "$ROOT/patches/memmap-heap2-fix.patch"
  need_file "$ROOT/patches/merged8-fixes.patch"
  need_file "$ROOT/acpi/merged9/a71-merged9.dsl"
  need_file "$ROOT/acpi/merged9/a71-merged9.aml"
  need_file "$ROOT/acpi/merged8/a71-merged8.dsl"
  need_file "$ROOT/config/a71.env"
  need_cmd patch; need_cmd python3; need_cmd iasl; need_cmd bash
  resolve_src_tree
  need_file "$SRC_TREE/Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
  need_file "$SRC_TREE/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
  if [ -f "$STACK_PATCH" ]; then
    STACK_MECH="patch-file:$STACK_PATCH"
  else
    STACK_MECH="embedded-fallback:python-transforms-identical-to-fd14-stack.patch"
  fi
  echo "STACK_MECH=$STACK_MECH"
  local avail; avail=$(disk_avail)
  echo "DISK avail_B=$avail gate_B=$DISK_MIN"
  is_uint "$avail" || { echo "STOP disk gate: avail not numeric: '$avail'" >&2; exit 3; }
  if avail_lt_gate "$avail"; then
    echo "PREREQ MISSING disk>=$DISK_MIN avail=$avail"; MISSING+=("disk>=$DISK_MIN")
  fi
}
report_missing() {
  echo "MISSING_PREREQS (${#MISSING[@]}):" >&2
  local m; for m in "${MISSING[@]}"; do echo "  MISSING $m" >&2; done
}

# Embedded fallback for patches/fd14-stack.patch (used only when absent):
# identical insertions (PATCH_TRACE/PATCH_CNT vars+gates, steps 9d/9e after
# the heap2 `fi` anchor, windows11->windows14 output rename).
embedded_fd14_stack() {
  python3 - "$1" 2>/dev/null <<'PYEOF'
import pathlib, sys
p = pathlib.Path(sys.argv[1]); t = p.read_text()
def rep(old, new, label):
    global t
    assert t.count(old) == 1, f"fallback anchor {label}: count={t.count(old)}"
    t = t.replace(old, new)
rep('PATCH_HEAP="$ROOT/patches/memmap-heap-fix.patch"',
    'PATCH_HEAP="$ROOT/patches/memmap-heap-fix.patch"\n'
    'PATCH_TRACE="$ROOT/patches/sec-dxe-trace.patch"\n'
    'PATCH_CNT="$ROOT/patches/el3-cnt-enable.patch"', "vars")
rep('[ -f "$PATCH_HEAP" ] || fail "patch missing: $PATCH_HEAP"',
    '[ -f "$PATCH_HEAP" ] || fail "patch missing: $PATCH_HEAP"\n'
    '[ -f "$PATCH_TRACE" ] || fail "patch missing: $PATCH_TRACE"\n'
    '[ -f "$PATCH_CNT" ] || fail "patch missing: $PATCH_CNT"', "gates")
anchor = '  echo "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1 dry testing only (backward-compat override, never a real build)"\nfi\n'
block = anchor + (
 '# 9d. FD14 SEC->DxeCore trace (TRACEPATCH1-AUDIT.md T01-T07): immediately\n'
 '# after heap-fix/heap2, before xhci-input. FD14 outputs per existing\n'
 '# windows11 naming pattern: out/SILICIUM_UEFI-windows14.fd, packed\n'
 '# (separate pack-bootimg.py step) as out/Mu-a71-boot14-fd14.img.\n'
 'apply_patch sec-dxe-trace "$PATCH_TRACE" "Silicon/Silicium/SiliciumPkg/Sec/Sec.c" fatal\n'
 'grep -q "T01 SEC heap-found" "$UEFI/Silicon/Silicium/SiliciumPkg/Sec/Sec.c" || fail "sec-dxe-trace: T01 SEC heap-found missing in Sec.c"\n'
 'grep -q "T07 pre-MemoryBaseAddress" "$UEFI/Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c" || fail "sec-dxe-trace: T07 pre-MemoryBaseAddress missing in DxeMain.c"\n'
 '# 9e. FD14 EL3-counter enable (CNTFIX1-AUDIT.md): file-disjoint from the\n'
 '# FD12 stack, order vs stack irrelevant, must be present before compile.\n'
 'apply_patch el3-cnt-enable "$PATCH_CNT" "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S" fatal\n'
 'grep -q "cnthctl_el2" "$UEFI/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S" || fail "el3-cnt-enable: cnthctl_el2 missing in PlatformHelper.S"\n')
rep(anchor, block, "9d9e-after-heap2-fi")
rep('cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"\nsha256sum "$ROOT/out/SILICIUM_UEFI-windows11.fd"\nstat -c \'size %s\' "$ROOT/out/SILICIUM_UEFI-windows11.fd"\necho "Windows FD v11: out/SILICIUM_UEFI-windows11.fd"',
    'cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows14.fd"\nsha256sum "$ROOT/out/SILICIUM_UEFI-windows14.fd"\nstat -c \'size %s\' "$ROOT/out/SILICIUM_UEFI-windows14.fd"\necho "Windows FD v14: out/SILICIUM_UEFI-windows14.fd"', "output-rename")
p.write_text(t); print("embedded_fd14_stack applied")
PYEOF
}

# Merged9 default substitution + FD12BUILD tmp-copy edits (quoted method:
# ROOT pin, SCRATCH re-guard, EDK2 -n 2 cap). Final-cp edit of FD12BUILD is
# NOT taken: windows14.fd is a new name, canonical windows11.fd untouched.
tmp_edits() {
  python3 - "$1" "$ROOT" 2>/dev/null <<'PYEOF'
import pathlib, sys
p = pathlib.Path(sys.argv[1]); root = sys.argv[2]; t = p.read_text()
def rep(old, new, label):
    global t
    assert t.count(old) == 1, f"tmp-edit anchor {label}: count={t.count(old)}"
    t = t.replace(old, new)
rep(':-$ROOT/acpi/merged8/a71-merged8.dsl', ':-$ROOT/acpi/merged9/a71-merged9.dsl', "merged9-default")
rep('cd "$(dirname "$0")/.."', f'cd "{root}"', "root-pin")
rep('SCRATCH="${FD11_SCRATCH:-$ROOT/tmp/phase-fd11}"',
    'SCRATCH="$ROOT/tmp/phase-fd14script/build-scratch"', "scratch")
rep('case "$SCRATCH" in "$ROOT"/tmp/phase-fd11|"$ROOT"/tmp/phase-fd11/*|"$ROOT"/tmp/phase-fd11prep|"$ROOT"/tmp/phase-fd11prep/*) ;; *) fail "unsafe SCRATCH path: $SCRATCH";; esac',
    'case "$SCRATCH" in "$ROOT"/tmp/phase-fd14script/build-scratch|"$ROOT"/tmp/phase-fd14script/build-scratch/*) ;; *) fail "unsafe SCRATCH path: $SCRATCH";; esac', "scratch-guard")
rep('\nbuild -p Platforms/Samsung/a71Pkg/a71.dsc',
    '\n# FD14SCRIPT cap: EDK2 -n 2 (canonical jobs cap ignores MAKEFLAGS)\nbuild -p Platforms/Samsung/a71Pkg/a71.dsc', "cap-comment")
# FUZZFIX26: FDFIX1 canonical spells the cap -n "${FD_JOBS:-2}"; legacy -n 4.
if '-t CLANGPDB -n "${FD_JOBS:-2}"' in t:
    rep('-t CLANGPDB -n "${FD_JOBS:-2}"', '-t CLANGPDB -n 2', "cap-fd_jobs")
else:
    rep('-t CLANGPDB -n 4', '-t CLANGPDB -n 2', "cap-n2")
p.write_text(t); print("tmp_edits applied (merged9+ROOT-pins+scratch-guard+-n 2)")
PYEOF
}

# Copy live script into $1/stage layout; fd14-stack via patch file or
# embedded fallback; then merged9/tmp edits; bash -n. Echoes work copy path.
prepare_workcopy() {
  local stage="$1" dest="$1/scripts/fd-build-windows11.sh"
  mkdir -p "$1/scripts"
  cp "$ROOT/scripts/fd-build-windows11.sh" "$dest" 2>/dev/null \
    || { echo "CHECK_ONLY_FAIL cp failed: $ROOT/scripts/fd-build-windows11.sh" >&2; return 1; }
  # FUZZFIX26: FDFIX1 canonical copies windows11.fd atomically (cp to
  # .tmp.$$ + mv); shipped fd14-stack.patch and the embedded rename expect
  # the legacy single-cp block. Normalize the scratch copy only (live
  # canonical and patch file untouched); absent block leaves the later
  # clean stack-patch dry-run failure.
  python3 - "$dest" 2>/dev/null <<'PYEOF' || true
import pathlib, sys
p = pathlib.Path(sys.argv[1]); t = p.read_text()
old = 'cp "$FD" "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$"\nmv "$ROOT/out/.SILICIUM_UEFI-windows11.fd.tmp.$$" "$ROOT/out/SILICIUM_UEFI-windows11.fd"'
if t.count(old) == 1:
    p.write_text(t.replace(old, 'cp "$FD" "$ROOT/out/SILICIUM_UEFI-windows11.fd"'))
PYEOF
  if [ -f "$STACK_PATCH" ]; then
    [ -s "$STACK_PATCH" ] \
      || { echo "CHECK_ONLY_FAIL stack-patch empty: $STACK_PATCH" >&2; return 1; }
    patch --batch --dry-run -p1 -d "$1" -i "$STACK_PATCH" >/dev/null 2>&1 \
      || { echo "CHECK_ONLY_FAIL stack-patch dry-run failed: $STACK_PATCH" >&2; return 1; }
    patch --batch -p1 -d "$1" -i "$STACK_PATCH" 2>/dev/null \
      || { echo "CHECK_ONLY_FAIL stack-patch apply failed: $STACK_PATCH" >&2; return 1; }
    echo "STACK_MECH=patch-file applied: $STACK_PATCH"
  else
    embedded_fd14_stack "$dest" \
      || { echo "CHECK_ONLY_FAIL embedded-fallback failed" >&2; return 1; }
    echo "STACK_MECH=embedded-fallback applied"
  fi
  tmp_edits "$dest" \
    || { echo "CHECK_ONLY_FAIL tmp-edits failed" >&2; return 1; }
  bash -n "$dest" && echo "bash -n ok: $dest"
  printf '%s\n' "$dest"
}

line_of() { grep -n "$1" "$2" | head -1 | cut -d: -f1; }
check_only() {
  guard_workdir
  prereq_check
  if [ "${#MISSING[@]}" -ne 0 ]; then report_missing; exit 2; fi
  local checkdir="$WORKDIR/check" stage="$WORKDIR/check/stage"
  rm -rf "$checkdir"; mkdir -p "$checkdir"
  local workcopy_raw workcopy
  workcopy_raw=$(prepare_workcopy "$stage") \
    || { echo "CHECK_ONLY_FAIL prepare-workcopy failed" >&2; exit 1; }
  workcopy=$(printf '%s\n' "$workcopy_raw" | tail -1)
  [ -f "$workcopy" ] || { echo "CHECK_ONLY_FAIL workcopy missing: $workcopy" >&2; exit 1; }
  echo "WORKCOPY=$workcopy"
  local l_heap2 l_trace l_cnt l_xhci
  l_heap2=$(line_of 'apply_patch memmap-heap2-fix' "$workcopy")
  l_trace=$(line_of 'apply_patch sec-dxe-trace' "$workcopy")
  l_cnt=$(line_of 'apply_patch el3-cnt-enable' "$workcopy")
  l_xhci=$(line_of 'apply_patch xhci-input' "$workcopy")
  echo "ORDER heap2=$l_heap2 trace=$l_trace cnt=$l_cnt xhci=$l_xhci"
  if ! is_uint "$l_heap2" || ! is_uint "$l_trace" || ! is_uint "$l_cnt" || ! is_uint "$l_xhci"; then
    echo "CHECK_ONLY_FAIL stack order heap2<trace<cnt<xhci violated" >&2; exit 1
  fi
  [ "$l_heap2" -lt "$l_trace" ] && [ "$l_trace" -lt "$l_cnt" ] && [ "$l_cnt" -lt "$l_xhci" ] \
    || { echo "CHECK_ONLY_FAIL stack order heap2<trace<cnt<xhci violated" >&2; exit 1; }
  grep -q 'acpi/merged9/a71-merged9.dsl' "$workcopy" || { echo "CHECK_ONLY_FAIL merged9 default missing" >&2; exit 1; }
  grep -q 'SILICIUM_UEFI-windows14.fd' "$workcopy" || { echo "CHECK_ONLY_FAIL windows14 output missing" >&2; exit 1; }
  # Apply trace+cnt patches to scratch copies of the uefi source files only.
  local tree="$checkdir/uefi-src" rel src_missing=""
  mkdir -p "$tree"
  for rel in \
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c" \
    "Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c" \
    "Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c" \
    "Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c" \
    "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"; do
    [ -f "$SRC_TREE/$rel" ] || src_missing="$src_missing $SRC_TREE/$rel"
  done
  [ -z "$src_missing" ] \
    || { echo "CHECK_ONLY_FAIL SRC incomplete, missing:$src_missing" >&2; exit 1; }
  for rel in \
    "Silicon/Silicium/SiliciumPkg/Sec/Sec.c" \
    "Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c" \
    "Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c" \
    "Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c" \
    "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"; do
    mkdir -p "$tree/$(dirname "$rel")"
    cp "$SRC_TREE/$rel" "$tree/$rel" 2>/dev/null \
      || { echo "CHECK_ONLY_FAIL SRC copy failed $rel" >&2; exit 1; }
  done
  patch --batch -p1 -d "$tree" -i "$ROOT/patches/sec-dxe-trace.patch" 2>/dev/null \
    || { echo "CHECK_ONLY_FAIL sec-dxe-trace.patch apply" >&2; exit 1; }
  patch --batch -p1 -d "$tree" -i "$ROOT/patches/el3-cnt-enable.patch" 2>/dev/null \
    || { echo "CHECK_ONLY_FAIL el3-cnt-enable.patch apply" >&2; exit 1; }
  local tok
  for tok in "T01 SEC heap-found" "T02 SEC DxeCore-load start" "T03 SEC DxeCore-load end" \
             "T04 DxeCore entry" "T05 GCD init start" "T06 GCD add-loop end" \
             "T07 pre-MemoryBaseAddress" "cnthctl_el2" "cntfrq_el0"; do
    grep -rq "$tok" "$tree" || { echo "CHECK_ONLY_FAIL token missing: $tok" >&2; exit 1; }
    echo "TOKEN OK $tok"
  done
  # merged9 == merged8 + merged8-fixes.patch (MERGED9 method, scratch copy).
  local mtree="$checkdir/merged9-tree"
  mkdir -p "$mtree/acpi/merged8"; cp "$ROOT/acpi/merged8/a71-merged8.dsl" "$mtree/acpi/merged8/a71-merged8.dsl"
  patch --batch -p1 -d "$mtree" -i "$ROOT/patches/merged8-fixes.patch" 2>/dev/null \
    || { echo "CHECK_ONLY_FAIL merged8-fixes.patch apply" >&2; exit 1; }
  cmp "$mtree/acpi/merged8/a71-merged8.dsl" "$ROOT/acpi/merged9/a71-merged9.dsl" \
    || { echo "CHECK_ONLY_FAIL merged9 != merged8+fixes" >&2; exit 1; }
  echo "MERGED9_PATCHED_EQUALS_MERGED9=True"
  echo "CHECK_ONLY_PASS"
}

dry_run() {
  guard_workdir
  echo "FD14SCRIPT --dry-run (no build, no writes beyond this output)"
  echo "STEP 1 disk gate: df avail >= $DISK_MIN else build STOP rc3"
  echo "STEP 2 prerequisite checks (patch files, merged9 AML/DSL, config, cmds, disk)"
  echo "STEP 3 copy scripts/fd-build-windows11.sh -> \$WORKDIR stage work copy (live never edited)"
  echo "STEP 4 apply FD14 stack to copy: STACK_MECH primary=$STACK_PATCH else embedded fallback"
  echo "      sec-dxe-trace after heap-fix/heap2 anchor; el3-cnt-enable at CNTFIX1 slot (after trace, pre-compile); merged9 default acpi/merged9/a71-merged9.dsl"
  echo "STEP 5 tmp-copy edits: ROOT pin, SCRATCH=\$ROOT/tmp/phase-fd14script/build-scratch + guard, EDK2 -n 2 cap comment"
  echo "STEP 6 export MAKEFLAGS=-j2; nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES bash <workcopy>  # MODE-A symlink feed via config/a71.env, untouched"
  echo "STEP 7 pack: python3 scripts/pack-bootimg.py --fd $FD_OUT --out $IMG_OUT --work-dir $WORKDIR/work-pack"
  echo "STEP 8 verify embedded==FD (zlib wbits31, kernel_size@8, BootShim464+FD), descriptor+heap parse (FD12BUILD method), print sha256+size"
  prereq_check
  if [ "${#MISSING[@]}" -ne 0 ]; then report_missing; echo "DRY_RUN_RC2"; exit 2; fi
  echo "DRY_RUN_OK prereqs present, stack_mech=$STACK_MECH"
}

verify_fd_img() {
  # FD12BUILD verify method quoted: embedded_fd (kernel_size <I@8, kern=
  # img[2048:2048+ksize], zlib.decompressobj(31)); parse_descs stride
  # 0x48=72B from "SEC DEBUG/LOG" (Name[32]+Addr/Len u64, stop empty/zero-len);
  # source 8-field regex on built-tree MemoryMapLib.c.
  python3 - "$FD_OUT" "$IMG_OUT" "$WORKDIR/build-scratch/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c" <<'PYEOF'
import hashlib, pathlib, re, struct, sys, zlib
fd_p, img_p, mm_p = map(pathlib.Path, sys.argv[1:4])
fd = fd_p.read_bytes(); img = img_p.read_bytes()
ksize = struct.unpack_from("<I", img, 8)[0]
d = zlib.decompressobj(31); plain = d.decompress(img[2048:2048 + ksize])
emb_ok = d.eof and plain.endswith(fd) and len(plain) > len(fd)
print(f"embedded_byte_equal={emb_ok} gzip_eof={d.eof}")
i = fd.find(b"SEC DEBUG/LOG\x00"); assert i >= 0, "SEC DEBUG/LOG not found"
descs, off = [], i
while off + 72 <= len(fd):
    name = fd[off:off + 32].split(b"\x00")[0].decode(errors="replace")
    addr, ln = struct.unpack_from("<QQ", fd, off + 32)
    if not name or ln == 0: break
    descs.append((name, addr, ln)); off += 72
src = mm_p.read_text(errors="ignore")
src_count = len(re.findall(r'\{\s*"[^"]+",\s*0x[0-9A-Fa-f]+,\s*0x[0-9A-Fa-f]+', src))
heap = [x for x in descs if x[0] == "DXE Heap"]
print(f"descriptor_count={len(descs)} source_count={src_count}")
print(f"heap_exact={[(hex(a), hex(l)) for _, a, l in heap]}")
print(f"upper_present={any(x[0] == 'DXE Heap Upper' for x in descs)}")
ok = emb_ok and len(descs) == 89 and src_count == 89 and len(heap) == 1 \
    and heap[0][1] == 0x9A917000 and heap[0][2] == 0x012E9000
print(f"VERIFY_PASS={ok}")
sys.exit(0 if ok else 1)
PYEOF
}

build_all() {
  guard_workdir
  local avail; avail=$(disk_avail)
  echo "DISK avail_B=$avail gate_B=$DISK_MIN"
  is_uint "$avail" || { echo "STOP disk gate: avail not numeric: '$avail'" >&2; exit 3; }
  if avail_lt_gate "$avail"; then
    echo "STOP disk gate: avail $avail < $DISK_MIN" >&2; exit 3
  fi
  prereq_check
  if [ "${#MISSING[@]}" -ne 0 ]; then report_missing; exit 2; fi
  rm -rf "$WORKDIR/stage" "$WORKDIR/build-scratch" "$WORKDIR/work-pack"
  mkdir -p "$WORKDIR"
  local workcopy_raw workcopy
  workcopy_raw=$(prepare_workcopy "$WORKDIR/stage") \
    || { echo "BUILD_FAILED CHECK_ONLY_FAIL prepare-workcopy failed" >&2; exit 1; }
  workcopy=$(printf '%s\n' "$workcopy_raw" | tail -1)
  [ -f "$workcopy" ] || { echo "BUILD_FAILED workcopy missing: $workcopy" >&2; exit 1; }
  echo "WORKCOPY=$workcopy"
  export MAKEFLAGS=-j2
  echo "BUILD_CMD MAKEFLAGS=-j2 nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES bash $workcopy"
  if ! nice -n 10 env -u MERGED8_DSDT -u MERGED7_DSDT -u MERGED6_DSDT \
      -u FD11_ALLOW_NO_HEAP2 -u FD11_SCRATCH -u FD_BUILD_TYPE \
      -u MU_EDK2_DIR -u EDK_TOOLS_PATH -u PACKAGES_PATH -u UNIXNU_PACKAGES \
      bash "$workcopy"; then
    echo "BUILD_FAILED rc=$?" >&2; exit 1
  fi
  [ -f "$FD_OUT" ] || { echo "BUILD_FAILED FD missing: $FD_OUT" >&2; exit 1; }
  sha256sum "$FD_OUT"; stat -c 'size %s' "$FD_OUT"
  nice -n 10 python3 "$ROOT/scripts/pack-bootimg.py" --fd "$FD_OUT" \
    --out "$IMG_OUT" --work-dir "$WORKDIR/work-pack"
  sha256sum "$IMG_OUT"; stat -c 'size %s' "$IMG_OUT"
  verify_fd_img
  echo "FD14_BUILD_PASS fd=$FD_OUT img=$IMG_OUT"
}

case "${1:-build}" in
  --dry-run) dry_run ;;
  --check-only) check_only ;;
  build|"") build_all ;;
  -h|--help) echo "usage: $0 [--dry-run|--check-only]" ;;
  *) echo "unknown mode: $1 (want --dry-run|--check-only|build)" >&2; exit 2 ;;
esac
