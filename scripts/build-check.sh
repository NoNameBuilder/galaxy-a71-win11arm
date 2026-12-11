#!/usr/bin/env bash
# Host build-check for Mu-Silicium a71Pkg. Reports blockers honestly;
# never claims a build it did not run. ponytail: presence checks only,
# add `stuart_build` invocation once submodules are initialized.
set -u
cd "$(dirname "$0")/.."
fail=0

for t in git python3 aarch64-linux-gnu-gcc clang make iasl; do
  if command -v "$t" >/dev/null 2>&1; then echo "have  $t: $(command -v "$t")"
  else echo "miss  $t"; fail=1; fi
done

MU=tmp/reference/mu-silicium
if [ -n "${MU_SILICIUM_SRC:-}" ] && [ -f "$MU_SILICIUM_SRC/Platforms/Samsung/a71Pkg/a71.dsc" ]; then
  echo "have  mu-silicium via MU_SILICIUM_SRC: $MU_SILICIUM_SRC"
elif [ -d "$MU/.git" ]; then
  echo "mu-silicium @ $(git -C "$MU" rev-parse --short HEAD)"
  uninit=$(git -C "$MU" submodule status 2>/dev/null | grep -c '^-' || true)
  echo "uninitialized submodules: $uninit"
  if [ "$uninit" != "0" ]; then
    echo "BLOCKED: run: git -C $MU submodule update --init --recursive  (~5 GB, network)"
    echo "then:    python3 $MU/build_uefi.py -d a71   (upstream codename; hakios a71Pkg lives in hakios tree)"
    fail=1
  fi
else
  echo "BLOCKED: mu-silicium clone absent at $MU (see RESEARCH.md for commit)"
  fail=1
fi

# hakios a71Pkg presence (UEFI source of truth for this port).
# scripts/fd-build.sh copies MU_SILICIUM_SRC to tmp/fdbuild/uefi;
# a prebuilt FD from a previous run also counts as evidence.
PKG=tmp/fdbuild/uefi/Platforms/Samsung/a71Pkg/a71.dsc
FD=tmp/fdbuild/uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd
if [ -f "$PKG" ]; then echo "have  a71Pkg: $PKG"
else echo "miss  a71Pkg at $PKG (set MU_SILICIUM_SRC and run make fd-build)"; fail=1; fi
if [ -f "$FD" ]; then echo "have  FD: $FD ($(stat -c%s "$FD") bytes)"
else echo "miss  FD at $FD (run make fd-build with env set, see config/a71.env.example)"; fi

grep -q "ACPI tables" "$PKG" 2>/dev/null && \
  echo "NOTE  a71.dsc still comments out ACPI (\"not extracted yet\") — expected blocker #1"

exit $fail
