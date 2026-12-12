#!/usr/bin/env python3
"""TRACEPATCH1 harness: patch exists, additions-only, applies clean to
fresh scratch copies of the uefi originals (originals never written),
T-numbers sequential in execution order. Stdlib only.
--seed flips a checkpoint token in a tmp copy -> FAIL rc1."""
import hashlib
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches" / "sec-dxe-trace.patch"
UEFI = Path("/home/signalss/a71/uefi")
APPLY = ROOT / "tmp" / "phase-tracepatch1" / "apply"
SEEDDIR = ROOT / "tmp" / "phase-tracepatch1" / "seed"

# execution-order walk: (relpath, token) — call-chain order proof
WALK = [
    ("Silicon/Silicium/SiliciumPkg/Sec/Sec.c", "T01"),
    ("Silicon/Silicium/SiliciumPkg/Sec/Sec.c", "T02"),
    ("Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c", "T03"),
    ("Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c", "T04"),
    ("Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c", "T05"),
    ("Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c", "T06"),
    ("Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c", "T07"),
]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""


def parse_patch(text):
    """Return {relpath: [hunks]}; hunk=(old_start_1based, [(kind,line)])."""
    files, cur, hunk = {}, None, None
    for ln in text.splitlines():
        if ln.startswith("--- a/"):
            cur = ln[6:]
            files[cur] = []
        elif ln.startswith("+++ b/"):
            continue
        elif ln.startswith("@@ -"):
            m = re.match(r"@@ -(\d+)", ln)
            hunk = (int(m.group(1)), [])
            files[cur].append(hunk)
        elif hunk is not None and ln[:1] in (" ", "+", "-"):
            hunk[1].append((ln[0], ln[1:]))
    return files


def apply_additions_only(files, scratch_root):
    """Apply insertion-only hunks to fresh copies; return (fails, patched)."""
    fails, patched = [], {}
    for rel, hunks in files.items():
        src = UEFI / rel
        if not src.exists():
            fails.append(f"source missing {rel}")
            continue
        lines = src.read_text(errors="surrogateescape").splitlines()
        out = lines[:]
        offset = 0
        for start, body in hunks:
            ctx = [t for k, t in body if k != "+"]
            adds = [t for k, t in body if k == "+"]
            if any(k == "-" for k, _ in body):
                fails.append(f"deletion hunk in {rel} (additions-only required)")
            at = start - 1 + offset
            if out[at:at + len(ctx)] != ctx:
                fails.append(f"context mismatch {rel} hunk@{start}")
                continue
            seq = out[:at]
            for k, t in body:
                if k == "+":
                    seq.append(t)
                else:
                    seq.append(t)
            out = seq + out[at + len(ctx):]
            offset += len(adds)
        dst = scratch_root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text("\n".join(out) + "\n", errors="surrogateescape")
        patched[rel] = out
    return fails, patched


def verify(patch_path):
    fails = []
    if not patch_path.exists():
        return [f"patch missing {patch_path}"]
    text = patch_path.read_text(errors="surrogateescape")
    files = parse_patch(text)
    if not files:
        return ["patch parses to zero files"]
    if any("MemoryMapLib.c" in r for r in files):
        fails.append("patch touches MemoryMapLib.c (heap-fix overlap)")
    toks = sorted(set(re.findall(r"\bT0(\d) ", text)))
    if toks != [str(i) for i in range(1, 8)]:
        fails.append(f"checkpoint tokens not sequential 1..7: {toks}")
    before = {r: sha(UEFI / r) for r in files}
    if APPLY.exists():
        shutil.rmtree(APPLY)
    f2, patched = apply_additions_only(files, APPLY)
    fails += f2
    # execution-order walk on patched copies + per-file line order
    last_by_file = {}
    for rel, tok in WALK:
        lines = patched.get(rel)
        if lines is None:
            continue
        hits = [i + 1 for i, l in enumerate(lines) if f'"{tok} ' in l]
        if not hits:
            fails.append(f"{tok} missing in patched {rel}")
            continue
        print(f"walk ok {tok} {rel}:{hits[0]}")
        if rel in last_by_file and hits[0] <= last_by_file[rel]:
            fails.append(f"{tok} out of order in {rel}")
        last_by_file[rel] = hits[0]
    for rel, h in before.items():
        if sha(UEFI / rel) != h:
            fails.append(f"original modified: {rel}")
    shutil.rmtree(APPLY, ignore_errors=True)
    try:
        APPLY.parent.rmdir()
    except OSError:
        pass
    return fails


def main():
    seed = "--seed" in sys.argv
    if not seed:
        fails = verify(PATCH)
        for f in fails:
            print(f"FAIL {f}")
        print("TRACEPATCH1 PASS" if not fails else "TRACEPATCH1 FAIL")
        return 0 if not fails else 1
    before = sha(PATCH)
    SEEDDIR.mkdir(parents=True, exist_ok=True)
    copy = SEEDDIR / "sec-dxe-trace.patch"
    copy.write_text(PATCH.read_text(errors="surrogateescape").replace("T01 ", "T99 "))
    fails = verify(copy)
    unchanged = sha(PATCH) == before
    copy.unlink(missing_ok=True)
    shutil.rmtree(SEEDDIR, ignore_errors=True)
    try:
        SEEDDIR.parent.rmdir()
    except OSError:
        pass
    print(f"seed fails={len(fails)} production_patch_unchanged={unchanged}")
    for f in fails:
        print(f"seed FAIL(expected) {f}")
    if not unchanged or not fails:
        print("TRACEPATCH1 SEED FAIL harness behaviour wrong")
        return 1
    print("TRACEPATCH1 SEED FAIL expected rc1")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
