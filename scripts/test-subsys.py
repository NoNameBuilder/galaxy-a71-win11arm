#!/usr/bin/env python3
"""SUBSYS lane harness (stdlib only). Modes:
  --bsp <dir>   BSP-clone census vs Moorea @3a2f39b (109 INFs).
  (default)     static embedded census vs patches/audit/DSL (post-cleanup).
  --seed --bsp  flip IDP07150->SEC07150 in a tmp INF copy; census must FAIL.
Seed scratch: tmp/phase-subsys/seed-moorea (deleted by lane cleanup).
"""
import argparse, collections, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED = {
    "infs": 109, "model_tokens": 315, "subsys_lines": 90, "subsys_files": 21,
    "sec07150_models": 0, "subsys_rev_combined": 0, "rev0001": 2,
    "acpi_qcom_plain": 168, "acpi_ven_dev_plain": 5, "qcms_ven_dev_plain": 1,
    "acpi_ven_dev_rev": 4, "both_plain_and_subsys_files": 5,
    "subsys_only_files": 16, "subsys_values": {
        "IDP07150": 29, "QRD07150": 28, "IDPA7150": 14, "QRDA7150": 13,
        "QSIP7150": 3, "CLS07150": 2, "CLSA7150": 1},
    "merged8_sub_defs": 58, "merged8_psub": "SEC07150",
    "our_subsys_lines": 6, "our_wrong_format": 0,
}
FAILS = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: FAILS.append(msg)

def decode(p):
    b = p.read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", "replace")

IDRE = re.compile(r"^([A-Za-z][A-Za-z0-9_]*)\\([^\s,;]+)$")
def census(root):
    per, tokens = {}, []
    for p in sorted(root.rglob("*.inf")):
        rel = str(p.relative_to(root)); rows = []
        for ln, raw in enumerate(decode(p).splitlines(), 1):
            line = raw.split(";")[0]
            if "=" not in line or not line.split("=", 1)[0].strip().startswith("%"): continue
            for tok in (x.strip() for x in line.split("=", 1)[1].split(",")):
                if IDRE.match(tok): rows.append((ln, tok)); tokens.append((rel, ln, tok))
        per[rel] = rows
    return per, tokens

def shape(tok):
    pref, rest = tok.split("\\", 1)
    sub, rev, dev = "&SUBSYS_" in rest, "&REV_" in rest, "&DEV_" in rest
    if sub and rev: return f"{pref}\\VEN&DEV&SUBSYS&REV"
    if sub: return f"{pref}\\VEN&DEV&SUBSYS" if dev else f"{pref}\\SUBSYS_noDEV"
    if rev: return f"{pref}\\VEN&DEV&REV" if dev else f"{pref}\\REV_noDEV"
    if dev: return f"{pref}\\VEN&DEV_plain"
    if re.fullmatch(r"QCOM[0-9A-Fa-f]{4}", rest): return f"{pref}\\QCOMxxxx_plain"
    return f"{pref}\\other_plain"

def run_bsp(root):
    per, tokens = census(root)
    shapes = collections.Counter(shape(t) for _, _, t in tokens)
    subsys = [(r, l, t) for r, l, t in tokens if "&SUBSYS_" in t]
    print(f"mode=bsp root={root} INFs={len(per)} tokens={len(tokens)}")
    for k, v in shapes.most_common(): print(f"  shape {v:4} {k}")
    check(len(per) == EXPECTED["infs"], f"INF count {len(per)}==109")
    check(len(tokens) == EXPECTED["model_tokens"], f"model tokens {len(tokens)}==315")
    check(len(subsys) == EXPECTED["subsys_lines"], f"&SUBSYS lines {len(subsys)}==90")
    check(len({r for r, _, _ in subsys}) == EXPECTED["subsys_files"], "SUBSYS files==21")
    check(all(re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*\\VEN_QCOM&DEV_[0-9A-Fa-f]{4}&SUBSYS_[A-Za-z0-9]+", t) for _, _, t in subsys),
          "all SUBSYS tokens are <pref>\\VEN_QCOM&DEV_xxxx&SUBSYS_<val>")
    check(not any("SEC07150" in t for _, _, t in tokens), "SEC07150 model tokens==0")
    check(not any("&SUBSYS_" in t and "&REV_" in t for _, _, t in tokens), "SUBSYS+REV combined==0")
    vals = collections.Counter(re.search(r"&SUBSYS_([A-Za-z0-9]+)", t).group(1) for _, _, t in subsys)
    check(dict(vals) == EXPECTED["subsys_values"], f"SUBSYS values {dict(vals)}")
    rev0001 = [(r, l, t) for r, l, t in tokens if "&REV_0001" in t]
    check(len(rev0001) == 2 and all(r.endswith("qcsmmu7150.inf") for r, _, _ in rev0001), f"&REV_0001==2 qcsmmu only {rev0001}")
    check(shapes["ACPI\\QCOMxxxx_plain"] == 168, "ACPI\\QCOMxxxx_plain==168")
    check(shapes["ACPI\\VEN&DEV_plain"] == 5 and shapes["QCMS\\VEN&DEV_plain"] == 1, "VEN&DEV_plain ACPI5/QCMS1")
    check(shapes["ACPI\\VEN&DEV&REV"] == 4, "ACPI VEN&DEV&REV==4 (dxkm2+smmu2)")
    both = only = 0
    for rel, rows in per.items():
        subs = [t for _, t in rows if "&SUBSYS_" in t]
        if not subs: continue
        sdevs = {re.search(r"&DEV_([0-9A-Fa-f]+)", t).group(1).upper() for t in subs}
        pdevs = set()
        for t in [x for _, x in rows if "&SUBSYS_" not in x and "&REV_" not in x]:
            m = re.search(r"&DEV_([0-9A-Fa-f]+)", t) or re.search(r"QCOM([0-9A-Fa-f]{4})", t)
            if m: pdevs.add(m.group(1).upper())
        if sdevs & pdevs: both += 1
        else: only += 1
    check(both == 5 and only == 16, f"co-occurrence both={both} subsys-only={only} (expect 5/16)")
    bt = [t for _, t in per.get("Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf", [])]
    check(bt and all("&SUBSYS_" in t for t in bt), "BT base INF SUBSYS-only (no plain fallback)")
    dx = [t for _, t in per.get("Drivers/Graphics/DXKM/qcdx7150.inf", [])]
    check("ACPI\\QCOM143A" in dx and any("&SUBSYS_IDP07150" in t for t in dx), "DXKM plain+SUBSYS+REV co-occur")
    check(not list(root.rglob("*.dsl")) and not list(root.rglob("*.asl")) and not list(root.rglob("*.aml")),
          "BSP tree has no Moorea DSDT source (.dsl/.asl/.aml==0)")
    plat = root / "docs/PLATIDs.md"
    check(plat.exists() and "IDP07150" in plat.read_text() and "PSUB" in plat.read_text(), "PLATIDs.md PSUB IDP/QRD present")
    return per

def patch_tokens(path):
    out = []
    for line in path.read_text(errors="replace").splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            for t in re.findall(r"[A-Za-z][A-Za-z0-9_]*\\[^\s,]+", line[1:]):
                if "&SUBSYS_" in t or "&REV_" in t: out.append(t.strip())
    return out

def valid_added(tok):
    return bool(re.fullmatch(r"(ACPI|QCMS)\\VEN_QCOM&DEV_[0-9A-Fa-f]{4}&(SUBSYS_[A-Za-z0-9]+|REV_[0-9A-Fa-f]+)", tok))

def run_static():
    print("mode=static (embedded census, post-cleanup)")
    ours = patch_tokens(ROOT / "patches/moorea-a71-subsys.patch") + patch_tokens(ROOT / "patches/uke-wiring-fix.patch")
    subsys_added = [t for t in ours if "&SUBSYS_" in t]
    check(len(subsys_added) == 6, f"our added SUBSYS lines==6 {subsys_added}")
    check(all(valid_added(t) for t in ours), f"all our added SUBSYS/REV tokens format-valid {ours}")
    check(sum(0 if valid_added(t) else 1 for t in ours) == 0, "wrong-format count==0")
    strat = (ROOT / "patches/subsys-strategy.patch").read_text()
    check("NEGATIVE" in strat and "@@" not in strat and "diff --git" not in strat, "strategy patch NEGATIVE comment-only, no hunks")
    dsl = (ROOT / "acpi/merged8/a71-merged8.dsl").read_text().splitlines()
    n = sum(1 for l in dsl if r"Alias (\_SB.PSUB, _SUB)" in l.split("//")[0] or re.search(r"Method\s*\(\s*_SUB", l.split("//")[0]))
    check(n == 58, f"merged8 code _SUB defs==58 ({n})")
    check(any('Name (PSUB, "SEC07150")' in l for l in dsl), "merged8 PSUB SEC07150")
    audit = (ROOT / "acpi/SUBSYS-AUDIT.md").read_text()
    for needle in ["90", "SEC07150", "NEGATIVE", "plain-suffices", "SUBSYS-needed", "315"]:
        check(needle in audit, f"audit contains {needle!r}")

def make_seed(root):
    dst = ROOT / "tmp/phase-subsys/seed-moorea"
    if dst.exists(): shutil.rmtree(dst)
    for p in root.rglob("*.inf"):
        out = dst / p.relative_to(root); out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(p.read_bytes())
    f = dst / "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf"
    t = decode(f).replace("SUBSYS_IDP07150", "SUBSYS_SEC07150", 1)  # shape-token flip
    f.write_bytes(t.encode("utf-16"))
    print(f"seed: flipped IDP07150->SEC07150 in {f} (tree {dst})")
    return dst

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--bsp"); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    bsp = pathlib.Path(args.bsp) if args.bsp else (ROOT / "tmp/phase-subsys/moorea")
    if args.seed:
        if not bsp.exists(): print("FAIL seed needs --bsp <moorea clone>"); return 1
        seed_root = make_seed(bsp)
        print("seed census (must FAIL):")
        run_bsp(seed_root)
        print("RESULT seed FAIL as required" if FAILS else "RESULT seed DID NOT FAIL (bad)")
        return 1 if FAILS else 0
    if bsp.exists(): run_bsp(bsp)
    else: run_static()
    print("RESULT " + ("FAIL" if FAILS else "PASS"))
    return 1 if FAILS else 0

if __name__ == "__main__":
    sys.exit(main())
