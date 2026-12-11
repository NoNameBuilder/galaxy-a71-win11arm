#!/usr/bin/env python3
"""extra-gpu dedupe harness (stdlib only).

Builds a temp base (perfect2 snapshot if present at start, else temp
stack perfect+cls-fix+gpu0-crs via patches), merges
acpi/extra-gpu-clean.dsl into a temp copy under tmp/phase-gpuclean/,
and checks:
  1. iasl on merged: 0 errors, 0 warnings.
  2. GPU0 once, _CLS once (Package len 3), MMU1 once (comment-blanked).
  3. No duplicate Device/Method/Name/Alias paths in merged, and no
     fragment path present in base (scope-aware scan).
  4. Validator v3 (scripts/check-acpi.py subprocess): cls-format PASS
     on merged, and no new FAIL vs the base run.
  5. Seed: original extra-gpu.dsl _CLS Scope appended to the merged
     copy MUST be detected (duplicate path + iasl Error 6074).

Sources never modified. Scratch tmp/phase-gpuclean/ removed on exit
(--keep-scratch to retain). Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-gpuclean" / "harness"
PERFECT = ROOT / "acpi" / "a71-perfect.dsl"
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
CLEAN = ROOT / "acpi" / "extra-gpu-clean.dsl"
ORIG = ROOT / "acpi" / "extra-gpu.dsl"
PATCH_CLS = ROOT / "patches" / "a71-dsl-cls-fix.patch"
PATCH_CRS = ROOT / "patches" / "a71-dsl-gpu0-crs.patch"
CHECKER = ROOT / "scripts" / "check-acpi.py"

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip(), flush=True)
    if not ok:
        fails.append(label)


def info(msg):
    print(f"INFO {msg}", flush=True)


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        i = 0
        while i < len(line) - 1:
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def line_of(text, off):
    return text.count("\n", 0, off) + 1


TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|Name|Method|Scope)\s*\(\s*([^,\)]+)"
    r"|([{}])")


def scan_paths(text):
    """Scope-aware path registry (same model as check-acpi scan_paths)."""
    clean = blank_comments(text)
    registry, dups, stack, pending = {}, [], [], None

    def cur():
        parts = [p for p in stack if p]
        return parts[-1] if parts else ""

    def register(path, line):
        if path in registry:
            dups.append((path, registry[path], line))
        else:
            registry[path] = line

    for m in TOKEN_RE.finditer(clean):
        tok = m.group(0)
        line = line_of(clean, m.start())
        if tok in "{}":
            if tok == "{":
                stack.append(pending)
                pending = None
            elif stack:
                stack.pop()
            continue
        if m.group(1):
            base = cur()
            register(f"{base}.{m.group(1)}" if base else m.group(1), line)
            continue
        kind, arg = m.group(2), m.group(3).strip()
        arg = arg.strip('<>\\').strip() if kind == "Scope" else re.sub(r"[^A-Za-z0-9_]", "", arg)
        if kind in ("Device", "Method"):
            base = cur()
            path = f"{base}.{arg}" if base else arg
            register(path, line)
            pending = path
        elif kind == "Name":
            base = cur()
            register(f"{base}.{arg}" if base else arg, line)
        elif kind == "Scope":
            full = arg if arg.startswith("_") or not cur() else f"{cur()}.{arg.lstrip(chr(92))}"
            pending = full.lstrip("\\")
            if pending.startswith("_SB"):
                pending = "_SB" + pending[3:]
    return registry, dups


def count_device(clean, name):
    return len(re.findall(rf"\bDevice\s*\(\s*{name}\s*\)", clean))


def cls_defs(clean):
    out = []
    for m in re.finditer(r"\bName\s*\(\s*_CLS\s*,\s*", clean):
        rest = clean[m.end():]
        pm = re.match(r"Package\s*\(\s*([^)]*)\)\s*\{", rest)
        if not pm:
            out.append({"line": line_of(clean, m.start()), "ok": False, "detail": "non-Package"})
            continue
        hop = rest.find("{", pm.start())
        depth, hclose = 0, None
        for j in range(hop, len(rest)):
            if rest[j] == "{":
                depth += 1
            elif rest[j] == "}":
                depth -= 1
                if depth == 0:
                    hclose = j
                    break
        inner = rest[hop + 1:hclose] if hclose is not None else ""
        elems = [e.strip() for e in inner.split(",") if e.strip()] if inner.strip() else []

        def as_int(t):
            return {"Zero": 0, "One": 1}.get(t, int(t, 0) if re.fullmatch(r"0[xX][0-9a-fA-F]+|\d+", t or "") else None)

        declared = as_int(pm.group(1).strip()) if pm.group(1).strip() else None
        ok = bool(elems) and all(as_int(e) is not None for e in elems) \
            and len(elems) == 3 and (declared is None or declared == 3)
        out.append({"line": line_of(clean, m.start()), "ok": ok,
                    "detail": f"declared={pm.group(1).strip() or 'implicit'} elements={len(elems)}"})
    return out


def insert_before_final_brace(text, frag):
    stripped = text.rstrip()
    idx = stripped.rfind("}")
    if idx < 0:
        raise ValueError("no closing brace in base")
    return stripped[:idx] + "\n" + frag.rstrip() + "\n" + stripped[idx:] + "\n"


def run_iasl(dsl, prefix):
    r = subprocess.run(["iasl", "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    out = r.stdout + r.stderr
    m = re.search(r"Compilation (?:successful|failed)\.?\s*(\d+) Errors?,\s*(\d+) Warnings?,\s*(\d+) Remarks?", out)
    if m:
        errs, warns, remarks = (int(x) for x in m.groups())
    else:
        errs = sum(1 for l in out.splitlines() if l.startswith("Error"))
        warns = sum(1 for l in out.splitlines() if l.startswith("Warning"))
        remarks = sum(1 for l in out.splitlines() if l.startswith("Remark"))
    return r.returncode, errs, warns, remarks, out


def run_validator(dsl):
    r = subprocess.run([sys.executable, str(CHECKER), str(dsl)],
                       capture_output=True, text=True, timeout=600)
    return r.returncode, r.stdout + r.stderr


def fail_keys(out):
    keys = set()
    for line in out.splitlines():
        if line.startswith("FAIL "):
            parts = line.split(None, 2)
            msg = parts[2] if len(parts) > 2 else ""
            msg = re.sub(r"line\d+", "line#", msg)
            msg = re.sub(r"lines \d+ and \d+", "lines # and #", msg)
            keys.add((parts[1] if len(parts) > 1 else "?", msg))
    return keys


def build_base(work, force_stack=False):
    """Return (base_text, method_note). Uses a start-of-run snapshot."""
    if PERFECT2.exists() and not force_stack:
        data = PERFECT2.read_bytes()
        sha = hashlib.sha256(data).hexdigest()[:16]
        note = (f"perfect2-snapshot {PERFECT2.relative_to(ROOT)} "
                f"bytes={len(data)} sha256={sha} (snapshotted at harness start; "
                f"AG lane may revise the file afterwards)")
        return data.decode(errors="ignore"), note
    # Fallback: temp stack perfect + cls-fix + gpu0-crs (cls first).
    stack = work / "stack"
    (stack / "acpi").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PERFECT, stack / "acpi" / "a71-perfect.dsl")
    for patch in (PATCH_CLS, PATCH_CRS):
        r = subprocess.run(["patch", "-p1", "-i", str(patch.resolve())],
                           cwd=stack, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f"patch failed {patch.name}: {r.stdout} {r.stderr}")
    text = (stack / "acpi" / "a71-perfect.dsl").read_text(errors="ignore")
    return text, "temp-stack perfect+cls-fix+gpu0-crs (perfect2 absent at harness start)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--keep-scratch", action="store_true")
    ap.add_argument("--force-stack", action="store_true",
                    help="ignore perfect2 snapshot; build perfect+cls+gpu0crs stack")
    args = ap.parse_args()
    try:
        return run(args)
    finally:
        if not args.keep_scratch and SCRATCH.exists():
            shutil.rmtree(SCRATCH, ignore_errors=True)
            # remove harness parent only if now empty (tmp/phase-gpuclean contract)
            try:
                SCRATCH.parent.rmdir()
            except OSError:
                pass


def run(args):
    for p in (PERFECT, CLEAN, ORIG, CHECKER):
        if not p.exists():
            print(f"FAIL missing-input {p}")
            return 1
    if not shutil.which("iasl"):
        print("FAIL iasl-not-found")
        return 1
    SCRATCH.mkdir(parents=True, exist_ok=True)

    base_text, note = build_base(SCRATCH, force_stack=args.force_stack)
    info(f"base method: {note}")
    check("base-selected", bool(base_text.strip()), note)

    clean_text = CLEAN.read_text(errors="ignore")
    orig_text = ORIG.read_text(errors="ignore")
    frag_registry, frag_dups = scan_paths(clean_text)
    base_registry, base_dups = scan_paths(base_text)
    info(f"clean fragment paths={sorted(frag_registry)} base paths={len(base_registry)}")

    base_path = SCRATCH / "base.dsl"
    merged_path = SCRATCH / "merged.dsl"
    base_path.write_text(base_text)
    merged_text = insert_before_final_brace(base_text, clean_text)
    merged_path.write_text(merged_text)

    # --- iasl on merged ---
    rc, errs, warns, remarks, out = run_iasl(merged_path, SCRATCH / "merged")
    info(f"merged iasl rc={rc} errors={errs} warnings={warns} remarks={remarks}")
    check("merged-iasl-0-0", rc == 0 and errs == 0 and warns == 0,
          f"errors={errs} warnings={warns} (remarks={remarks} allowed)")

    # --- structure on merged (comment-blanked) ---
    mc = blank_comments(merged_text)
    g = count_device(mc, "GPU0")
    mu = count_device(mc, "MMU1")
    clss = cls_defs(mc)
    check("gpu0-once", g == 1, f"count={g}")
    check("mmu1-once", mu == 1, f"count={mu}")
    check("cls-once-len3", len(clss) == 1 and clss[0]["ok"],
          f"count={len(clss)} {clss[0]['detail'] if clss else ''} line={clss[0]['line'] if clss else '?'}")

    # --- duplicates: merged internal + fragment-vs-base overlap ---
    m_registry, m_dups = scan_paths(merged_text)
    overlap = sorted(set(frag_registry) & set(base_registry))
    check("no-duplicate-paths-merged", not m_dups and not frag_dups,
          f"merged_dups={len(m_dups)} frag_dups={len(frag_dups)} {m_dups[:3]}")
    check("frag-vs-base-no-overlap", not overlap,
          f"overlap={overlap} frag_paths={len(frag_registry)}")

    # --- validator v3: base vs merged ---
    brc, bout = run_validator(base_path)
    mrc, mout = run_validator(merged_path)
    info(f"validator base rc={brc} merged rc={mrc}")
    for tag, o in (("base", bout), ("merged", mout)):
        for line in o.splitlines():
            if line.startswith("SUMMARY") or "cls-format" in line:
                info(f"validator-{tag} {line}")
    check("validator-cls-format-pass",
          re.search(r"^PASS cls-format ", mout, re.M) is not None,
          "merged must PASS cls-format")
    bkeys, mkeys = fail_keys(bout), fail_keys(mout)
    new_fails = sorted(mkeys - bkeys)
    check("validator-no-new-fail", mkeys <= bkeys,
          f"base_fails={len(bkeys)} merged_fails={len(mkeys)} new={new_fails[:3]}")

    # --- seed: original _CLS Scope appended to merged copy must FAIL ---
    sm = re.search(r"Scope\s*\(\s*\\_SB\.GPU0\s*\)\s*\{.*?^\}", orig_text, re.S | re.M)
    check("seed-scope-extracted", sm is not None, "original Scope(_SB.GPU0) _CLS block found")
    seed_ok = False
    if sm:
        seeded_text = insert_before_final_brace(merged_text, sm.group(0))
        seeded_path = SCRATCH / "seeded.dsl"
        seeded_path.write_text(seeded_text)
        src, serrs, swarns, srem, sout = run_iasl(seeded_path, SCRATCH / "seeded")
        _, sdups = scan_paths(seeded_text)
        dup_paths = sorted({p for p, _, _ in sdups})
        info(f"seed iasl rc={src} errors={serrs} warnings={swarns} dup_paths={dup_paths}")
        seed_ok = (serrs >= 1 and "6074" in sout
                   and "_SB.GPU0._CLS" in dup_paths)
    check("seed-original-cls-detected", seed_ok,
          "appended original _CLS Scope must trip duplicate + iasl 6074")

    print(f"RESULT {'FAIL' if fails else 'PASS'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
