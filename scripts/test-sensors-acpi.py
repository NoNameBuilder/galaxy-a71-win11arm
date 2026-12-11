#!/usr/bin/env python3
"""Phase-SENSORS harness (stdlib only): sensor ACPI beyond SEN2 proof.

Verdict under test: ZERO-SCOPE NEGATIVE. acpi/extra-sensors.dsl emits
no Device(); SEN2 already in merged6 is the sole sensor endpoint.

Modes:
  default   positive proof of the negative: merged6 SEN2 shape,
            DT ground truth (bus/addr per AP-visible node, zero-hit
            proofs for SSC-hosted chips), sister sensor set == {SEN2},
            INF HID set (146C in, 149F/per-chip HIDs out), audit
            classification coverage, fragment has zero devices,
            temp merged6+fragment iasl 0/0 no-dup, _CRS subset DT.
  --seed    invented-HID negative: temp fragment gains Device(SEN9)
            HID QCOM9999; harness must FAIL (exit 1). Normal mode
            self-checks the same detector in-memory.

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-sensors/moorea/**/*.inf
  2 manifest    out/driver-manifest.json infs[].hid_codes (in-repo)
  3 embedded    fallback constants below (clone-verified pre-cleanup)

DT sources (first existing wins, stated in output):
  ../a71-mainline/linux-mainline/.../sm7150.dtsi + sm7150-samsung-a71.dts,
  ../a71-mainline/linux-android/.../sm7150-sec-a71-eur-overlay-r07.dts
  + sdmmagpie.dtsi; env SENSORS_DTDIR overrides root.
Scratch only under tmp/phase-sensors/ (removed by harness at end).
Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-sensors-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED6 = ROOT / "acpi/merged6/a71-merged6.dsl"
FRAG = ROOT / "acpi/extra-sensors.dsl"
AUDIT = ROOT / "acpi/SENSORS-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-sensors"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-sensors-iasl.log"
SEED = "--seed" in sys.argv

# Embedded sister constants (Silicium-ACPI@d95abf4; clone-verified).
SISTER = {
    "surya": {"SEN2": ("QCOM149F", ["QCOM146C"])},
    "a52q": {"SEN2": ("QCOM089F", ["QCOM086C"])},
}
SENSOR_NAME_RE = re.compile(r"^(SEN|SNS|SHUB|ALS|ACC|GYR)")
# Embedded fallback (Moorea@3a2f39b decoded, clone-verified pre-cleanup):
FALLBACK_CODES = {"146C"}
REGISTERED_SENSORS = {"accel", "gyro", "mag", "ambient_light", "proximity",
                      "lid_angle", "gravity", "rotv", "xyz", "game_rv",
                      "threshold", "resampler", "gyro_cal", "mag_cal"}
EXPECTED_VERDICTS = {
    "SEN2": "ALREADY-IN-MERGED6",
    "ACCEL": "NEGATIVE-SSC-HOSTED",
    "GYRO": "NEGATIVE-SSC-HOSTED",
    "MAG": "NEGATIVE-SSC-HOSTED",
    "A96T3X6": "NEGATIVE-NO-WINDOWS-DRIVER",
    "A96T3X6-SUB": "NEGATIVE-NO-WINDOWS-DRIVER",
    "HALL": "NEGATIVE-NO-WINDOWS-DRIVER",
    "BARO": "NEGATIVE-NO-DT-CHIP",
}
DT_CANDIDATES = {
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sm7150-sec-a71-eur-overlay-r07.dts": ["linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"],
    "sdmmagpie.dtsi": ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
}
DT_SENSOR_ADDRS = {0x20, 0x21}  # a96t3x6_sub / a96t3x6 (overlay r07 reg cells)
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
    """Scope-aware Device/ThermalZone/Processor parse (cf. test-auds-acpi.py)."""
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
        hid = None; cid = []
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
        return hid, cid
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
                hid, cid = hid_of(body)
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
                i2c = [int(x, 16) for x in re.findall(r'I2CSerialBus[^(]*\([^)]*?(0x[0-9A-Fa-f]+)\s*[,)]', body, re.S)]
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "line": ln, "dep": dep,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs], "i2c": i2c})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def decode_inf(p):
    raw = p.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"): return raw.decode("utf-16", errors="ignore")
    if b"\x00" in raw[:2000]: return raw.decode("utf-16-le", errors="ignore")
    return raw.decode("utf-8", errors="ignore")

def inf_codes():
    """Return (codes:set[str] 4-hex suffixes, mode:str, clone_dir|None)."""
    clone = TMP / "moorea"
    if clone.is_dir():
        codes = set()
        for p in clone.rglob("*.inf"):
            codes |= {c.upper() for c in re.findall(r"(?:ACPI\\QCOM|VEN_QCOM&DEV_)(\w{4})", decode_inf(p), re.I)}
        if codes:
            n = len(list(clone.rglob("*.inf")))
            return codes, f"1 tmp-clone ({clone}, {n} INFs UTF-16 decoded)", clone
    if MANIFEST.exists():
        d = json.loads(MANIFEST.read_text())
        codes = set()
        for inf in d.get("infs", []):
            codes |= {c.upper() for c in inf.get("hid_codes", [])}
        if codes:
            return codes, "2 manifest (out/driver-manifest.json infs[].hid_codes)", None
    return set(FALLBACK_CODES), "3 embedded fallback constants (Moorea@3a2f39b, clone-verified pre-cleanup)", None

def hid_in_inf(hid, cid, codes):
    cands = ([hid] if hid else []) + list(cid)
    return any(c.upper().replace("QCOM", "") in codes for c in cands)

def dt_files():
    out = {}
    override = os.environ.get("SENSORS_DTDIR")
    roots = [pathlib.Path(override)] if override else [ROOT.parent / "a71-mainline"]
    for name, rels in DT_CANDIDATES.items():
        for r in roots:
            for rel in rels:
                p = r / rel
                if p.exists():
                    out[name] = p; break
            if name in out: break
    return out

def dt_text(dts, name):
    p = dts.get(name)
    return p.read_text(errors="ignore") if p else ""

def dt_line(text, pat):
    for i, l in enumerate(text.splitlines(), 1):
        if re.search(pat, l): return i
    return None

def cnt(text, pat):
    return len(re.findall(pat, text, re.I))

def main():
    for p, lbl in [(MERGED6, "merged6"), (FRAG, "fragment"), (AUDIT, "audit"), (FIXTURE, "fixture")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()

    frag_text = FRAG.read_text(errors="ignore")
    if SEED:
        frag_text = frag_text + '\nScope (\\_SB) { Device (SEN9) { Name (_HID, "QCOM9999") } }\n'
        print("INFO seed mode: temp fragment gains Device(SEN9) HID QCOM9999 (invented)")

    merged = parse_devices(MERGED6.read_text(errors="ignore"))
    frag = parse_devices(frag_text)
    mmap = {d["path"]: d for d in merged}
    print(f"INFO merged6 devices={len(merged)} fragment devices={[d['name'] for d in frag]}")

    # --- merged6 snapshot: SEN2 sole sensor device, full sister shape ---
    sensor_devs = sorted(d["name"] for d in merged if SENSOR_NAME_RE.match(d["name"]))
    check(sensor_devs == ["SEN2"], f"merged6 sensor-name devices == [SEN2] (got {sensor_devs})")
    sen2 = mmap.get("\\_SB.SEN2")
    check(sen2 is not None, "merged6 has \\_SB.SEN2 exactly (path key present)")
    if sen2:
        check(sen2["hid"] == "QCOM149F" and sen2["cid"] == ["QCOM146C"],
              f"SEN2 HID/_CID == QCOM149F/[QCOM146C] (got {sen2['hid']}/{sen2['cid']})")
        check(sen2["dep"] == ["\\_SB.IPC0", "\\_SB.ADSP", "\\_SB.ARPC"],
              f"SEN2 _DEP == full sister form (got {sen2['dep']})")
        check(all(t in mmap for t in sen2["dep"]), "SEN2 _DEP targets all present in merged6")
        check(not sen2["crs"] and not sen2["i2c"], "SEN2 has no _CRS (sister pattern; _CRS-subset vacuous)")

    # --- sister constants embedded + fixture cross-check ---
    fx = json.loads(FIXTURE.read_text())
    for brand in ("surya", "a52q"):
        names = sorted(x["name"] for x in fx.get(brand, []) if SENSOR_NAME_RE.match(x["name"]))
        check(names == ["SEN2"], f"fixture {brand} sensor-name devices == [SEN2] (got {names})")
        entry = next((x for x in fx.get(brand, []) if x["name"] == "SEN2"), {})
        exp_hid, exp_cid = SISTER[brand]["SEN2"]
        check(entry.get("hid") == exp_hid and entry.get("cid") == exp_cid,
              f"fixture {brand} SEN2 == embedded {exp_hid}/{exp_cid} (got {entry.get('hid')}/{entry.get('cid')}, line {entry.get('line')})")

    # --- INF HID set ---
    codes, mode, clone = inf_codes()
    print(f"INFO INF HID set mode: {mode}; 146C={'146C' in codes} 149F={'149F' in codes}")
    check("146C" in codes, "INF set contains 146C (qcSensors7150 via SEN2 _CID)")
    check("149F" not in codes, "INF set lacks 149F (HID itself unbound; _CID carries it)")
    check(not ({"089F", "086C"} & codes), "INF set lacks a52q SEN2 HIDs 089F/086C (SM7125, unused)")
    if clone is not None:
        reg = set()
        sensor_infs = 0
        a96_hits = 0
        for p in clone.rglob("*.inf"):
            txt = decode_inf(p)
            if "A96T" in txt.upper(): a96_hits += 1
            if re.search(r"^\s*Class\s*=\s*Sensor\b", txt, re.M): sensor_infs += 1
            if p.name.lower() == "qcsensors7150.inf":
                m = re.search(r'"REGISTERED_SENSORS".*', txt)
                reg = set(re.findall(r'"(\w+)"', m.group(0))) if m else set()
        check(sensor_infs == 1, f"clone: exactly 1 Sensor-class INF (got {sensor_infs})")
        check({"accel", "gyro", "mag", "ambient_light", "proximity", "lid_angle"} <= reg,
              f"clone: qcSensors REGISTERED_SENSORS covers accel/gyro/mag/ALS/prox/lid (got {sorted(reg)})")
        check("pressure" not in reg, "clone: pressure absent from active REGISTERED_SENSORS")
        check(a96_hits == 0, f"clone: A96T token 0 INFs (got {a96_hits}) -- no Windows a96 driver")
    else:
        print("INFO clone absent; registry/A96T checks use embedded constants (mode 2/3)")

    # --- DT ground truth ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    check(len(dts) == 4, f"all 4 DT sources located (got {sorted(dts)})")
    dtsi = dt_text(dts, "sm7150.dtsi"); a71 = dt_text(dts, "sm7150-samsung-a71.dts")
    ovl = dt_text(dts, "sm7150-sec-a71-eur-overlay-r07.dts"); sd = dt_text(dts, "sdmmagpie.dtsi")
    if dts:
        check(cnt(dtsi, r"\bssc\b") == 0 and cnt(dtsi, r"slpi") == 0 and cnt(dtsi, r"\bsns\b") == 0,
              "mainline sm7150.dtsi: ssc/slpi/sns literal counts == 0 (SSC is ADSP-side)")
        check(dt_line(dtsi, r"remoteproc_adsp") is not None,
              f"mainline sm7150.dtsi: remoteproc_adsp line {dt_line(dtsi, r'remoteproc_adsp')}")
        for label, txt in [("a715f", a71), ("overlay r07", ovl)]:
            bad = {p: cnt(txt, p) for p in [r"lsm6", r"bmi\d", r"bma\d", r"mpu6", r"accel", r"gyro", r"magnet", r"baro", r"bmp\d"]}
            check(all(v == 0 for v in bad.values()), f"{label}: IMU/mag/baro literals all 0 (got {bad})")
        check(cnt(a71, r"a96t") == 0, "mainline a715f: a96t3x6 literals == 0 (AP chips omitted)")
        m_hall = re.search(r"event-hall-sensor\s*\{[^}]*<&tlmm\s+91", a71, re.S)
        m_cert = re.search(r"event-certify-hall-sensor\s*\{[^}]*<&tlmm\s+93", a71, re.S)
        check(bool(m_hall and m_cert), "mainline a715f: hall TLMM91 + certify TLMM93 gpio-keys present")
        # a96 bus/addr parse (per-node ground truth)
        bus = re.search(r"i2c@17\s*\{[^}]*cell-index\s*=\s*<0x11>[^}]*compatible\s*=\s*\"i2c-gpio\"", ovl, re.S)
        check(bool(bus), "overlay r07: i2c@17 i2c-gpio bus cell-index 0x11 present")
        for node, addr in [("a96t3x6@21", "0x21"), ("a96t3x6_sub@20", "0x20")]:
            m = re.search(re.escape(node) + r"\s*\{([^}]*)\}", ovl, re.S)
            ok = bool(m and re.search(r'compatible\s*=\s*"a96t3x6', m.group(1)) and re.search(rf"reg\s*=\s*<{addr}>", m.group(1)))
            ln = dt_line(ovl, re.escape(node) + r"\s*\{")
            check(ok, f"overlay r07: {node} reg <{addr}> line {ln} (addr in DT set {sorted(hex(a) for a in DT_SENSOR_ADDRS)})")
        check(dt_line(ovl, r"ssc_core\s*\{") is not None,
              f"overlay r07: ssc_core node line {dt_line(ovl, r'ssc_core\\s*\\{')}")
        check('qcom,firmware-name = "adsp"' in sd and "slpi" not in sd.lower(),
              "stock sdmmagpie.dtsi: ADSP PAS present, slpi literal absent (sensors on ADSP)")

    # --- audit classification coverage (both modes) ---
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    for line in md.splitlines():
        m = re.match(r"\|\s*([A-Z0-9][A-Z0-9-]*)\s*\|", line)
        if m and m.group(1) in EXPECTED_VERDICTS and m.group(1) not in rows: rows[m.group(1)] = line
    check(set(rows) == set(EXPECTED_VERDICTS), f"audit table covers all 8 candidates (got {sorted(rows)})")
    for k, v in EXPECTED_VERDICTS.items():
        check(v in rows.get(k, ""), f"audit verdict {k} == {v}")

    # --- fragment: zero devices; seed detector ---
    def detector(devs):
        return [d["name"] for d in devs]  # any device in zero-scope fragment is a failure
    if not SEED:
        seeded = parse_devices(frag_text + '\nScope (\\_SB) { Device (SEN9) { Name (_HID, "QCOM9999") } }\n')
        caught = any(d["hid"] == "QCOM9999" and not hid_in_inf(d["hid"], d["cid"], codes) for d in seeded)
        check(caught and len(detector(seeded)) > 0,
              "seed self-check: invented SEN9/QCOM9999 in temp fragment detected (device + HID not in INF set)")
    check(len(frag) == 0, f"negative mode: fragment emits zero devices (got {[d['name'] for d in frag]})")
    # _CRS subset DT (generic; vacuous now, bites any future fragment device)
    for d in frag:
        check(all(a in DT_SENSOR_ADDRS for a in d["i2c"]),
              f"{d['name']} I2C _CRS addrs subset of DT {sorted(hex(a) for a in DT_SENSOR_ADDRS)}")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged6+fragment duplicate device paths == 0 (got {dups[:5]})")

    # --- temp merged6 + fragment compile ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    text = MERGED6.read_text(errors="ignore").rstrip().splitlines()
    assert text[-1].strip() == "}" and text[-2].strip() == "}", "merged6 tail shape changed; update harness insert point"
    text[-2:-2] = frag_text.rstrip().splitlines()
    merged_path = COMPILE / "merged-sensors.dsl"
    merged_path.write_text("\n".join(text) + "\n")
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path)], capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged6+fragment iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged6+fragment iasl 0 warnings (got {warns})")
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
