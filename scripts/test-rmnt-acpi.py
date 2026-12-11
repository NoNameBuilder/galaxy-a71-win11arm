#!/usr/bin/env python3
"""Phase-RMNT harness (stdlib only): RMNT/RVRM/CCID/GPS/MBRG/RMAT fragment proof.

Modes:
  default   positive mode: acpi/extra-rmnt.dsl devices are asserted
            (HID/_CID in Moorea INF set, _CRS subset of A71 DT,
            _DEP targets present in merged3+fragment, temp merged
            compile merged3+fragment iasl 0 errors/0 warnings/0 dups).
  --seed    negative seed: temp fragment HID replaced with invented
            QCOM9999; harness must FAIL (exit 1). Normal mode also
            self-checks the same detector in-memory.
  (zero-scope negative: if the fragment had no devices, only the
            classification-table coverage assertion applies.)

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-rmnt/moorea/**/*.inf
  2 manifest    out/driver-manifest.json infs[].hid_codes (in-repo)
  3 embedded    fallback constants below (relevant HIDs only)

DT sources (first existing wins, stated in output):
  sm7150.dtsi / sm7150-samsung-a71.dts under
  ../a71-mainline/linux-mainline/... (host checkout), overlay r07
  under ../a71-mainline/linux-android/...; env RMNT_DTDIR overrides
  a root containing arch/arm64/boot/dts/{qcom,samsung}/.

Scratch only under tmp/phase-rmnt/ (removed by harness at end;
lane cleanup removes the rest). Exit 0 = PASS, 1 = FAIL.
Usage: python3 scripts/test-rmnt-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
FRAG = ROOT / "acpi/extra-rmnt.dsl"
AUDIT = ROOT / "acpi/RMNT-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-rmnt"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-rmnt-iasl.log"
SEED = "--seed" in sys.argv
NAMES = ["RMNT", "RVRM", "CCID", "GPS", "MBRG", "RMAT"]
EXPECTED_HID = {"RMNT": "QCOM14A1", "RVRM": "QCOM14A8", "CCID": "QCOM14A7", "GPS": "QCOM1472", "MBRG": "QCOM1407", "RMAT": "QCOM1408"}
EXPECTED_CID = {n: [] for n in NAMES}
FALLBACK_CODES = {"14A1", "14A8", "14A7", "1472", "1407", "1408", "141E"}  # mode 3
DT_CANDIDATES = {
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sm7150-sec-a71-eur-overlay-r07.dts": ["linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"],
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
    override = os.environ.get("RMNT_DTDIR")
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
        frag_text = frag_text.replace('"QCOM14A1"', '"QCOM9999"', 1)
        print("INFO seed mode: fragment temp HID QCOM14A1 -> invented QCOM9999")
        check('"QCOM9999"' in frag_text, "seed injected invented HID into temp fragment")
    merged = parse_devices(MERGED3.read_text(errors="ignore"))
    frag = parse_devices(frag_text)
    mmap = {d["path"]: d for d in merged}
    fmap = {d["name"]: d for d in frag if d["name"] in NAMES}
    print(f"INFO merged3 devices={len(merged)} fragment devices={[d['name'] for d in frag]}")
    # --- premise: 6 names absent in merged3, proxy check ---
    for n in NAMES:
        check(f"\\_SB.{n}" not in mmap, f"merged3 lacks \\_SB.{n} (gap premise)")
    check(mmap.get("\\_SB.AMSS", {}).get("hid") == "QCOM141E",
          f"merged3 AMSS HID == QCOM141E (got {mmap.get(chr(92)+'_SB.AMSS',{}).get('hid')}) -- matches none of the 6")
    check("\\_SB.SAM0" not in mmap, "merged3 has no \\_SB.SAM0 proxy device")
    # --- fixture sister sets ---
    fx = json.loads(FIXTURE.read_text())
    surya = {x["name"]: x for x in fx.get("surya", [])}
    for n in NAMES:
        check(n in surya and surya[n]["hid"] == EXPECTED_HID[n],
              f"fixture surya {n} HID == {EXPECTED_HID[n]} (got {surya.get(n,{}).get('hid')}, line {surya.get(n,{}).get('line')})")
    check(all(surya.get(n,{}).get("cid")==[] for n in NAMES), "fixture surya _CID empty for all 6")
    # --- INF set ---
    codes, mode = inf_codes()
    print(f"INFO INF HID set mode: {mode}; relevant codes present: {sorted(codes & {'14A1','14A8','14A7','1472','1407','1408','141E'})}")
    # --- DT presence parse ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    dtsi = dts.get("sm7150.dtsi"); a71 = dts.get("sm7150-samsung-a71.dts"); ovl = dts.get("sm7150-sec-a71-eur-overlay-r07.dts"); stock = dts.get("sdmmagpie.dtsi")
    dt_ok = bool(dtsi and a71 and ovl)
    check(dt_ok, "all 3 primary DT sources located (sm7150.dtsi, a71.dts, overlay r07)")
    if dt_ok:
        # common MPSS trace for all 6 firmware services (no per-service AP node by design)
        check(dt_line(dtsi, r"pil_modem_mem: modem_mem: modem@8d000000") is not None, f"DT common: sm7150.dtsi pil_modem_mem line {dt_line(dtsi, r'pil_modem_mem: modem_mem: modem@8d000000')}")
        check(dt_line(dtsi, r"pil_modem: mss@4080000") is not None, f"DT common: sm7150.dtsi pil_modem mss stub line {dt_line(dtsi, r'pil_modem: mss@4080000')}")
        check(dt_line(dtsi, r'remoteproc@4080000') is not None, f"DT common: sm7150.dtsi remoteproc_mpss line {dt_line(dtsi, r'remoteproc@4080000')}")
        check(dt_line(dtsi, r'qcom,sm7150-mpss-pas') is not None, f"DT common: sm7150.dtsi qcom,sm7150-mpss-pas line {dt_line(dtsi, r'qcom,sm7150-mpss-pas')}")
        check(dt_line(dtsi, r'label = "modem"') is not None, f"DT common: sm7150.dtsi glink-edge modem label line {dt_line(dtsi, r'label = \"modem\"')}")
        check(dt_line(a71, r"&remoteproc_mpss") is not None, f"DT common: a71.dts &remoteproc_mpss enable line {dt_line(a71, r'&remoteproc_mpss')}")
        check(dt_line(dtsi, r"pil_ipa_fw_mem: ipa_fw_mem: ipa-fw@9a900000") is not None, f"RMNT/RVRM DT: sm7150.dtsi ipa_fw_mem line {dt_line(dtsi, r'pil_ipa_fw_mem: ipa_fw_mem: ipa-fw@9a900000')}")
        check(dt_line(ovl, r"modem_shared_mem_region@BA000000") is not None, f"DT common: overlay r07 modem_shared_mem_region line {dt_line(ovl, r'modem_shared_mem_region@BA000000')}")
        check(dt_line(ovl, r'"rmnet_ipa0"') is not None, f"RMNT DT: overlay r07 rmnet_ipa0 line {dt_line(ovl, r'\"rmnet_ipa0\"')}")
        if stock:
            check(dt_line(stock, r'qcom,rmnet-ipa3') is not None, f"RMNT/RVRM DT stock: sdmmagpie.dtsi qcom,rmnet-ipa3 line {dt_line(stock, r'qcom,rmnet-ipa3')}")
            check(dt_line(stock, r"pil_modem: qcom,mss@4080000") is not None, f"DT common stock: sdmmagpie.dtsi pil_modem line {dt_line(stock, r'pil_modem: qcom,mss@4080000')}")
        else:
            print("INFO sdmmagpie.dtsi not located (stock corroboration skipped)")
        # absence facts: no per-service AP nodes (firmware services in MPSS)
        check(dt_line(dtsi, r"(?i)gnss") is None and dt_line(a71, r"(?i)gnss") is None and dt_line(ovl, r"(?i)gnss") is None,
              "absence fact: 0 gnss hits in sm7150.dtsi/a71.dts/r07 (GPS service is MPSS-firmware, no AP node)")
        check(dt_line(dtsi, r"(?i)\buim\b") is None and dt_line(a71, r"(?i)\buim\b") is None and dt_line(ovl, r"(?i)\buim\b") is None,
              "absence fact: 0 uim hits in sm7150.dtsi/a71.dts/r07 (CCID service is MPSS-firmware, no AP node)")
    # --- classification table covers all 6 (both modes) ---
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    for line in md.splitlines():
        m = re.match(r"\|\s*(\\_SB\.(RMNT|RVRM|CCID|GPS|MBRG|RMAT))\s*\|", line)
        if m: rows[m.group(2)] = line
    check(set(rows) == set(NAMES), f"audit classification table covers all 6 names (got {sorted(rows)})")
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
        seeded = frag_text.replace('"QCOM14A1"', '"QCOM9999"', 1)
        sdev = parse_devices(seeded)
        caught = any((d["hid"] == "QCOM9999") and not hid_in_inf(d["hid"], d["cid"], codes) for d in sdev)
        check(caught, "seed self-check: invented HID QCOM9999 in temp fragment detected (not in INF set)")
    check(sorted(frag_names) == sorted(NAMES), f"fragment devices == 6 names (got {frag_names})")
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
        check(not d["crs"], f"{n} has no _CRS (sister pattern; subset vacuous)")
    check(fmap.get("GPS", {}).get("dep") == ["\\_SB.GLNK"],
          f"GPS _DEP == [GLNK] sister verbatim (got {fmap.get('GPS',{}).get('dep')})")
    check(all(not fmap.get(n, {}).get("dep") for n in NAMES if n != "GPS"),
          "other 5 carry no _DEP (sister verbatim)")
    check(fmap.get("GPS", {}).get("uid") == "Zero",
          f"GPS carries sister _UID Zero (got {fmap.get('GPS',{}).get('uid')})")
    nsta = len(re.findall(r"Method\s*\(\s*_STA\b[^)]*\)\s*\{\s*Return\s*\(0x0F\)\s*\}", strip_comments(frag_text)))
    check(nsta == 6, f"all 6 carry _STA Return(0x0F) (sister Scope _STA; GPS Else branch); count={nsta}")
    check("\\_SB.SOID" not in strip_comments(frag_text) and "\\_SB.PLST" not in strip_comments(frag_text).split("GPS")[0][-2000:],
          "GPS conditional _STA not copied (SOID/PLST undefined in merged3; collapsed to 0x0F)")
    nsub = len(re.findall(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", strip_comments(frag_text)))
    check(nsub == 6, f"_SUB Alias on all 6 (sister verbatim; INFs plain-HID so inert); count={nsub}")
    # --- temp merged compile: merged3 + fragment ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    text = MERGED3.read_text(errors="ignore").rstrip().splitlines()
    assert text[-1].strip() == "}" and text[-2].strip() == "}", "merged3 tail shape changed; update harness insert point"
    text[-2:-2] = frag_text.rstrip().splitlines()
    merged_path = COMPILE / "merged-rmnt.dsl"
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
