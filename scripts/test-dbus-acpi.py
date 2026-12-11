#!/usr/bin/env python3
"""Phase-DBUS harness (stdlib only): DBUS/DPLB/MPTM/QCDB/QDCI/QDIG/MPCS.

Modes:
  default   positive/fragment-present: asserts acpi/extra-dbus.dsl
            (HID in Moorea INF set, MPCS _CRS == stock DT csiphy
            windows/IRQs, _DEP targets in merged3+fragment, DBUS
            CHLD/_STA, no _SUB Alias [no SEC INF], temp
            merged3+fragment iasl 0 errors/0 dup paths).
  --seed / --seed-invented-hid
            temp fragment DBUS HID -> invented QCOM9999; must FAIL.
  negative coverage (both modes): audit table covers all 7 names.

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-dbus/moorea/**/*.inf (109)
  2 manifest    out/driver-manifest.json infs[].hid_codes + subsys_lines
  3 embedded    fallback constants below (relevant codes only)

DT sources ( ../a71-mainline host checkout ):
  sm7150.dtsi / sm7150-samsung-a71.dts (linux-mainline),
  sdmmagpie-camera.dtsi / sdmmagpie.dtsi (linux-android stock).
  Env DBUS_DTDIR overrides the a71-mainline root.

Scratch only under tmp/phase-dbus/ (harness-temp removed by harness;
lane cleanup removes clones). Exit 0 = PASS, 1 = FAIL.
Usage: python3 scripts/test-dbus-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
FRAG = ROOT / "acpi/extra-dbus.dsl"
AUDIT = ROOT / "acpi/DBUS-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-dbus"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-dbus-iasl.log"
SEED = "--seed" in sys.argv or "--seed-invented-hid" in sys.argv
NAMES = ["DBUS", "DPLB", "MPTM", "QCDB", "QDCI", "QDIG", "MPCS"]
EXPECTED_HID = {"DBUS": "QCOM14CF", "DPLB": "QCOM1477", "MPTM": "QCOM14AF",
                "QCDB": "QCOM1461", "QDCI": "QCOM1413", "QDIG": "QCOM1414",
                "MPCS": "QCOM14A4"}
EXPECTED_DEP = {"DBUS": [], "DPLB": [], "MPTM": ["\\_SB.AMSS"], "QCDB": [],
                "QDCI": ["\\_SB.GLNK"], "QDIG": ["\\_SB.GLNK"], "MPCS": []}
FALLBACK_CODES = {"14CF", "1477", "14AF", "1461", "1413", "1414", "14A4",
                  "14D0", "141E"}  # mode 3
DT_CANDIDATES = {
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sdmmagpie-camera.dtsi": ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-camera.dtsi"],
    "sdmmagpie.dtsi": ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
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
    """Scope-aware Device parse (cf. test-auds-acpi.py)."""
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
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "uid": uid, "line": ln, "dep": dep,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs],
                                "irqs": irqs})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def inf_set():
    """Return (codes:set[str], sec_hits:list[str], mode:str). Codes are 4-hex suffixes."""
    clone = TMP / "moorea"
    sec_hits = []
    if clone.is_dir():
        codes = set(); n = 0
        for p in clone.rglob("*.inf"):
            n += 1
            raw = p.read_bytes()
            txt = raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")
            codes |= set(re.findall(r"(?:ACPI\\QCOM|DBUS\\QCOM|VEN_QCOM&DEV_)(\w{4})", txt, re.I))
            for code in EXPECTED_HID.values():
                suffix = code.replace("QCOM", "")
                for line in txt.splitlines():
                    if f"DEV_{suffix}" in line.upper() and "SUBSYS_" in line.upper():
                        sec_hits.append(f"{p.name}:{line.strip()}")
        if codes:
            return codes, sec_hits, f"1 tmp-clone ({clone}, {n} INFs UTF-16 decoded)"
    if MANIFEST.exists():
        d = json.loads(MANIFEST.read_text())
        codes = set()
        for inf in d.get("infs", []):
            codes |= {c.upper() for c in inf.get("hid_codes", [])}
            for line in inf.get("subsys_lines", []):
                for code in EXPECTED_HID.values():
                    suffix = code.replace("QCOM", "")
                    if f"DEV_{suffix}" in str(line).upper():
                        sec_hits.append(str(line).strip())
        if codes:
            return codes, sec_hits, "2 manifest (out/driver-manifest.json infs[].hid_codes/subsys_lines)"
    return set(FALLBACK_CODES), [], "3 embedded fallback constants (Moorea@3a2f39b; no SEC SUBSYS lines)"

def dt_files():
    out = {}
    override = os.environ.get("DBUS_DTDIR")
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

def hid_suffix(hid):
    return hid.upper().replace("QCOM", "") if hid else ""

def main():
    for p, lbl in [(MERGED3, "merged3"), (FRAG, "fragment"), (AUDIT, "audit"), (FIXTURE, "fixture")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text_raw = FRAG.read_text(errors="ignore")
    frag_text = frag_text_raw
    if SEED:
        frag_text = frag_text.replace('"QCOM14CF"', '"QCOM9999"', 1)
        print("INFO seed mode: fragment temp HID QCOM14CF -> invented QCOM9999")
        check('"QCOM9999"' in frag_text, "seed injected invented HID into temp fragment")
    merged = parse_devices(MERGED3.read_text(errors="ignore"))
    frag = parse_devices(frag_text)
    mmap = {d["path"]: d for d in merged}
    fmap = {d["name"]: d for d in frag if d["name"] in NAMES}
    print(f"INFO merged3 devices={len(merged)} fragment devices={[d['name'] for d in frag]}")
    # --- premise: 7 names absent in merged3, no proxy ---
    for n in NAMES:
        check(f"\\_SB.{n}" not in mmap, f"merged3 lacks \\_SB.{n} (gap premise)")
    check(mmap.get("\\_SB.AMSS", {}).get("hid") == "QCOM141E",
          f"merged3 AMSS HID == QCOM141E (got {mmap.get(chr(92)+'_SB.AMSS',{}).get('hid')}) -- matches none of the 7")
    check("\\_SB.GLNK" in mmap, "merged3 has \\_SB.GLNK (QDCI/QDIG _DEP target)")
    check("\\_SB.CAMP" not in mmap, "merged3 lacks \\_SB.CAMP (MPCS _DEP trim premise)")
    check("\\_SB.SAM0" not in mmap and "\\_SB.PROXY" not in mmap,
          "merged3 has no SAM0/PROXY proxy device")
    # --- fixture sister sets ---
    fx = json.loads(FIXTURE.read_text())
    surya = {x["name"]: x for x in fx.get("surya", [])}
    a52q = {x["name"]: x for x in fx.get("a52q", [])}
    for n in NAMES:
        check(n in surya and surya[n]["hid"] == EXPECTED_HID[n],
              f"fixture surya {n} HID == {EXPECTED_HID[n]} (got {surya.get(n,{}).get('hid')}, line {surya.get(n,{}).get('line')})")
        check(n in a52q, f"fixture a52q has {n} (line {a52q.get(n,{}).get('line')}, HID {a52q.get(n,{}).get('hid')})")
    # --- INF set ---
    codes, sec_hits, mode = inf_set()
    print(f"INFO INF HID set mode: {mode}; relevant codes present: {sorted(codes & {'14CF','1477','14AF','1461','1413','1414','14A4','14D0','141E'})}")
    check(not sec_hits, f"no SEC/SUBSYS INF Models line for any of the 7 DEV codes (hits={sec_hits[:3]})")
    # --- DT presence parse ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    dtsi = dts.get("sm7150.dtsi"); a71 = dts.get("sm7150-samsung-a71.dts")
    cam = dts.get("sdmmagpie-camera.dtsi"); stock = dts.get("sdmmagpie.dtsi")
    check(bool(dtsi and a71 and cam and stock),
          "all 4 DT sources located (sm7150.dtsi, a71.dts, sdmmagpie-camera.dtsi, sdmmagpie.dtsi)")
    mpcs_dt_mem, mpcs_dt_irq = [], []
    if dtsi and a71 and cam:
        check(dt_line(dtsi, r'remoteproc_mpss:\s*remoteproc@4080000') is not None,
              f"modem DT: sm7150.dtsi remoteproc_mpss line {dt_line(dtsi, r'remoteproc_mpss:')}")
        check(dt_line(dtsi, r'"qcom,sm7150-mpss-pas"') is not None,
              f"modem DT: sm7150.dtsi qcom,sm7150-mpss-pas line {dt_line(dtsi, r'qcom,sm7150-mpss-pas')}")
        check(dt_line(dtsi, r'label\s*=\s*"modem"') is not None,
              f"modem GLINK DT: sm7150.dtsi glink-edge label modem line {dt_line(dtsi, r'label = \"modem\"')}")
        check(dt_line(a71, r'&remoteproc_mpss') is not None,
              f"A71 DT: &remoteproc_mpss line {dt_line(a71, r'&remoteproc_mpss')}")
        check(dt_line(a71, r'mdm-dsp-thermal') is not None,
              f"MPTM DT corroboration: a71.dts mdm-dsp-thermal line {dt_line(a71, r'mdm-dsp-thermal')}")
        check(dt_count(dtsi, r'(?i)databus|diagbridge|dplbridge|csiphy') == 0 and dt_count(a71, r'(?i)databus|diagbridge|dplbridge|csiphy') == 0,
              "DT absence fact: mainline sm7150.dtsi/a71.dts have 0 databus/diagbridge/dplbridge/csiphy hits (firmware-service / stock-camera-DT only)")
        cam_text = cam.read_text(errors="ignore")
        for idx in range(4):
            node = re.search(rf'cam_csiphy{idx}:[^\{{]*\{{(.*?)\n\t\}};', cam_text, re.S)
            check(node is not None, f"MPCS DT: cam_csiphy{idx} node present in sdmmagpie-camera.dtsi")
            if node:
                rm = re.search(r'reg\s*=\s*<\s*(0x[0-9a-fA-F]+)\s+(0x[0-9a-fA-F]+)>', node.group(1))
                im = re.search(r'interrupts\s*=\s*<\s*0\s+(\d+)', node.group(1))
                check(rm is not None and im is not None, f"MPCS DT csiphy{idx}: reg+interrupts parsed")
                if rm and im:
                    mpcs_dt_mem.append((int(rm.group(1), 16), int(rm.group(2), 16)))
                    mpcs_dt_irq.append(int(im.group(1)) + 32)
        check(mpcs_dt_mem == [(0xACE0000, 0x2000), (0xACE2000, 0x2000), (0xACE4000, 0x2000), (0xACE6000, 0x2000)],
              f"MPCS DT csiphy reg set == surya _CRS windows (got {mpcs_dt_mem})")
        check(mpcs_dt_irq == [0x1FD, 0x1FE, 0x1FF, 0x27F],
              f"MPCS DT csiphy IRQ+32 == surya _CRS IRQs (got {[hex(x) for x in mpcs_dt_irq]})")
    # --- classification table covers all 7 (both modes) ---
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    for line in md.splitlines():
        m = re.match(r"\|\s*(\\_SB\.(DBUS|DPLB|MPTM|QCDB|QDCI|QDIG|MPCS))\s*\|", line)
        if m: rows[m.group(2)] = line
    check(set(rows) == set(NAMES), f"audit classification table covers all 7 names (got {sorted(rows)})")
    for n in NAMES:
        check("ADD-FRAGMENT" in rows.get(n, ""), f"audit verdict {n} == ADD-FRAGMENT")
    # --- mode branch ---
    frag_names = [d["name"] for d in frag]
    if not frag_names:
        print("INFO negative mode: zero-scope fragment; classification coverage only (above)")
        return finish()
    print("INFO positive mode: asserting fragment devices")
    if not SEED:
        seeded = frag_text_raw.replace('"QCOM14CF"', '"QCOM9999"', 1)
        sdev = parse_devices(seeded)
        caught = any((d["hid"] == "QCOM9999") and hid_suffix(d["hid"]) not in codes for d in sdev)
        check(caught, "seed self-check: invented HID QCOM9999 in temp fragment detected (not in INF set)")
    check(frag_names == NAMES, f"fragment devices == 7 names in order (got {frag_names})")
    check(len(frag_names) == len(set(frag_names)), "fragment device names unique")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged3+fragment duplicate device paths == 0 (got {dups[:5]})")
    for n in NAMES:
        d = fmap.get(n)
        check(d is not None, f"fragment has Device({n})")
        if not d: continue
        check(d["hid"] == EXPECTED_HID[n], f"{n} fragment HID == surya {EXPECTED_HID[n]} (got {d['hid']})")
        check(hid_suffix(d["hid"]) in codes, f"{n} HID in INF set (hid={d['hid']})")
        check(d["dep"] == EXPECTED_DEP[n], f"{n} _DEP == {EXPECTED_DEP[n]} (got {d['dep']})")
        known = set(mmap) | {x["path"] for x in frag}
        missing = [t for t in d["dep"] if t not in known]
        check(not missing, f"{n} _DEP targets present in merged3+fragment (missing={missing})")
        if n == "MPCS":
            check(d["crs"] == mpcs_dt_mem, f"MPCS _CRS mem == DT csiphy windows (got {d['crs']})")
            check([v for v, _e in d["irqs"]] == mpcs_dt_irq and all(e for _v, e in d["irqs"]),
                  f"MPCS _CRS IRQs == DT SPI+32, all Edge (got {d['irqs']})")
            check(d["uid"] == "0x18", f"MPCS _UID == 0x18 (got {d['uid']})")
            check("\\_SB.CAMP" not in d["dep"], "MPCS _DEP trimmed: CAMP absent (restore gated on camera lane)")
        else:
            check(not d["crs"] and not d["irqs"], f"{n} has no _CRS (sister pattern; subset vacuous)")
    check(re.search(r'DBUS\\+QCOM14D0', frag_text_raw) is not None,
          "DBUS CHLD child DBUS\\QCOM14D0 present (qclinklocal bind path)")
    check("14D0" in codes, "INF set contains DBUS child code 14D0 (qclinklocal.wp7150.inf)")
    check(re.search(r'Return\s*\(0x0B\)', frag_text_raw) is not None, "DBUS _STA Return(0x0B) verbatim present")
    nsub = len(re.findall(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", strip_comments(frag_text_raw)))
    check(nsub == 0, f"no _SUB Alias in fragment (no SEC SUBSYS INF line); count={nsub}")
    # --- temp merged compile: merged3 + fragment ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    text = MERGED3.read_text(errors="ignore").rstrip().splitlines()
    assert text[-1].strip() == "}" and text[-2].strip() == "}", "merged3 tail shape changed; update harness insert point"
    text[-2:-2] = frag_text.rstrip().splitlines()
    merged_path = COMPILE / "merged-dbus.dsl"
    merged_path.write_text("\n".join(text) + "\n")
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path)],
                       capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged3+fragment iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged3+fragment iasl 0 warnings (got {warns})")
    check("rror 6074" not in out and "rror 6084" not in out, "no iasl duplicate(6074)/dangling-object(6084) errors")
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
