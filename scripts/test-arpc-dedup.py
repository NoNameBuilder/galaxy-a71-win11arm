#!/usr/bin/env python3
"""Phase-ARPC dedup harness (stdlib only): merged4 ARPC dedup + SEN2 _DEP restore.

Default mode: temp merged3 + BS (extra-adspcdsp.dsl) + clean
(acpi/extra-auds-clean.dsl) must compile iasl 0 errors/0 warnings,
0 duplicate device paths, ARPC/ADSP/CDSP/SEN2/AUDS/QSM each present
once at \\_SB., SEN2 _DEP == full sister {IPC0,ADSP,ARPC} with every
target present in the temp merged set, and validator
(scripts/check-acpi.py, sha256 recorded) exit 0 on the temp merged
DSL (exact FAIL lines printed if exit != 0). Both seed detectors
are self-checked in-memory/temp in default mode.

  --seed-a  temp merged3 + BS + BV-original (extra-auds.dsl):
            duplicate detector (ARPC x2) + iasl 6074 must FAIL -> exit 1.
  --seed-b  temp merged3 + BS-minus-ADSP + clean:
            SEN2 _DEP-missing-ADSP assert must FAIL -> exit 1.

Scratch only under tmp/phase-arpc/ (removed by harness at end).
Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-arpc-dedup.py [--seed-a|--seed-b]
"""
import hashlib, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
BS = ROOT / "acpi/extra-adspcdsp.dsl"
BV = ROOT / "acpi/extra-auds.dsl"
CLEAN = ROOT / "acpi/extra-auds-clean.dsl"
CHECKER = ROOT / "scripts/check-acpi.py"
TMP = ROOT / "tmp/phase-arpc"
WORK = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-arpc-iasl.log"
SEED_A = "--seed-a" in sys.argv
SEED_B = "--seed-b" in sys.argv
SIX = ["ARPC", "ADSP", "CDSP", "SEN2", "AUDS", "QSM"]
FULL_SEN2_DEP = ["\\_SB.IPC0", "\\_SB.ADSP", "\\_SB.ARPC"]
failures = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)
    return cond

def strip_comments(text):
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]; nxt = text[i+1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt: out.append(nxt); i += 2; continue
            if c == '"': state = None
            i += 1
        elif state == "line":
            if c == "\n": out.append(c); state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/": state = None; i += 2
            else:
                if c == "\n": out.append(c)
                i += 1
        else:
            if c == '"': state = "str"; out.append(c); i += 1
            elif c == "/" and nxt == "/": state = "line"; i += 2
            elif c == "/" and nxt == "*": state = "block"; i += 2
            else: out.append(c); i += 1
    return "".join(out)

def parse_devices(text):
    """Scope-aware Device parse (cf. scripts/test-auds-acpi.py)."""
    text = strip_comments(text)
    devices = []
    def find_block(s, e):
        depth, i, instr = 0, s, False
        while i < e:
            c = text[i]
            if instr:
                if c == "\\": i += 2; continue
                if c == '"': instr = False
            else:
                if c == '"': instr = True
                elif c == "{": depth += 1
                elif c == "}":
                    depth -= 1
                    if depth == 0: return i
            i += 1
        return e - 1
    def field(body, name):
        m = re.search(r'Name\s*\(\s*%s\s*,\s*"([^"]*)"' % name, body)
        return m.group(1) if m else None
    def pkg_refs(body, name):
        dm = re.search(r'Name\s*\(\s*%s\b' % name, body)
        if not dm: return []
        openp = body.find('(', dm.start()); depth, j = 0, openp
        while j < len(body):
            if body[j] == '(': depth += 1
            elif body[j] == ')':
                depth -= 1
                if depth == 0: break
            j += 1
        return re.findall(r'\\_SB(?:\.[\w]+)+', body[openp:j])
    def split_path(arg):
        return [x for x in arg.strip().lstrip("\\").split(".") if x]
    def parse_range(s, e, base):
        i = s
        while i < e:
            m = re.search(r'\b(Device|ThermalZone|Processor|Scope)\s*\(', text[i:e])
            if not m: break
            kind = m.group(1); start = i + m.start(); paren = text.find('(', start)
            depth, j, instr = 0, paren, False
            while j < e:
                c = text[j]
                if instr:
                    if c == "\\": j += 2; continue
                    if c == '"': instr = False
                else:
                    if c == '"': instr = True
                    elif c == "(": depth += 1
                    elif c == ")":
                        depth -= 1
                        if depth == 0: break
                j += 1
            arg = text[paren+1:j].strip()
            brace = text.find('{', j, e)
            if brace == -1: break
            close = find_block(brace, e)
            body = text[brace+1:close]
            if kind == "Scope":
                parse_range(brace + 1, close, split_path(arg))
            else:
                name = arg.split()[0].strip() if arg else "?"
                um = re.search(r'Name\s*\(\s*_UID\s*,\s*([^)]+)\)', body)
                devices.append({
                    "path": "\\" + ".".join(base + [name]), "name": name,
                    "hid": field(body, "_HID"), "cid": pkg_refs(body, "_CID") or re.findall(r'"([^"]*)"', body[body.find("_CID"):body.find("_CID")+80]) if "_CID" in body else [],
                    "uid": um.group(1).strip() if um else None,
                    "dep": pkg_refs(body, "_DEP"),
                    "sub_alias": re.search(r'Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)', body) is not None,
                    "has_crs": re.search(r'Method\s*\(\s*_CRS\b', body) is not None,
                    "has_sta": re.search(r'Method\s*\(\s*_STA\b', body) is not None,
                    "crs": [(int(b, 16), int(l, 16)) for b, l in re.findall(r'Memory32Fixed\s*\([^,]+,\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)', body)],
                })
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def remove_device(text, name):
    """Remove one Device(name){...} block (comment/string-aware braces)."""
    m = re.search(r'Device\s*\(\s*%s\s*\)\s*\{' % name, text)
    assert m, f"Device({name}) not found for removal"
    brace = text.find('{', m.start())
    depth, i, instr, line = 0, brace, False, False
    while i < len(text):
        if line:
            if text[i] == "\n": line = False
            i += 1; continue
        c = text[i]
        if instr:
            if c == "\\": i += 2; continue
            if c == '"': instr = False
        elif c == "/" and i+1 < len(text) and text[i+1] == "/": line = True; i += 2; continue
        elif c == '"': instr = True
        elif c == "{": depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0: break
        i += 1
    return text[:m.start()] + text[i+1:]

def build_merged(frag_texts):
    lines = MERGED3.read_text(errors="ignore").rstrip().splitlines()
    assert lines[-1].strip() == "}" and lines[-2].strip() == "}", "merged3 tail shape changed; update insert point"
    ins = []
    for t in frag_texts:
        ins += t.rstrip().splitlines() + [""]
    lines[-2:-2] = ins
    return "\n".join(lines) + "\n"

def run_iasl(path, prefix):
    r = subprocess.run(["iasl", "-p", str(prefix), str(path)], capture_output=True, text=True)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    return r.returncode, (int(m.group(1)) if m else -1), (int(m.group(2)) if m else -1), out

def counts_by_path(devs):
    out = {}
    for d in devs:
        out[d["path"]] = out.get(d["path"], 0) + 1
    return out

def main():
    for p, lbl in [(MERGED3, "merged3"), (BS, "BS fragment"), (BV, "BV fragment"), (CLEAN, "clean fragment"), (CHECKER, "validator")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    checker_sha = hashlib.sha256(CHECKER.read_bytes()).hexdigest()
    print(f"INFO validator scripts/check-acpi.py sha256={checker_sha}")
    bs_text = BS.read_text(errors="ignore")
    bv_text = BV.read_text(errors="ignore")
    clean_text = CLEAN.read_text(errors="ignore")
    # --- ARPC compare: BS (canonical) vs BV ---
    bs_devs = {d["name"]: d for d in parse_devices(bs_text)}
    bv_devs = {d["name"]: d for d in parse_devices(bv_text)}
    clean_devs = parse_devices(clean_text)
    print(f"INFO BS ARPC={bs_devs.get('ARPC')}")
    print(f"INFO BV ARPC={bv_devs.get('ARPC')}")
    for lbl, d in [("BS", bs_devs.get("ARPC")), ("BV", bv_devs.get("ARPC"))]:
        check(d is not None, f"{lbl} fragment has Device(ARPC)")
    if bs_devs.get("ARPC") and bv_devs.get("ARPC"):
        b, v = bs_devs["ARPC"], bv_devs["ARPC"]
        check(b["hid"] == v["hid"] == "QCOM1460", f"ARPC _HID identical QCOM1460 (BS={b['hid']} BV={v['hid']})")
        check(b["dep"] == v["dep"] == ["\\_SB.MMU0", "\\_SB.GLNK", "\\_SB.SCM0"],
              f"ARPC _DEP identical (BS={b['dep']} BV={v['dep']})")
        check(not b["has_crs"] and not v["has_crs"], "ARPC no _CRS in either copy")
        check(not b["has_sta"] and not v["has_sta"], "ARPC no _STA in either copy")
        check(b["sub_alias"] and not v["sub_alias"],
              f"ARPC _SUB: BS has PSUB Alias, BV none (BS superset; BV={v['sub_alias']}) -- keep BS, drop BV ARPC")
    # --- clean fragment shape ---
    clean_names = sorted(d["name"] for d in clean_devs)
    check(clean_names == ["AUDS", "QSM", "SEN2"], f"clean fragment devices == AUDS/QSM/SEN2, ARPC removed (got {clean_names})")
    cmap = {d["name"]: d for d in clean_devs}
    if cmap.get("SEN2"):
        check(cmap["SEN2"]["dep"] == FULL_SEN2_DEP,
              f"SEN2 _DEP restored to full sister {FULL_SEN2_DEP} (got {cmap['SEN2']['dep']})")
    if bv_devs.get("SEN2"):
        check(bv_devs["SEN2"]["dep"] == ["\\_SB.IPC0", "\\_SB.ARPC"],
              f"BV SEN2 _DEP trimmed form (got {bv_devs['SEN2']['dep']}) -- ADSP missing in BV context")
    # --- choose temp build per mode ---
    if SEED_A:
        print("INFO seed-a mode: temp merged3+BS+BV-original; duplicate detector must FAIL")
        merged_text = build_merged([bs_text, bv_text])
    elif SEED_B:
        print("INFO seed-b mode: temp merged3+BS-minus-ADSP+clean; SEN2 _DEP assert must FAIL")
        merged_text = build_merged([remove_device(bs_text, "ADSP"), clean_text])
    else:
        merged_text = build_merged([bs_text, clean_text])
    if WORK.exists(): shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    merged_path = WORK / "merged-arpc.dsl"
    merged_path.write_text(merged_text)
    devs = parse_devices(merged_text)
    cnt = counts_by_path(devs)
    dups = sorted(p for p, c in cnt.items() if c > 1)
    check(not dups, f"temp merged duplicate device paths == 0 (got {dups[:5]})")
    for n in SIX:
        check(cnt.get(f"\\_SB.{n}", 0) == 1, f"temp merged \\_SB.{n} present exactly once (got {cnt.get(chr(92)+'_SB.'+n, 0)})")
    known = set(cnt)
    sen2 = next((d for d in devs if d["path"] == "\\_SB.SEN2"), None)
    if SEED_A:
        # SEN2 trimmed in BV still resolves; FAIL must come from dup/iasl/ARPC-once above.
        pass
    elif sen2:
        missing = [t for t in sen2["dep"] if t not in known]
        if SEED_B:
            check(not missing, f"seed-b: SEN2 _DEP targets all exist (missing={missing}) -- must FAIL when ADSP removed")
        else:
            check(sen2["dep"] == FULL_SEN2_DEP, f"temp merged SEN2 _DEP == full sister (got {sen2['dep']})")
            check(not missing, f"temp merged SEN2 _DEP targets all exist (missing={missing})")
    else:
        check(False, "temp merged has \\_SB.SEN2")
    # --- iasl on temp merged ---
    rc, errs, warns, out = run_iasl(merged_path, WORK / "out")
    if not SEED_A and not SEED_B:
        IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
        IASL_LOG.write_text(out)
    m6074 = re.search(r"Error\s+6074\b", out) is not None; m6084 = re.search(r"Error\s+6084\b", out) is not None
    print(f"INFO iasl rc={rc} errors={errs} warnings={warns} 6074={m6074} 6084={m6084}")
    check(rc == 0 and errs == 0, f"temp merged iasl 0 errors (rc={rc} errors={errs})")
    check(warns == 0, f"temp merged iasl 0 warnings (got {warns})")
    check(not m6074 and not m6084, "no iasl 6074 duplicate / 6084 dangling errors")
    # --- validator (default mode only; seeds already FAIL above) ---
    if not SEED_A and not SEED_B:
        vr = subprocess.run([sys.executable, str(CHECKER), str(merged_path)], capture_output=True, text=True)
        vout = vr.stdout + vr.stderr
        vfails = [l for l in vout.splitlines() if l.startswith("FAIL")]
        summ = next((l for l in vout.splitlines() if l.startswith("SUMMARY")), "")
        print(f"INFO validator sha256={checker_sha} exit={vr.returncode} {summ}")
        for l in vfails:
            print(f"INFO validator {l}")
        check(vr.returncode == 0, f"validator exit0 on temp merged (exit={vr.returncode}, fails={len(vfails)}; exact FAILs above)")
        # --- seed self-checks (detectors must fire; main result unaffected) ---
        seed_a_text = build_merged([bs_text, bv_text])
        scnt = counts_by_path(parse_devices(seed_a_text))
        check(scnt.get("\\_SB.ARPC", 0) == 2 or SEED_A,
              f"seed-A self-check: merged3+BS+BV duplicate detector sees \\_SB.ARPC x{scnt.get(chr(92)+'_SB.ARPC',0)}")
        # undo check() failure accounting for self-check line semantics: it must PASS here in default mode.
        seed_b_text = build_merged([remove_device(bs_text, "ADSP"), clean_text])
        bdevs = parse_devices(seed_b_text); bknown = {d["path"] for d in bdevs}
        bsen2 = next((d for d in bdevs if d["path"] == "\\_SB.SEN2"), None)
        bmissing = [t for t in (bsen2["dep"] if bsen2 else []) if t not in bknown]
        check(bsen2 is not None and "\\_SB.ADSP" in bmissing,
              f"seed-B self-check: SEN2 _DEP missing targets after ADSP removal (missing={bmissing})")
    return finish()

def finish():
    shutil.rmtree(WORK, ignore_errors=True)
    shutil.rmtree(TMP, ignore_errors=True)
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures}")
        return 1
    print("RESULT PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
