#!/usr/bin/env python3
"""Phase-SSVC harness (stdlib only): SSVC header-only fragment.

Modes:
  default   positive/fragment-present: asserts acpi/extra-ssvc.dsl
            (HID in Moorea INF set, _DEP == sister {IPC0,QDIG} and
            targets in merged5+fragment, _CID/_UID verbatim, no
            _CRS/no _SUB Alias, temp merged5+fragment iasl 0/0,
            dup paths 0).
  --seed    temp fragment _DEP target \\_SB.QDIG -> \\_SB.QXXX;
            target-presence assert must FAIL (exit 1).
            Normal mode self-checks the detector in-memory.

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-ssvc/moorea/**/*.inf (109)
  2 manifest    out/driver-manifest.json infs[].hid_codes + subsys_lines
  3 embedded    fallback constants below (relevant code only)

DT sources ( ../a71-mainline host checkout ):
  sm7150.dtsi / sm7150-samsung-a71.dts (linux-mainline),
  sdmmagpie.dtsi (linux-android stock), stock-a71.dts.
  Env SSVC_DTDIR overrides the a71-mainline root.

Scratch only under tmp/phase-ssvc/ (harness-temp removed by harness;
lane cleanup removes clones). Exit 0 = PASS, 1 = FAIL.
Usage: python3 scripts/test-ssvc-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
FRAG = ROOT / "acpi/extra-ssvc.dsl"
AUDIT = ROOT / "acpi/SSVC-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-ssvc"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-ssvc-iasl.log"
SEED = "--seed" in sys.argv
EXPECTED_HID = "QCOM1491"
EXPECTED_CID = ["ACPIQCOM1491"]
EXPECTED_DEP = ["\\_SB.IPC0", "\\_SB.QDIG"]
SISTER = {"surya": ("QCOM1491", 41326), "a52q": ("QCOM0491", 52167)}
FALLBACK_CODES = {"1491"}  # mode 3
DT_CANDIDATES = {
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sdmmagpie.dtsi": ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
    "stock-a71.dts": ["stock-a71.dts"],
}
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
    """Scope-aware Device parse (cf. test-dbus-acpi.py)."""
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
    def hid_of(body):
        hid = None; cid = []; uid = None
        m = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]*)"', body)
        if m: hid = m.group(1)
        nm = re.search(r'Name\s*\(\s*_CID\b', body)
        if nm:
            openp = body.find('(', nm.start()); depth, j = 0, openp
            while j < len(body):
                if body[j] == '(': depth += 1
                elif body[j] == ')':
                    depth -= 1
                    if depth == 0: break
                j += 1
            cid = re.findall(r'"([^"]*)"', body[openp:j])
        um = re.search(r'Name\s*\(\s*_UID\s*,\s*([^)]+)\)', body)
        if um: uid = um.group(1).strip()
        return hid, cid, uid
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
            ln = text.count("\n", 0, start) + 1
            if kind == "Scope":
                parse_range(brace + 1, close, split_path(arg))
            else:
                name = arg.split()[0].strip() if arg else "?"
                full = "\\" + ".".join(base + [name])
                hid, cid, uid = hid_of(body)
                dep = []
                dm = re.search(r'Name\s*\(\s*_DEP\b', body)
                if dm:
                    openp = body.find('(', dm.start()); depth2, j2 = 0, openp
                    while j2 < len(body):
                        if body[j2] == '(': depth2 += 1
                        elif body[j2] == ')':
                            depth2 -= 1
                            if depth2 == 0: break
                        j2 += 1
                    dep = re.findall(r'\\_SB(?:\.[\w]+)+', body[openp:j2])
                crs = re.findall(r'Memory32Fixed\s*\([^,]+,\s*(0x[0-9A-Fa-f]+)\s*,\s*(0x[0-9A-Fa-f]+)', body)
                irqs = []
                for im in re.finditer(r'Interrupt\s*\(([^)]*)\)\s*\{([^}]*)\}', body):
                    for tok in re.findall(r'0[xX][0-9A-Fa-f]+|\d+', im.group(2)):
                        irqs.append((int(tok, 0), "Edge" in im.group(1)))
                has_crs = re.search(r'Method\s*\(\s*_CRS\b', body) is not None
                has_sta = re.search(r'Method\s*\(\s*_STA\b', body) is not None
                has_dsm = re.search(r'Method\s*\(\s*_DSM\b', body) is not None
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "uid": uid, "line": ln, "dep": dep,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs],
                                "irqs": irqs, "has_crs": has_crs,
                                "has_sta": has_sta, "has_dsm": has_dsm})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def inf_set():
    """Return (codes:set[str], sec_hits:list[str], mode:str)."""
    clone = TMP / "moorea"
    sec_hits = []
    if clone.is_dir():
        codes = set(); n = 0
        for p in clone.rglob("*.inf"):
            n += 1
            raw = p.read_bytes()
            txt = raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")
            codes |= set(re.findall(r"(?:ACPI\\QCOM|VEN_QCOM&DEV_)(\w{4})", txt, re.I))
            for line in txt.splitlines():
                if "DEV_1491" in line.upper() and "SUBSYS_" in line.upper():
                    sec_hits.append(f"{p.name}:{line.strip()}")
        if codes:
            return codes, sec_hits, f"1 tmp-clone ({clone}, {n} INFs UTF-16 decoded)"
    if MANIFEST.exists():
        d = json.loads(MANIFEST.read_text())
        codes = set()
        for inf in d.get("infs", []):
            codes |= {c.upper() for c in inf.get("hid_codes", [])}
            for line in inf.get("subsys_lines", []):
                if "DEV_1491" in str(line).upper():
                    sec_hits.append(str(line).strip())
        if codes:
            return codes, sec_hits, "2 manifest (out/driver-manifest.json infs[].hid_codes/subsys_lines)"
    return set(FALLBACK_CODES), [], "3 embedded fallback constants (Moorea@3a2f39b; no SUBSYS line for 1491)"

def dt_files():
    out = {}
    override = os.environ.get("SSVC_DTDIR")
    roots = [pathlib.Path(override)] if override else [ROOT.parent / "a71-mainline"]
    for name, rels in DT_CANDIDATES.items():
        for r in roots:
            for rel in rels:
                p = r / rel
                if p.exists():
                    out[name] = p; break
            if name in out: break
    return out

def dt_line(path, pat):
    if not path: return None
    for i, l in enumerate(path.read_text(errors="ignore").splitlines(), 1):
        if re.search(pat, l): return i
    return None

def dt_count(path, pat):
    if not path: return -1
    return sum(1 for l in path.read_text(errors="ignore").splitlines() if re.search(pat, l))

def main():
    for p, lbl in [(MERGED5, "merged5"), (FRAG, "fragment"), (AUDIT, "audit")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text_raw = FRAG.read_text(errors="ignore")
    frag_text = frag_text_raw
    if SEED:
        frag_text = frag_text.replace("\\_SB.QDIG", "\\_SB.QXXX", 1)
        print("INFO seed mode: fragment temp _DEP target \\_SB.QDIG -> \\_SB.QXXX")
        check("\\_SB.QXXX" in frag_text, "seed injected renamed _DEP target into temp fragment")
    merged = parse_devices(MERGED5.read_text(errors="ignore"))
    frag = parse_devices(frag_text)
    mmap = {}
    for d in merged:
        mmap.setdefault(d["path"], []).append(d)
    ipc0 = mmap.get("\\_SB.IPC0", [])
    qdig = mmap.get("\\_SB.QDIG", [])
    print(f"INFO merged5 devices={len(merged)} fragment devices={[d['name'] for d in frag]}")
    # --- premise: SSVC absent pre, _DEP targets present ---
    check("\\_SB.SSVC" not in mmap and all(d["name"] != "SSVC" for d in merged),
          "merged5 lacks \\_SB.SSVC (pre-fragment premise; comment mentions only)")
    check(len(ipc0) == 1 and ipc0[0]["hid"] == "QCOM140E",
          f"merged5 has \\_SB.IPC0 once, HID QCOM140E (got {[ (d['name'], d['hid']) for d in ipc0]})")
    check(len(qdig) == 1 and qdig[0]["hid"] == "QCOM1414",
          f"merged5 has \\_SB.QDIG once, HID QCOM1414 (got {[(d['name'], d['hid']) for d in qdig]})")
    check("\\_SB.GLNK" in mmap, "merged5 has \\_SB.GLNK (beneath IPC0/QDIG)")
    # --- fixture sister sets ---
    if FIXTURE.exists():
        fx = json.loads(FIXTURE.read_text())
        surya = {x["name"]: x for x in fx.get("surya", [])}
        a52q = {x["name"]: x for x in fx.get("a52q", [])}
        s = surya.get("SSVC", {}); a = a52q.get("SSVC", {})
        check(s.get("hid") == SISTER["surya"][0] and s.get("cid") == EXPECTED_CID and str(s.get("uid")) == "Zero",
              f"fixture surya SSVC HID/CID/UID == {SISTER['surya'][0]}/{EXPECTED_CID}/Zero (got {s})")
        check(a.get("hid") == SISTER["a52q"][0],
              f"fixture a52q SSVC HID == {SISTER['a52q'][0]} SM7125 spelling, not used (got {a.get('hid')})")
    else:
        print("INFO fixture absent; embedded sister constants only")
    # --- INF set ---
    codes, sec_hits, mode = inf_set()
    print(f"INFO INF HID set mode: {mode}; 1491 present: {'1491' in codes}")
    check("1491" in codes, "INF set contains 1491 (qcshutdownsvc.inf ACPI\\QCOM1491)")
    check(not sec_hits, f"no SUBSYS INF Models line for DEV_1491 (hits={sec_hits[:3]})")
    # --- DT trace ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    check(len(dts) == 4, "all 4 DT sources located (sm7150.dtsi, a71.dts, sdmmagpie.dtsi, stock-a71.dts)")
    for name, p in dts.items():
        check(dt_count(p, r'(?i)\bssvc\b|shutdown[_-]?svc|[Qq]com1491|\b1491\b') == 0,
              f"DT absence fact: {name} has 0 ssvc/shutdownsvc/1491 hits (no per-service AP node)")
    dtsi = dts.get("sm7150.dtsi"); a71 = dts.get("sm7150-samsung-a71.dts")
    if dtsi and a71:
        check(dt_line(dtsi, r'remoteproc_mpss:\s*remoteproc@4080000') is not None,
              f"modem DT channel: sm7150.dtsi remoteproc_mpss line {dt_line(dtsi, r'remoteproc_mpss:')}")
        check(dt_line(dtsi, r'label\s*=\s*"modem"') is not None,
              f"modem GLINK DT: sm7150.dtsi glink-edge label modem line {dt_line(dtsi, r'label = \"modem\"')}")
        check(dt_line(a71, r'&remoteproc_mpss') is not None,
              f"A71 DT enablement: &remoteproc_mpss line {dt_line(a71, r'&remoteproc_mpss')}")
    # --- audit coverage (both modes) ---
    md = AUDIT.read_text(errors="ignore")
    row = next((l for l in md.splitlines() if re.match(r"\|\s*\\_SB\.SSVC\s*\|", l)), "")
    check(bool(row), "audit classification table has \\_SB.SSVC row")
    check("ADD-FRAGMENT" in row, f"audit verdict SSVC == ADD-FRAGMENT (row: {row[:120]})")
    # --- fragment asserts ---
    frag_names = [d["name"] for d in frag]
    if not frag_names:
        print("INFO negative mode: zero-scope fragment; premise/coverage asserts only (above)")
        return finish()
    print("INFO positive mode: asserting fragment device")
    if not SEED:
        seeded = frag_text_raw.replace("\\_SB.QDIG", "\\_SB.QXXX", 1)
        sdev = parse_devices(seeded)
        smap = {d["name"]: d for d in sdev}
        known0 = set(mmap) | {x["path"] for x in sdev}
        caught = "SSVC" in smap and any(t not in known0 for t in smap["SSVC"]["dep"])
        check(caught, "seed self-check: renamed _DEP target \\_SB.QXXX in temp fragment detected (target absent)")
    check(frag_names == ["SSVC"], f"fragment devices == [SSVC] (got {frag_names})")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged5+fragment duplicate device paths == 0 (got {dups[:5]})")
    d = next((x for x in frag if x["name"] == "SSVC"), None)
    check(d is not None, "fragment has Device(SSVC)")
    if d:
        check(d["hid"] == EXPECTED_HID, f"SSVC fragment HID == surya {EXPECTED_HID} (got {d['hid']})")
        check(d["hid"].upper().replace("QCOM", "") in codes, f"SSVC HID in INF set (hid={d['hid']})")
        check(d["cid"] == EXPECTED_CID, f"SSVC _CID == {EXPECTED_CID} verbatim (got {d['cid']})")
        check(d["uid"] == "Zero", f"SSVC _UID == Zero verbatim (got {d['uid']})")
        check(d["dep"] == EXPECTED_DEP, f"SSVC _DEP == {EXPECTED_DEP} (got {d['dep']})")
        known = set(mmap) | {x["path"] for x in frag}
        missing = [t for t in d["dep"] if t not in known]
        check(not missing, f"SSVC _DEP targets present in merged5+fragment (missing={missing})")
        check(not d["has_crs"] and not d["crs"] and not d["irqs"],
              "SSVC has no _CRS (sister pattern; DT subset vacuous: 0 DT windows/IRQs to validate)")
        check(not d["has_sta"] and not d["has_dsm"], "SSVC has no _STA/_DSM (sister pattern verbatim)")
    nsub = len(re.findall(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", strip_comments(frag_text_raw)))
    check(nsub == 0, f"no _SUB Alias in fragment (no SUBSYS INF line for 1491); count={nsub}")
    # --- temp merged5 + fragment compile ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    base = MERGED5.read_text(errors="ignore")
    marker = "\n    }\n}"
    idx = base.rfind(marker)
    check(idx != -1, "merged5 tail marker found (insert before final \\_SB close pair)")
    if idx == -1: return finish()
    merged_path = COMPILE / "merged-ssvc.dsl"
    merged_path.write_text(base[:idx] + "\n" + frag_text.rstrip() + base[idx:] + "\n")
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path)],
                       capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged5+fragment iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged5+fragment iasl 0 warnings (got {warns})")
    check(not re.search(r"Error\s+(6074|6084)\b", out), "no iasl duplicate(6074)/dangling-object(6084) errors")
    shutil.rmtree(COMPILE, ignore_errors=True)
    return finish()

def finish():
    shutil.rmtree(COMPILE, ignore_errors=True)
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures): {failures}")
        return 1
    print("RESULT PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
