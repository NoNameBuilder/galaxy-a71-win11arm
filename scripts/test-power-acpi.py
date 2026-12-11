#!/usr/bin/env python3
"""Compile-proof harness for acpi/extra-power.dsl (stdlib only).

Merges the fragment into a TEMP copy of acpi/a71.dsl (source never
modified), runs iasl, and asserts:
  1. iasl 0 errors on the merged DSL; no new warnings vs base alone
     (the base SDC2-3141 warning predates this lane and is reported).
  2. No duplicate Method/PowerResource/Device/Name full paths in the
     merged DSL (scope-aware parse).
  3. Every Scope(...) target in the fragment is \\_SB or \\_SB.<DEV>
     with <DEV> defined in the base DSL; no Scope into \\_SB.PEP0
     (PEP0 belongs to another lane); no charger/battery names.
  4. Every PowerResource _ON/_OFF body references only names defined
     in the merged DSL or in SISTER_TRACED (below).
Prints PASS/FAIL lines; exits 1 on any FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = pathlib_root = Path(__file__).resolve().parent.parent

# Names the surya/a52q sister _PS0/_PS3 bodies and WRST resource
# reference (PEP0-episode pattern). Allowed in _ON/_OFF bodies even
# though the A71 base defines none of them yet; iasl (check 1) still
# gates any body that actually uses an undefined name.
SISTER_TRACED = {
    "ESNL", "DBFL", "PGID", "DBUF", "DEID", "DVAL", "STAT", "AVBL",
    "FLD0", "ROP1", "WRST", "PGDS", "GEPT", "ROST",
}
KEYWORDS_BUILTIN = {
    "Method", "NotSerialized", "Serialized", "Return", "If", "Else",
    "ElseIf", "While", "Package", "Buffer", "Name", "Ones", "Zero",
    "One", "Sleep", "Arg0", "Arg1", "Arg2", "Arg3", "Arg4", "Arg5",
    "Arg6", "Local0", "Local1", "Local2", "Local3", "Local4",
    "Local5", "Local6", "Local7", "ToUUID", "ToInteger", "Debug",
    "Break", "Continue",
}

fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def blank_comments(text):
    """Blank /* */ and // comments, preserving newlines."""
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut, i = False, len(line), 0
        while i < len(line) - 1:
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|Name|Method|Scope|PowerResource)\s*\(\s*([^,\)]+)"
    r"|([{}])"
)


def scan_paths(text):
    """Scope-aware registry: returns (registry path->line, dups, scopes)."""
    clean = blank_comments(text)
    registry, dups, scopes = {}, [], []  # scopes: (normalized target, line)
    stack, pending = [], None

    def cur():
        return stack[-1] if stack and stack[-1] else ""

    def register(path, line):
        if path in registry:
            dups.append((path, registry[path], line))
        else:
            registry[path] = line

    for m in TOKEN_RE.finditer(clean):
        tok, line = m.group(0), line_of(clean, m.start())
        if tok in "{}":
            if tok == "{":
                stack.append(pending)
                pending = None
            elif stack:
                stack.pop()
            continue
        if m.group(1):  # Alias(target, NAME)
            base = cur()
            register(f"{base}.{m.group(1)}" if base else m.group(1), line)
            continue
        kind, arg = m.group(2), m.group(3).strip()
        if kind == "Scope":
            target = arg.lstrip("\\")
            if not target.startswith("_SB"):
                base = cur()
                target = f"{base}.{target}" if base else target
            scopes.append((target, line))
            pending = target
            continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        base = cur()
        path = f"{base}.{name}" if base else name
        register(path, line)
        if kind in ("Device", "Method", "PowerResource"):
            pending = path
    return registry, dups, scopes


def brace_body(text, open_idx):
    """Text inside the brace pair starting at open_idx (text[open_idx]=='{')."""
    depth = 0
    for i in range(open_idx, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i]
    return text[open_idx + 1:]


def resolve(p):
    p = Path(p)
    if p.is_absolute():
        return p
    return p if p.exists() else ROOT / p


def run_iasl(iasl, dsl_path, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl_path)],
                       capture_output=True, text=True, timeout=300)
    return r.stdout + r.stderr, r.returncode


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        return (int(x) for x in m.groups())
    return (sum(1 for l in out.splitlines() if l.startswith("Error")),
            sum(1 for l in out.splitlines() if l.startswith("Warning")),
            sum(1 for l in out.splitlines() if l.startswith("Remark")))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="acpi/a71.dsl")
    ap.add_argument("--fragment", default="acpi/extra-power.dsl")
    ap.add_argument("--tmp", default="tmp/phase-power/harness")
    args = ap.parse_args()

    base_path, frag_path = resolve(args.base), resolve(args.fragment)
    tmp = resolve(args.tmp)
    check("base exists", base_path.is_file(), str(base_path))
    check("fragment exists", frag_path.is_file(), str(frag_path))
    if fails:
        return 1
    tmp.mkdir(parents=True, exist_ok=True)

    base_text = base_path.read_text(errors="ignore")
    frag_text = frag_path.read_text(errors="ignore")
    base_reg, _, _ = scan_paths(base_text)
    frag_clean = blank_comments(frag_text)
    _, _, frag_scopes = scan_paths(frag_text)

    # Merge: drop the base DefinitionBlock closing brace, append the
    # fragment (absolute \_SB scopes), close the DefinitionBlock.
    lines = base_text.rstrip().splitlines()
    check("base ends with DefinitionBlock close", lines[-1].strip() == "}",
          f"(last line {len(lines)})")
    if fails:
        return 1
    merged = tmp / "merged.dsl"
    merged.write_text("\n".join(lines[:-1]) + "\n" + frag_text.rstrip() + "\n}\n")

    # 3. fragment scope targets + lane boundaries
    for target, ln in frag_scopes:
        exists = target == "_SB" or target in base_reg
        check(f"scope-target-exists {target}", exists,
              f"(fragment:{ln}; base objects={len(base_reg)})")
        check(f"no-pep0-scope {target}",
              not (target == "_SB.PEP0" or target.startswith("_SB.PEP0.")), "")
    check("fragment-scopes", True,
          f"({len(frag_scopes)} scopes; 0 is the audited result for this lane)")
    bad = re.search(r"(?i)\b(battery|charger|fuel_?gauge)\b|\b(BATC|BAT0|CHGR)\b", frag_clean)
    check("no-charger-battery-names", not bad, f"({bad.group(0) if bad else 'none'})")

    # 2. duplicates in merged
    merged_text = merged.read_text(errors="ignore")
    registry, dups, _ = scan_paths(merged_text)
    for path, l1, l2 in dups:
        check(f"duplicate {path}", False, f"(merged lines {l1} and {l2})")
    check("no-duplicate-paths", not dups,
          f"({len(registry)} objects; Method/PowerResource included)")

    # 4. PowerResource _ON/_OFF references
    no_strings = re.sub(r'"[^"]*"', '""', blank_comments(merged_text))
    defined_last = {p.rsplit(".", 1)[-1] for p in registry}
    n_pr = n_onoff = 0
    for m in re.finditer(r"\bPowerResource\s*\(\s*([A-Za-z0-9_]+)", no_strings):
        n_pr += 1
        pr_open = no_strings.find("{", m.end())
        if pr_open < 0:
            continue
        pr_body = brace_body(no_strings, pr_open)
        for mm in re.finditer(r"\bMethod\s*\(\s*(_ON|_OFF)\b", pr_body):
            n_onoff += 1
            b_open = pr_body.find("{", mm.end())
            if b_open < 0:
                continue
            body = brace_body(pr_body, b_open)
            refs = {t for t in re.findall(r"[A-Z][A-Z0-9_]{2,}", body)
                    if t not in KEYWORDS_BUILTIN}
            unknown = sorted(refs - defined_last - SISTER_TRACED)
            check(f"powerresource-refs {m.group(1)}.{mm.group(1)}", not unknown,
                  f"(refs={sorted(refs) if refs else '[]'}"
                  + (f" unknown={unknown})" if unknown else ")"))
    check("powerresource-count", True,
          f"({n_pr} PowerResource(s), {n_onoff} _ON/_OFF bodies checked; "
          f"sister-traced set={sorted(SISTER_TRACED)})")

    # 1. iasl: merged 0 errors, warnings subset of base-alone
    iasl = shutil.which("iasl")
    check("iasl present", bool(iasl), str(iasl or ""))
    if not iasl:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    base_copy = tmp / "base-alone.dsl"
    shutil.copyfile(base_path, base_copy)
    out_base, _ = run_iasl(iasl, base_copy, tmp / "base-alone")
    out_merged, _ = run_iasl(iasl, merged, tmp / "merged")
    e_base, w_base, r_base = iasl_counts(out_base)
    e_merged, w_merged, r_merged = iasl_counts(out_merged)
    check("iasl-merged-0-errors", e_merged == 0,
          f"(merged errors={e_merged}; base errors={e_base})")
    new_warns = Counter(re.findall(r"^Warning\s+(\d+)", out_merged, re.M)) - \
        Counter(re.findall(r"^Warning\s+(\d+)", out_base, re.M))
    check("iasl-no-new-warnings", not new_warns,
          f"(merged warnings={w_merged} remarks={r_merged}; "
          f"base-alone warnings={w_base} remarks={r_base}; new={dict(new_warns)})")
    check("aml produced", (tmp / "merged.aml").is_file(), str(tmp / "merged.aml"))
    if e_merged:
        print(out_merged)

    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
