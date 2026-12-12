#!/usr/bin/env python3
"""wimlib directory-staging pipeline: apply WIM to a plain directory,
inject staged drivers into DriverStore, update the WIM in place.

Stdlib + subprocess (wimlib-imagex only). No NTFS mount is needed for
directory staging: `wimlib-imagex apply <wim> <index> <dir>` extracts to
a plain directory on any filesystem. The staged tree is then ready for
(a) a future ntfs-3g copy onto the Windows partition, or (b) recapture
into install.wim via `wimlib-imagex update` (add commands), which
Windows setup applies itself. This script never writes an NTFS volume
and never claims to: apply to a plain dir loses NTFS metadata/ACLs
(--no-acls directory extraction, see WIM-STAGE-AUDIT.md).

Subcommands:
  apply  --wim X --index N --out DIR
  inject --tree DIR --drivers DIR
  update --tree DIR --wim X [--index N] [--out-wim Y]
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def wimlib():
    exe = shutil.which("wimlib-imagex")
    if not exe:
        print("FAIL  missing tool: wimlib-imagex (install wimlib; "
              "directory staging needs wimlib-imagex apply/update)")
    return exe


def run(cmd, input_text=None):
    """Run cmd; capture when stdin is fed, else inherit (progress). True on exit 0."""
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    if input_text is None:
        r = subprocess.run([str(c) for c in cmd])
    else:
        r = subprocess.run([str(c) for c in cmd], input=input_text,
                           capture_output=True, text=True)
        out = ((r.stdout or "") + (r.stderr or "")).strip()
        if out:
            print(out[-3000:])
    if r.returncode != 0:
        print(f"FAIL  command failed ({r.returncode}): {cmd[0]} {cmd[1] if len(cmd) > 1 else ''}")
        return False
    return True


def wim_quote(s):
    """Quote one argument for a wimupdate command file (wimlib parser)."""
    if any(c in s for c in ' \t"\n\r'):
        return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return s


def image_count(exe, wim):
    """Image count via `wimlib-imagex info`, or None if unreadable."""
    r = subprocess.run([str(exe), "info", str(wim)], capture_output=True, text=True)
    if r.returncode != 0:
        return None
    m = re.search(r"Image Count:\s*(\d+)", r.stdout or "")
    return int(m.group(1)) if m else None


def check_index(exe, wim, index):
    """FAIL message if index is out of range for wim, else None."""
    if index < 1:
        return f"--index must be >= 1 (got {index})"
    count = image_count(exe, wim)
    if count is None:
        return f"cannot read WIM (bad/truncated?): {wim}"
    if index > count:
        return f"--index {index} out of range: {wim} has {count} image(s)"
    return None


def inside(child, parent):
    return child == parent or parent in child.parents


def cmd_apply(a):
    exe = wimlib()
    if not exe:
        return 1
    wim, out = Path(a.wim), Path(a.out)
    if not wim.is_file():
        print(f"FAIL  WIM not found: {wim}")
        return 1
    err = check_index(exe, wim, a.index)
    if err:
        print(f"FAIL  {err}")
        return 1
    if out.exists() and out.is_dir() and any(out.iterdir()):
        print(f"FAIL  --out dir is not empty: {out} (use a new or empty directory)")
        return 1
    if out.exists() and not out.is_dir():
        print(f"FAIL  --out exists and is not a directory: {out}")
        return 1
    if out.is_symlink() and not out.exists():
        print(f"FAIL  --out is a dangling symlink: {out}")
        return 1
    created = not out.exists()
    out.mkdir(parents=True, exist_ok=True)
    # Plain-directory extraction: no NTFS mount, no ntfs-3g needed.
    if not run([exe, "apply", wim, a.index, out, "--no-acls"]):
        # No partial install: out was verified empty/new above, so anything
        # present now came from the failed apply.
        try:
            if created:
                shutil.rmtree(out, ignore_errors=True)
            else:
                for child in out.iterdir():
                    if child.is_dir() and not child.is_symlink():
                        shutil.rmtree(child, ignore_errors=True)
                    else:
                        child.unlink(missing_ok=True)
        except OSError:
            pass
        return 1
    print(f"APPLIED wim={wim} index={a.index} -> {out} "
          f"(plain directory staging; NTFS metadata/ACLs not preserved)")
    return 0


def cmd_inject(a):
    tree, drivers = Path(a.tree), Path(a.drivers)
    if not tree.is_dir():
        print(f"FAIL  tree not found: {tree}")
        return 1
    sys32 = tree / "Windows" / "System32"
    if not sys32.is_dir():
        print(f"FAIL  tree missing Windows/System32: {tree} "
              f"(not an applied Windows tree; apply a WIM first)")
        return 1
    if not drivers.is_dir():
        print(f"FAIL  drivers dir not found: {drivers}")
        return 1
    repo = sys32 / "DriverStore" / "FileRepository"
    tree_r = tree.resolve()
    if not inside(repo.resolve(), tree_r):
        print(f"FAIL  DriverStore path escapes --tree (symlink): {repo}")
        return 1
    if repo.exists() and not repo.is_dir():
        print(f"FAIL  FileRepository exists and is not a directory: {repo}")
        return 1
    # Package dir = any dir under --drivers directly containing >=1 .inf
    # (matches the nested staged tree from stage-drivers.py). Whole dir
    # is copied (INF+SYS+CAT+helpers) to FileRepository/<pkg-dir-name>/.
    candidates = [drivers] + sorted(p for p in drivers.rglob("*") if p.is_dir())
    packages, skipped = [], 0
    for d in candidates:
        rel = d.relative_to(drivers)
        if ".git" in rel.parts:
            continue
        if any(p.is_file() and p.suffix.lower() == ".inf" for p in d.iterdir()):
            packages.append(d)
        else:
            skipped += 1
            print(f"SKIP {d} reason=no-inf-direct")
    if not packages:
        print(f"FAIL  no driver packages (dirs containing .inf) under {drivers}")
        return 1
    used, jobs = {}, []
    for src in packages:
        name = src.name or drivers.name
        base, n = name, 2
        while name in used and used[name] != src.resolve():
            name = f"{base}__{n}"
            n += 1
            print(f"WARNING package name collision: {src} -> {name}")
        used[name] = src.resolve()
        jobs.append((src, repo / name))
    # Validate every package before copying anything, so a refusal here
    # leaves the tree untouched: no src/dest overlap (copytree would
    # recurse into itself), no fifo/device/broken-symlink/cycle entries
    # (copytree would fail partway or recurse through a link loop).
    for src, dest in jobs:
        dest_abs = repo.resolve() / dest.name if dest.is_symlink() else dest.resolve()
        src_r = src.resolve()
        if inside(dest_abs, src_r) or inside(src_r, dest_abs):
            print(f"FAIL  package overlaps its destination: {src} -> {dest}")
            return 1
        seen, stack = set(), [src]
        while stack:
            d = stack.pop()
            st = d.stat()
            if (st.st_dev, st.st_ino) in seen:
                print(f"FAIL  symlink cycle in package: {src}")
                return 1
            seen.add((st.st_dev, st.st_ino))
            for entry in d.iterdir():
                if entry.is_symlink() and not entry.exists():
                    print(f"FAIL  broken symlink in package: {entry}")
                    return 1
                if entry.is_dir():
                    stack.append(entry)
                elif not entry.is_file():
                    print(f"FAIL  non-regular file in package: {entry}")
                    return 1
    repo.mkdir(parents=True, exist_ok=True)
    n_files = 0
    for src, dest in jobs:
        if dest.is_symlink() or (dest.exists() and not dest.is_dir()):
            dest.unlink()
            print(f"REPLACE {dest} (re-inject)")
        elif dest.exists():
            shutil.rmtree(dest)
            print(f"REPLACE {dest} (re-inject)")
        shutil.copytree(src, dest)
        for p in sorted(dest.rglob("*")):
            if p.is_file():
                n_files += 1
                print(f"INJECT pkg={name} file={p.relative_to(dest).as_posix()} "
                      f"size={p.stat().st_size} sha256={sha256(p)}")
    print(f"INJECTED packages={len(packages)} files={n_files} skipped={skipped} -> {repo}")
    return 0


def cmd_update(a):
    exe = wimlib()
    if not exe:
        return 1
    tree, wim = Path(a.tree), Path(a.wim)
    if not tree.is_dir():
        print(f"FAIL  tree not found: {tree}")
        return 1
    if not wim.is_file():
        print(f"FAIL  WIM not found: {wim} (update modifies an existing WIM; "
              f"for a fresh capture use wimlib-imagex capture)")
        return 1
    err = check_index(exe, wim, a.index)
    if err:
        print(f"FAIL  {err}")
        return 1
    repo = tree / "Windows" / "System32" / "DriverStore" / "FileRepository"
    tree_r = tree.resolve()
    if not inside(repo.resolve(), tree_r):
        print(f"FAIL  DriverStore path escapes --tree (symlink): {repo}")
        return 1
    pkgs = sorted(p for p in repo.iterdir() if p.is_dir()) if repo.is_dir() else []
    if not pkgs:
        print(f"FAIL  nothing to update: no packages under {repo} (inject first)")
        return 1
    for pkg in pkgs:
        if any(c in pkg.name or c in str(pkg.resolve()) for c in "\n\r"):
            print(f"FAIL  package name contains newline/control: {pkg.name!r}")
            return 1
        if not inside(pkg.resolve(), tree_r):
            print(f"FAIL  package escapes --tree (symlink): {pkg}")
            return 1
    target = Path(a.out_wim) if a.out_wim else wim
    copied_new = False
    if a.out_wim and target.is_dir():
        print(f"FAIL  --out-wim is a directory: {target}")
        return 1
    if a.out_wim and target.resolve() != wim.resolve():
        copied_new = not target.exists()
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(wim, target)
        print(f"UPDATE-COPY {wim} -> {target} (source WIM left untouched)")
    cmds = []
    for pkg in pkgs:
        dest = f"/Windows/System32/DriverStore/FileRepository/{pkg.name}"
        cmds.append(f"add {wim_quote(str(pkg.resolve()))} {wim_quote(dest)}")
        print(f"UPDATE-ADD {dest} <- {pkg.resolve()}")
    cmdfile = target.with_name(target.name + ".wimstage-cmds.txt")
    cmdfile.write_text("\n".join(cmds) + "\n", encoding="utf-8")
    try:
        # wimlib-imagex update <wim> <index> < cmdfile (add dir per package).
        ok = run([exe, "update", target, a.index], input_text=cmdfile.read_text(encoding="utf-8"))
    finally:
        cmdfile.unlink(missing_ok=True)
    if not ok:
        if copied_new:
            target.unlink(missing_ok=True)
        return 1
    print(f"UPDATED wim={target} index={a.index} packages={len(pkgs)} "
          f"(superseded blobs stay as holes until wimoptimize --rebuild)")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("apply", help="apply WIM image to a plain directory")
    p.add_argument("--wim", required=True)
    p.add_argument("--index", type=int, default=1)
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_apply)
    p = sub.add_parser("inject", help="copy staged INF packages into DriverStore/FileRepository")
    p.add_argument("--tree", required=True)
    p.add_argument("--drivers", required=True)
    p.set_defaults(fn=cmd_inject)
    p = sub.add_parser("update", help="wimlib-imagex update: add FileRepository packages into WIM")
    p.add_argument("--tree", required=True)
    p.add_argument("--wim", required=True)
    p.add_argument("--index", type=int, default=1)
    p.add_argument("--out-wim", default=None, help="copy --wim here first, update the copy")
    p.set_defaults(fn=cmd_update)
    a = ap.parse_args()
    try:
        return a.fn(a)
    except OSError as e:
        print(f"FAIL  {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
