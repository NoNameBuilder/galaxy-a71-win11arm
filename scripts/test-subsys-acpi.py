#!/usr/bin/env python3
"""Phase-subsys _SUB/PSUB completeness proof (stdlib only).

Parses the _SUB table of acpi/perfect2/a71-perfect2.dsl,
acpi/perfect3/a71-perfect3.dsl (if present) and
acpi/merged2/a71-merged2.dsl (brace-aware Device blocks, nested
devices excluded from the parent body, Scope(\\_SB.X) _SUB methods
folded in), decodes the SEC07150-needing HID set from the staged
INF Models in out/driver-manifest.json (hid_models + subsys_lines
matching DEV_xxxx&SUBSYS_SEC07150; BSP clones are scratch and
removed, the manifest is the retained record), and asserts:
  - PSUB == "SEC07150" in every parsed DSDT
  - every present device whose HID code is SEC-needing resolves
    effective _SUB == SEC07150 (Alias(\\_SB.PSUB,_SUB) -> PSUB
    value; Name(_SUB,"..") literal; Method _SUB Return(\\_SB.PSUB)
    or Return(".."))
  - no literal _SUB != SEC07150 (CONFLICT), no duplicate _SUB
    forms on any one device
  - patches/subsys-complete.patch applies cleanly (-p1) to a TEMP
    copy of perfect2, and the patched copy compiles under iasl
    with 0 errors
Prints PASS/FAIL per check; exit nonzero on any FAIL.

Usage: scripts/test-subsys-acpi.py [--seed-remove-alias]
--seed-remove-alias deletes the PILC Alias(\\_SB.PSUB,_SUB) line
from a TEMP copy of merged2 (PILC/QCOM14DF is SEC-needing), so
the SEC assertion must FAIL. Sources are never modified.
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSDTS = [ROOT / "acpi/perfect2/a71-perfect2.dsl",
         ROOT / "acpi/perfect3/a71-perfect3.dsl",
         ROOT / "acpi/merged2/a71-merged2.dsl"]
PATCH = ROOT / "patches/subsys-complete.patch"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-subsys/harness"
EXPECTED = "SEC07150"

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block_end(text, start):
    depth, j = 1, start
    while j < len(text) and depth:
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
        j += 1
    return j - 1


def strip_nested(body):
    parts, idx = [], 0
    for nm in re.finditer(r"Device\s*\(\s*[A-Za-z0-9_]+\s*\)\s*\{", body):
        parts.append(body[idx:nm.start()])
        idx = block_end(body, nm.end()) + 1
    parts.append(body[idx:])
    return "\n".join(parts)


def resolve_method(body):
    m = re.search(r"Method\s*\(\s*_SUB\s*,(.*?)Connect|Method\s*\(\s*_SUB\s*,([^\{]*)\{(.*?)\n\s*\}", body, re.S)
    seg = body
    mm = seg.find("Method (_SUB")
    if mm < 0:
        mm = seg.find("Method(_SUB")
    if mm < 0:
        return None
    brace = seg.find("{", mm)
    inner = seg[brace:block_end(seg, brace + 1) + 1] if brace >= 0 else ""
    if r"\_SB.PSUB" in inner:
        return ("PSUB", None)
    lit = re.search(r'Return\s*\(\s*"([^"]+)"', inner)
    return ("LITERAL", lit.group(1)) if lit else ("OTHER", None)


def sub_forms(body):
    forms = []
    if re.search(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", body):
        forms.append("ALIAS")
    lit = re.search(r'Name\s*\(\s*_SUB\s*,\s*"([^"]+)"', body)
    if lit:
        forms.append(f"LITERAL:{lit.group(1)}")
    if re.search(r"Method\s*\(\s*_SUB\s*,", body):
        forms.append("METHOD")
    return forms


def parse_dsdt(text):
    psubs = re.findall(r'Name\s*\(\s*PSUB\s*,\s*"([^"]+)"\s*\)', text)
    scopes = {}
    for m in re.finditer(r"Scope\s*\(\s*\\_SB\.([A-Za-z0-9_]+)\s*\)\s*\{", text):
        body = text[m.end():block_end(text, m.end())]
        if re.search(r"Method\s*\(\s*_SUB\s*,", body):
            scopes[m.group(1)] = "METHOD"
    devs = []
    for m in re.finditer(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)\s*\{", text):
        body = strip_nested(text[m.end():block_end(text, m.end())])
        hidm = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"', body)
        forms = sub_forms(body)
        if m.group(1) in scopes:
            forms.append("SCOPE-METHOD")
        devs.append({"name": m.group(1), "hid": hidm.group(1) if hidm else None,
                     "forms": forms, "body": body,
                     "line": text[:m.start()].count("\n") + 1})
    return psubs, devs


def effective(dev, psub):
    for f in dev["forms"]:
        if f == "ALIAS":
            return psub
        if f.startswith("LITERAL:"):
            return f.split(":", 1)[1]
        if f in ("METHOD", "SCOPE-METHOD"):
            kind, val = resolve_method(dev["body"]) if f == "METHOD" else ("PSUB", None)
            if kind == "PSUB":
                return psub
            if kind == "LITERAL":
                return val
            return "?"
    return None


def sec_codes_from_manifest():
    man = json.loads(MANIFEST.read_text())
    codes, lines = set(), 0
    for inf in man["infs"]:
        for s in list(inf.get("hid_models", [])) + list(inf.get("subsys_lines", [])):
            mm = re.search(r"DEV_([0-9A-Fa-f]{4})&SUBSYS_SEC07150", s)
            if mm:
                codes.add(mm.group(1).upper())
                lines += 1
    return codes, lines, man


def classify(dev, psub, sec):
    code = None
    if dev["hid"]:
        mm = re.match(r"QCOM([0-9A-F]{4})$", dev["hid"])
        code = mm.group(1) if mm else None
    eff = effective(dev, psub)
    dup = len(dev["forms"]) > 1
    if code and code in sec:
        if dup:
            return "DUPLICATE", eff
        if eff == EXPECTED:
            form = dev["forms"][0] if dev["forms"] else ""
            if form.startswith("LITERAL"):
                return "OK-LITERAL-SEC", eff
            if "METHOD" in form:
                return "OK-METHOD-SEC", eff
            return "OK-ALIAS-SEC", eff
        if eff is None:
            return "GAP-NEEDS-ALIAS", eff
        return "CONFLICT", eff
    return "OK-NO-SUBSIDY-NEEDED", eff


def assert_table(label, text, sec):
    psubs, devs = parse_dsdt(text)
    ok = check(f"{label}: PSUB == {EXPECTED}", psubs == [EXPECTED], f"PSUB={psubs}")
    bad = []
    for d in devs:
        cls, eff = classify(d, psubs[0] if psubs else None, sec)
        d["class"], d["eff"] = cls, eff
        if cls not in ("OK-ALIAS-SEC", "OK-LITERAL-SEC", "OK-METHOD-SEC", "OK-NO-SUBSIDY-NEEDED"):
            bad.append(f"{d['name']}({d['hid']})={cls} eff={eff}")
        if len(d["forms"]) > 1:
            bad.append(f"{d['name']} duplicate _SUB forms {d['forms']}")
    ok &= check(f"{label}: every SEC-needing present device resolves _SUB={EXPECTED}, "
                f"no GAP/CONFLICT/duplicate", not bad, "; ".join(bad))
    secdevs = [d for d in devs if d.get("class", "").endswith("-SEC")]
    print(f"INFO: {label}: devices={len(devs)} SEC-devices="
          f"{[(d['name'], d['hid'], d['forms'], d['eff']) for d in secdevs]}")
    return ok, devs


def run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-remove-alias", action="store_true",
                    help="delete PILC Alias(_SUB) from temp merged2 copy; SEC assert must FAIL")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args()
    if TMP.exists():
        shutil.rmtree(TMP)
    TMP.mkdir(parents=True)
    try:
        check("manifest present (staged INF Models source)", MANIFEST.exists(), str(MANIFEST))
        sec, nlines, man = sec_codes_from_manifest()
        print(f"INFO: SEC07150 HID codes from manifest Models: {sorted(sec)} "
              f"({nlines} SEC model/subsys lines, {man['summary']['sec07150_subsys_lines']} SEC07150 lines per manifest summary)")
        check("manifest SEC set == {141D,141E,1423,142B,143A,1471,14DC,14DF}",
              sec == {"141D", "141E", "1423", "142B", "143A", "1471", "14DC", "14DF"}, f"{sorted(sec)}")
        tables = {}
        for rel in DSDTS:
            if not rel.exists():
                print(f"INFO: {rel.relative_to(ROOT)} absent, skipped")
                continue
            ok, devs = assert_table(str(rel.relative_to(ROOT)), rel.read_text(errors="ignore"), sec)
            tables[rel] = devs
        # patched temp copy of perfect2
        tree = TMP / "tree"
        (tree / "acpi/perfect2").mkdir(parents=True)
        base = tree / "acpi/perfect2/a71-perfect2.dsl"
        shutil.copyfile(DSDTS[0], base)
        if args.seed_remove_alias:
            m2 = TMP / "merged2-seed.dsl"
            t = DSDTS[2].read_text(errors="ignore")
            blocks = list(re.finditer(r"Device\s*\(\s*PILC\s*\)\s*\{", t))
            assert blocks, "PILC device not found in merged2"
            b = blocks[0]
            seg = t[b.start():block_end(t, b.end())]
            assert r"Alias (\_SB.PSUB, _SUB)" in seg, "PILC Alias not found"
            seg2 = seg.replace("Alias (\\_SB.PSUB, _SUB)", "// SEED-REMOVED Alias")
            m2.write_text(t[:b.start()] + seg2 + t[block_end(t, b.end()):])
            print("INFO: seed applied -- PILC Alias removed in temp merged2 copy")
            assert_table("merged2-seed(tmp)", m2.read_text(errors="ignore"), sec)
        else:
            rc, out = run(["patch", "-p1", "-i", str(PATCH)], cwd=tree)
            check("subsys-complete.patch applies cleanly to temp perfect2 (-p1)", rc == 0, out.strip()[-300:])
            patched = base.read_text(errors="ignore")
            assert_table("perfect2-patched(tmp)", patched, sec)
            def alias_count(txt):
                code = "\n".join(l for l in txt.splitlines() if not l.strip().startswith("//"))
                return code.count(r"Alias (\_SB.PSUB, _SUB)")
            check("patched copy adds no Alias (comment-only NEGATIVE)",
                  alias_count(patched) == alias_count(DSDTS[0].read_text(errors="ignore")))
            rc, out = run(["iasl", "-p", str(TMP / "p2",), str(base)])
            m = re.search(r"(\d+) Errors", out)
            check("iasl on patched temp perfect2: 0 errors", rc == 0 and m and m.group(1) == "0",
                  (m.group(0) if m else out[-300:]))
            print(f"INFO: patched AML exists={ (TMP / 'p2.aml').exists() } "
                  f"size={ (TMP / 'p2.aml').stat().st_size if (TMP / 'p2.aml').exists() else 0 }")
    finally:
        if not args.keep_tmp and TMP.exists():
            shutil.rmtree(TMP)
    print("RESULT: " + ("FAIL" if fails else "PASS") + f" ({len(fails)} failing)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
