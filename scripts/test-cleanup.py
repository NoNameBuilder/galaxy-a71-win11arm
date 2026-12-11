#!/usr/bin/env python3
"""Cleanup harness (stdlib only).

Checks:
  deleted tracked == 0; out sha256 x2; tmp/stockxbl/xbl.elf exists;
  tmp total (sum file sizes) < EMBEDDED_BEFORE_BYTES.

Root override (seed / self-test):
  --root ROOT  overrides env CLEANUP_TEST_ROOT, which overrides
  default root = parent dir of this script's dir.
  Example seed (must FAIL, xbl.elf missing):
    CLEANUP_TEST_ROOT=tmp/phase-cleanup/seed-root python3 scripts/test-cleanup.py
  Also: --xbl-path PATH or env CLEANUP_XBL_PATH overrides xbl.elf location.
"""
import argparse
import hashlib
import os
import pathlib
import subprocess
import sys

EMBEDDED_BEFORE_BYTES = 4126837138  # walk file-size total of tmp/ at cleanup start (see CLEANUP-AUDIT.md)
EXPECTED_FD_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
EXPECTED_BOOT_IMG_SHA = "ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032"


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def walk_size(root: pathlib.Path) -> int:
    total = 0
    if not root.exists():
        return 0
    for dirpath, _dirnames, filenames in os.walk(root):
        for name in filenames:
            fp = pathlib.Path(dirpath) / name
            try:
                if fp.is_symlink():
                    continue
                total += fp.stat().st_size
            except OSError:
                continue
    return total


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None, help="repo root override (beats CLEANUP_TEST_ROOT)")
    ap.add_argument("--xbl-path", default=None, help="xbl.elf path override (beats CLEANUP_XBL_PATH)")
    args = ap.parse_args()

    default_root = pathlib.Path(__file__).resolve().parent.parent
    env_root = os.environ.get("CLEANUP_TEST_ROOT")
    root = pathlib.Path(args.root or env_root or default_root)
    if not root.is_absolute():
        root = (pathlib.Path.cwd() / root) if env_root or args.root else root
    env_xbl = os.environ.get("CLEANUP_XBL_PATH")
    xbl = pathlib.Path(args.xbl_path or env_xbl) if (args.xbl_path or env_xbl) else root / "tmp" / "stockxbl" / "xbl.elf"
    if xbl and not xbl.is_absolute():
        xbl = root / xbl

    failures = []

    def check(label, fn):
        try:
            fn()
            print(f"PASS {label}")
        except AssertionError as e:
            print(f"FAIL {label}: {e}")
            failures.append(label)
        except Exception as e:
            print(f"FAIL {label}: {type(e).__name__}: {e}")
            failures.append(label)

    def _deleted_tracked_zero():
        r = subprocess.run(["git", "-C", str(root), "ls-files", "--deleted"],
                           capture_output=True, text=True)
        deleted = [l for l in r.stdout.splitlines() if l.strip()]
        assert r.returncode == 0 and deleted == [], f"deleted-tracked={deleted} rc={r.returncode} err={r.stderr.strip()}"

    def _fd_sha():
        p = root / "out" / "SILICIUM_UEFI-windows10.fd"
        assert p.exists(), f"missing {p}"
        got = sha256(p)
        assert got == EXPECTED_FD_SHA, f"sha={got} want={EXPECTED_FD_SHA}"

    def _boot_sha():
        p = root / "out" / "Mu-a71-boot10.img"
        assert p.exists(), f"missing {p}"
        got = sha256(p)
        assert got == EXPECTED_BOOT_IMG_SHA, f"sha={got} want={EXPECTED_BOOT_IMG_SHA}"

    def _xbl_exists():
        assert xbl.exists(), f"missing xbl.elf at {xbl}"

    def _tmp_shrunk():
        total = walk_size(root / "tmp")
        assert total < EMBEDDED_BEFORE_BYTES, f"tmp_total={total} !< embedded_before={EMBEDDED_BEFORE_BYTES}"

    check("deleted-tracked==0", _deleted_tracked_zero)
    check("out/SILICIUM_UEFI-windows10.fd sha256", _fd_sha)
    check("out/Mu-a71-boot10.img sha256", _boot_sha)
    check("tmp/stockxbl/xbl.elf exists", _xbl_exists)
    check(f"tmp total < {EMBEDDED_BEFORE_BYTES}", _tmp_shrunk)

    print(f"RESULT {'FAIL' if failures else 'PASS'} failures={failures} root={root} xbl={xbl}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
