#!/usr/bin/env python3
"""Phase-AUDS harness (stdlib only): ARPC/AUDS/QSM/SEN2 fragment proof.

Modes:
  default   positive mode: acpi/extra-auds.dsl devices are asserted
            (HID/_CID in Moorea INF set, _CRS subset of A71 DT,
            _DEP targets present in merged3+fragment, temp merged
            compile merged3+fragment iasl 0 errors/0 warnings/0 dups).
  --seed    negative seed: temp fragment HID replaced with invented
            QCOM9999; harness must FAIL (exit 1). Normal mode also
            self-checks the same detector in-memory.
  (zero-scope negative: if the fragment had no devices, only the
            classification-table coverage assertion applies.)

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-auds/moorea/**/*.inf
  2 manifest    out/driver-manifest.json infs[].hid_codes (in-repo)
  3 embedded    fallback constants below (relevant HIDs only)

DT sources (first existing wins, stated in output):
  sm7150.dtsi / sm7150-samsung-a71.dts under
  ../a71-mainline/linux-mainline/... (host checkout), overlay r07
  under ../a71-mainline/linux-android/...; env AUDS_DTDIR overrides
  a root containing arch/arm64/boot/dts/{qcom,samsung}/.

Scratch only under tmp/phase-auds/ (removed by harness at end;
lane cleanup removes the rest). Exit 0 = PASS, 1 = FAIL.
Usage: python3 scripts/test-auds-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
FRAG = ROOT / "acpi/extra-auds.dsl"
AUDIT = ROOT / "acpi/AUDS-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-auds"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-auds-iasl.log"
SEED = "--seed" in sys.argv
NAMES = ["ARPC", "AUDS", "QSM", "SEN2"]
EXPECTED_HID = {"ARPC": "QCOM1460", "AUDS": "QCOM14D2", "QSM": "QCOM1420", "SEN2": "QCOM149F"}
EXPECTED_CID = {"ARPC": [], "AUDS": [], "QSM": [], "SEN2": ["QCOM146C"]}
FALLBACK_CODES = {"1460", "14D2", "1420", "146C", "141D", "141E", "1423"}  # mode 3
DT_CANDIDATES = {
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sm7150-sec-a71-eur-overlay-r07.dts": ["linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"],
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
    """Scope-aware Device/ThermalZone/Processor parse (cf. test-device-gap.py)."""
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
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "uid": uid, "line": ln, "dep": dep,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs]})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def inf_codes():
    """Return (codes:set[str], mode:str). Codes are 4-hex suffixes e.g. '1460'."""
    clone = TMP / "moorea"
    if clone.is_dir():
        codes = set()
        for p in clone.rglob("*.inf"):
            raw = p.read_bytes()
            txt = raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")
            codes |= set(re.findall(r"(?:ACPI\\QCOM|VEN_QCOM&DEV_)(\w{4})", txt, re.I))
        if codes:
            return codes, f"1 tmp-clone ({clone}, {len(list(clone.rglob('*.inf')))} INFs UTF-16 decoded)"
    if MANIFEST.exists():
        d = json.loads(MANIFEST.read_text())
        codes = set()
        for inf in d.get("infs", []):
            codes |= {c.upper() for c in inf.get("hid_codes", [])}
        if codes:
            return codes, "2 manifest (out/driver-manifest.json infs[].hid_codes)"
    return set(FALLBACK_CODES), "3 embedded fallback constants"

def dt_files():
    out = {}
    override = os.environ.get("AUDS_DTDIR")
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

def hid_in_inf(hid, cid, codes):
    cands = ([hid] if hid else []) + list(cid)
    return any(c.upper().replace("QCOM", "") in codes for c in cands)

def main():
    for p, lbl in [(MERGED3, "merged3"), (FRAG, "fragment"), (AUDIT, "audit"), (FIXTURE, "fixture")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text = FRAG.read_text(errors="ignore")
    if SEED:
        frag_text = frag_text.replace('"QCOM1460"', '"QCOM9999"', 1)
        print("INFO seed mode: fragment temp HID QCOM1460 -> invented QCOM9999")
        check('"QCOM9999"' in frag_text, "seed injected invented HID into temp fragment")
    merged = parse_devices(MERGED3.read_text(errors="ignore"))
    frag = parse_devices(frag_text)
    mmap = {d["path"]: d for d in merged}
    fmap = {d["name"]: d for d in frag if d["name"] in NAMES}
    print(f"INFO merged3 devices={len(merged)} fragment devices={[d['name'] for d in frag]}")
    # --- premise: 4 names absent in merged3, proxy check ---
    for n in NAMES:
        check(f"\\_SB.{n}" not in mmap, f"merged3 lacks \\_SB.{n} (gap premise)")
    check(mmap.get("\\_SB.AMSS", {}).get("hid") == "QCOM141E",
          f"merged3 AMSS HID == QCOM141E (got {mmap.get(chr(92)+'_SB.AMSS',{}).get('hid')}) -- matches none of the 4")
    check("\\_SB.SAM0" not in mmap, "merged3 has no \\_SB.SAM0 proxy device")
    # --- fixture sister sets ---
    fx = json.loads(FIXTURE.read_text())
    surya = {x["name"]: x for x in fx.get("surya", [])}
    for n in NAMES:
        check(n in surya and surya[n]["hid"] == EXPECTED_HID[n],
              f"fixture surya {n} HID == {EXPECTED_HID[n]} (got {surya.get(n,{}).get('hid')}, line {surya.get(n,{}).get('line')})")
    check(surya.get("SEN2", {}).get("cid") == ["QCOM146C"], "fixture surya SEN2 _CID == [QCOM146C]")
    # --- INF set ---
    codes, mode = inf_codes()
    print(f"INFO INF HID set mode: {mode}; relevant codes present: {sorted(codes & {'1460','14D2','1420','146C','141E'})}")
    # --- DT presence parse ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    dtsi = dts.get("sm7150.dtsi"); a71 = dts.get("sm7150-samsung-a71.dts"); ovl = dts.get("sm7150-sec-a71-eur-overlay-r07.dts")
    dt_ok = bool(dtsi and a71 and ovl)
    check(dt_ok, "all 3 DT sources located (sm7150.dtsi, a71.dts, overlay r07)")
    qsm_dt = None
    if dt_ok:
        check(dt_line(dtsi, r'"apr_audio_svc"') is not None, f"ARPC DT: sm7150.dtsi apr_audio_svc line {dt_line(dtsi, r'\"apr_audio_svc\"')}")
        check(dt_line(dtsi, r"remoteproc_adsp") is not None, f"ARPC/QSM DT: sm7150.dtsi remoteproc_adsp line {dt_line(dtsi, r'remoteproc_adsp')}")
        check(dt_line(a71, r"wcd937x_tx") is not None, f"AUDS DT: a71.dts wcd937x_tx line {dt_line(a71, r'wcd937x_tx')}")
        snd = dt_line(a71, r"a71_snd: sound")
        check(snd is not None, f"AUDS DT: a71.dts sound node line {snd}")
        m = re.search(r"adsp@97f00000\s*\{[^}]*reg\s*=\s*<\s*0\s+(0x[0-9a-fA-F]+)\s+0\s+(0x[0-9a-fA-F]+)\s*>",
                      dtsi.read_text(errors="ignore"), re.S)
        check(m is not None, "QSM DT: sm7150.dtsi adsp_mem reg parsed")
        if m: qsm_dt = (int(m.group(1), 16), int(m.group(2), 16))
        ssc = dt_line(ovl, r"^\s*ssc_core\s*\{")
        check(ssc is not None, f"SEN2 DT: overlay r07 ssc_core line {ssc}")
        check(dt_line(ovl, r'ssc_core') is not None and dt_line(dtsi, r"(?i)slpi") is None,
              "SEN2 DT absence fact: overlay has ssc_core, mainline dtsi has 0 slpi hits")
    # --- classification table covers all 4 (both modes) ---
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    for line in md.splitlines():
        m = re.match(r"\|\s*(\\_SB\.(ARPC|AUDS|QSM|SEN2))\s*\|", line)
        if m: rows[m.group(2)] = line
    check(set(rows) == set(NAMES), f"audit classification table covers all 4 names (got {sorted(rows)})")
    for n in NAMES:
        check("ADD-FRAGMENT" in rows.get(n, ""), f"audit verdict {n} == ADD-FRAGMENT")
    # --- mode branch ---
    frag_names = [d["name"] for d in frag]
    if not frag_names:
        print("INFO negative mode: zero-scope fragment; classification coverage only (above)")
        return finish()
    print("INFO positive mode: asserting fragment devices")
    # seed detector self-check (normal mode only): invented HID must be caught
    if not SEED:
        seeded = frag_text.replace('"QCOM1460"', '"QCOM9999"', 1)
        sdev = parse_devices(seeded)
        caught = any((d["hid"] == "QCOM9999") and not hid_in_inf(d["hid"], d["cid"], codes) for d in sdev)
        check(caught, "seed self-check: invented HID QCOM9999 in temp fragment detected (not in INF set)")
    check(sorted(frag_names) == sorted(NAMES), f"fragment devices == 4 names (got {frag_names})")
    check(len(frag_names) == len(set(frag_names)), "fragment device names unique")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged3+fragment duplicate device paths == 0 (got {dups[:5]})")
    for n in NAMES:
        d = fmap.get(n)
        check(d is not None, f"fragment has Device({n})")
        if not d: continue
        check(d["hid"] == EXPECTED_HID[n], f"{n} fragment HID == surya {EXPECTED_HID[n]} (got {d['hid']})")
        check(d["cid"] == EXPECTED_CID[n], f"{n} fragment _CID == {EXPECTED_CID[n]} (got {d['cid']})")
        check(hid_in_inf(d["hid"], d["cid"], codes),
              f"{n} HID/_CID in INF set (hid={d['hid']} cid={d['cid']})")
        known = set(mmap) | {x["path"] for x in frag}
        missing = [t for t in d["dep"] if t not in known]
        check(not missing, f"{n} _DEP targets present in merged3+fragment (missing={missing})")
        if n == "QSM" and qsm_dt:
            check(len(d["crs"]) == 1 and d["crs"][0][0] == qsm_dt[0] and d["crs"][0][1] <= qsm_dt[1],
                  f"QSM _CRS {d['crs']} subset of DT adsp_mem {qsm_dt} (same base, len <= DT len)")
        elif n == "QSM":
            check(False, "QSM _CRS subset check skipped: DT window unparsed")
        else:
            check(not d["crs"], f"{n} has no _CRS (sister pattern; subset vacuous)")
    check(fmap.get("SEN2", {}).get("dep") == ["\\_SB.IPC0", "\\_SB.ARPC"],
          f"SEN2 _DEP trimmed to present targets (got {fmap.get('SEN2',{}).get('dep')}); ADSP restore gated on BS lane")
    check('"QCOM14D2"' in frag_text and re.search(r"Device \(AUDS\)[^}]*_UID[^\n]*Zero", strip_comments(frag_text), re.S) is not None,
          "AUDS carries sister _UID Zero")
    nsub = len(re.findall(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", strip_comments(frag_text)))
    check(nsub == 0, f"no _SUB Alias in fragment (INF plain-HID only, no SEC SUBSYS line); count={nsub}")
    # --- temp merged compile: merged3 + fragment ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    text = MERGED3.read_text(errors="ignore").rstrip().splitlines()
    assert text[-1].strip() == "}" and text[-2].strip() == "}", "merged3 tail shape changed; update harness insert point"
    text[-2:-2] = frag_text.rstrip().splitlines()
    merged_path = COMPILE / "merged-auds.dsl"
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
