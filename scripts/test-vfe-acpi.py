#!/usr/bin/env python3
"""Phase-VFE harness (stdlib only): VFE0/JPGE camera ACPI proof.

Modes:
  default   JPGE positive asserts (HID in Moorea INF set, _CRS subset
            of stock DT regs, IRQs in DT SPI set, _DEP targets in
            merged3+fragment, temp merged iasl 0/0/dup0) plus VFE0
            defer asserts (sister _CRS NOT subset of DT, fragment
            emits no VFE0, classification covers both + AVS0 note
            unchanged).
  --seed    temp fragment HID QCOM1436 -> invented QCOM9999; must
            FAIL (exit 1). Normal mode self-checks same detector.
  (zero-scope negative: if fragment had no devices, only the
   classification-table coverage assertions apply.)

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-vfe/moorea/**/*.inf
  2 manifest    out/driver-manifest.json infs[].hid_codes (in-repo)
  3 embedded    fallback constants below (relevant HIDs only)

DT sources (first existing wins, stated in output):
  sdmmagpie-camera.dtsi + sdmmagpie.dtsi (stock, linux-android),
  sm7150.dtsi + sm7150-samsung-a71.dts (mainline), overlay r07
  (stock A71). Env VFE_DTDIR overrides a root containing
  arch/arm64/boot/dts/{qcom,samsung}/ under linux-{mainline,android}
  subdirs as in-repo layout (see DT_CANDIDATES).

Scratch only under tmp/phase-vfe/harness-temp/ (removed at end).
Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-vfe-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
FRAG = ROOT / "acpi/extra-vfe.dsl"
AUDIT = ROOT / "acpi/VFE-AUDIT.md"
DEVGAP = ROOT / "acpi/DEVICE-GAP-AUDIT.md"
FIXTURE = ROOT / "acpi/devicegap-fixture.json"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-vfe"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-vfe-iasl.log"
SEED = "--seed" in sys.argv
NAMES = ["VFE0", "JPGE"]
EXPECTED_HID = {"VFE0": "QCOM1428", "JPGE": "QCOM1436"}
# surya sister VFE0 _CRS windows (surya:41880-41923), for the
# strict-subset gate that verbatim VFE0 fails (see VFE-AUDIT.md).
SISTER_VFE0_CRS = [(0x0AC00000, 0x20000), (0x0AC48000, 0x1000),
                   (0x0AC5A000, 0x4000), (0x0AC6B000, 0x1000),
                   (0x0AC6F000, 0x8000), (0x0AC87000, 0xA000),
                   (0x0AC91000, 0xA000), (0x0ACAF000, 0x6200),
                   (0x0ACB6000, 0x6200), (0x0ACC4000, 0x5000),
                   (0x8AB00000, 0x500000)]
FALLBACK_CODES = {"1428", "1436", "1435", "14A4"}  # mode 3
DT_CANDIDATES = {
    "sdmmagpie-camera.dtsi": ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-camera.dtsi"],
    "sdmmagpie.dtsi": ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"],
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
                ints = re.findall(r'Interrupt\s*\([^)]*\)\s*\{\s*(0x[0-9A-Fa-f]+)', body, re.S)
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "uid": uid, "line": ln, "dep": dep,
                                "ints": [int(x, 16) for x in ints],
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs]})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def inf_codes():
    clone = TMP / "moorea"
    if clone.is_dir():
        codes = set(); n = 0
        for p in clone.rglob("*.inf"):
            n += 1
            raw = p.read_bytes()
            txt = raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")
            codes |= set(re.findall(r"(?:ACPI\\QCOM|VEN_QCOM&DEV_)(\w{4})", txt, re.I))
        codes = {c.upper() for c in codes}
        if codes:
            return codes, f"1 tmp-clone ({clone}, {n} INFs UTF-16 decoded)"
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
    override = os.environ.get("VFE_DTDIR")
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

def dt_regs(path):
    """All reg= windows: 2-cell <base len> and 4-cell <hi lo hi2 len2>."""
    txt = path.read_text(errors="ignore")
    out = []
    for m in re.finditer(r'\breg\s*=\s*((?:<[^>]*>(?:\s*,?\s*)?)+);', txt, re.S):
        for g in re.findall(r'<([^>]*)>', m.group(1)):
            toks = [int(t, 0) for t in g.split() if re.fullmatch(r'(0x[0-9a-fA-F]+|\d+)', t)]
            if len(toks) == 2:
                out.append((toks[0], toks[1]))
            elif len(toks) == 4:
                out.append(((toks[0] << 32) | toks[1], (toks[2] << 32) | toks[3]))
    return out

def dt_spis(path):
    txt = path.read_text(errors="ignore")
    return {int(x) for x in re.findall(r'\binterrupts\s*=\s*<\s*0\s+(\d+)\s+0\s*>', txt)}

def contained(win, regs):
    b, l = win
    return any(db <= b and b + l <= db + dl for db, dl in regs)

def hid_in_inf(hid, cid, codes):
    cands = ([hid] if hid else []) + list(cid)
    return any(c.upper().replace("QCOM", "") in codes for c in cands)

def main():
    for p, lbl in [(MERGED3, "merged3"), (FRAG, "fragment"), (AUDIT, "audit"),
                   (DEVGAP, "device-gap audit"), (FIXTURE, "fixture")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text = FRAG.read_text(errors="ignore")
    if SEED:
        frag_text = frag_text.replace('"QCOM1436"', '"QCOM9999"', 1)
        print("INFO seed mode: fragment temp HID QCOM1436 -> invented QCOM9999")
        check('"QCOM9999"' in frag_text, "seed injected invented HID into temp fragment")
    merged = parse_devices(MERGED3.read_text(errors="ignore"))
    frag = parse_devices(frag_text)
    mmap = {d["path"]: d for d in merged}
    fmap = {d["name"]: d for d in frag}
    print(f"INFO merged3 devices={len(merged)} fragment devices={[d['name'] for d in frag]}")
    # --- premise: camera devices absent in merged3, _DEP anchors present ---
    for n in ["VFE0", "JPGE", "CAMP", "MPCS", "CAMS", "CAMF"]:
        check(f"\\_SB.{n}" not in mmap, f"merged3 lacks \\_SB.{n} (gap premise)")
    check("\\_SB.GPU0.AVS0" not in mmap, "merged3 has no \\_SB.GPU0.AVS0 device (DOD note premise)")
    for n in ["MMU0", "PEP0"]:
        check(f"\\_SB.{n}" in mmap, f"merged3 has \\_SB.{n} (_DEP anchor present)")
    check("AVS0" not in fmap, "fragment emits no AVS0 (unchanged deferral)")
    # --- fixture sister sets ---
    fx = json.loads(FIXTURE.read_text())
    surya = {x["name"]: x for x in fx.get("surya", [])}
    a52q = {x["name"]: x for x in fx.get("a52q", [])}
    for n in NAMES + ["CAMP"]:
        check(n in surya and surya[n]["hid"] == (EXPECTED_HID.get(n) or "QCOM1435"),
              f"fixture surya {n} HID ok (got {surya.get(n,{}).get('hid')}, line {surya.get(n,{}).get('line')})")
    check(a52q.get("VFE0", {}).get("hid") == "QCOM0828" and a52q.get("JPGE", {}).get("hid") == "QCOM0836",
          "fixture a52q SM7125 HIDs QCOM0828/QCOM0836 (not used: no Moorea INF)")
    # --- INF set ---
    codes, mode = inf_codes()
    print(f"INFO INF HID set mode: {mode}; camera codes present: {sorted(codes & {'1428','1436','1435','14A4','0828','0836'})}")
    check("1428" in codes and "1436" in codes, "INF set has VFE0 1428 + JPGE 1436 (both gates pass on INF alone)")
    check("0828" not in codes and "0836" not in codes, "INF set lacks a52q HIDs 0828/0836 (surya forms required)")
    check("1429" not in codes and "1406" not in codes, "INF set lacks CAMS 1429 / CAMF 1406 (no BSP sensor/flash INF)")
    # --- DT parse ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    cam = dts.get("sdmmagpie-camera.dtsi"); stock = dts.get("sdmmagpie.dtsi")
    dtsi = dts.get("sm7150.dtsi"); a71 = dts.get("sm7150-samsung-a71.dts")
    ovl = dts.get("sm7150-sec-a71-eur-overlay-r07.dts")
    check(bool(cam and stock and dtsi and a71 and ovl), "all 5 DT sources located")
    regs = []; bases = set(); acpi_irqs = set()
    if cam and stock:
        regs = dt_regs(cam) + dt_regs(stock)
        bases = {b for b, _ in regs}
        acpi_irqs = {s + 32 for s in dt_spis(cam)}
        check(dt_line(cam, r"cam_jpeg_enc:") is not None and dt_line(cam, r"cam_jpeg_enc") is not None,
              f"DT cam_jpeg_enc node line {dt_line(cam, r'cam_jpeg_enc:')}")
        check(dt_line(cam, r"cam_jpeg_dma:") is not None,
              f"DT cam_jpeg_dma node line {dt_line(cam, r'cam_jpeg_dma:')}")
        check(dt_line(cam, r"cam_vfe0:") is not None,
              f"DT cam_vfe0 node line {dt_line(cam, r'cam_vfe0:')}")
        check(dt_line(ovl, r"qcom,cam-sensor@0") is not None,
              f"DT overlay r07 cam-sensor@0 line {dt_line(ovl, r'qcom,cam-sensor@0')} (A71 sensors declared, GPIOs deferred)")
    if dtsi:
        ml = dtsi.read_text(errors="ignore").lower()
        check(all(x not in ml for x in ("camss", "jpegenc", "cam_vfe", "acaf000", "ac4e000", "acb7000")),
              "mainline sm7150.dtsi: 0 hits camss/jpegenc/vfe/acb7000 (no camss@acb7000 node; stock DT only)")
    # --- strict _CRS-subset gate per sister device ---
    if regs:
        jpge_sister = [(0x0AC4E000, 0x4000), (0x0AC52000, 0x4000)]
        check(all(contained(w, regs) for w in jpge_sister),
              "sister JPGE _CRS windows subset of stock DT regs (exact jpegenc/jpegdma)")
        bad_vfe = [w for w in SISTER_VFE0_CRS if not contained(w, regs)]
        check(len(bad_vfe) >= 1,
              f"sister VFE0 _CRS NOT subset of DT ({len(bad_vfe)}/{len(SISTER_VFE0_CRS)} windows exceed DT node regs; verbatim gate fails)")
        check(all(b in bases for b, _ in SISTER_VFE0_CRS),
              "sister VFE0 _CRS bases all trace to stock DT reg bases (lengths are the failing part)")
    # --- classification coverage (both modes) ---
    gd = DEVGAP.read_text(errors="ignore")
    for path, cls in [(r"\_SB.VFE0", "A71-PRESENT-MISSING-ACPI"),
                      (r"\_SB.JPGE", "A71-PRESENT-MISSING-ACPI"),
                      (r"\_SB.GPU0.AVS0", "DEFERRED-BY-DESIGN")]:
        row = next((l for l in gd.splitlines() if re.match(r"\|\s*" + re.escape(path) + r"\s*\|", l)), "")
        check(cls in row, f"DEVICE-GAP classification {path} == {cls} (unchanged)")
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    for line in md.splitlines():
        m = re.match(r"\|\s*(\\_SB\.(VFE0|JPGE|GPU0\.AVS0))\s*\|\s*([A-Z\-]+)", line)
        if m: rows[m.group(2)] = (m.group(3), line)
    check(set(rows) == {"VFE0", "JPGE", "GPU0.AVS0"},
          f"VFE-AUDIT verdict table covers VFE0/JPGE/GPU0.AVS0 (got {sorted(rows)})")
    check(rows.get("JPGE", ("",))[0] == "ADD-FRAGMENT", "VFE-AUDIT verdict JPGE == ADD-FRAGMENT")
    check(rows.get("VFE0", ("",))[0].startswith("DEFER"), "VFE-AUDIT verdict VFE0 == DEFER-* (negative this lane)")
    check(rows.get("GPU0.AVS0", ("",))[0] == "DEFERRED-BY-DESIGN", "VFE-AUDIT AVS0 verdict unchanged == DEFERRED-BY-DESIGN")
    merged_text = MERGED3.read_text(errors="ignore")
    check('Name (_DOD, Package (0x01) { Zero })' in merged_text and "AVS0 camera child" in merged_text,
          "merged3 GPU0 _DOD Zero stub + AVS0 comment unchanged")
    # --- mode branch ---
    frag_names = [d["name"] for d in frag]
    if not frag_names:
        print("INFO negative mode: zero-scope fragment; classification coverage only (above)")
        return finish()
    print("INFO positive mode (JPGE): asserting fragment devices; VFE0 defer above")
    if not SEED:
        seeded = frag_text.replace('"QCOM1436"', '"QCOM9999"', 1)
        sdev = parse_devices(seeded)
        caught = any((d["hid"] == "QCOM9999") and not hid_in_inf(d["hid"], d["cid"], codes) for d in sdev)
        check(caught, "seed self-check: invented HID QCOM9999 in temp fragment detected (not in INF set)")
    check(frag_names == ["JPGE"], f"fragment devices == [JPGE] only (got {frag_names}); VFE0 zero-scope")
    check("VFE0" not in fmap and '"QCOM1428"' not in strip_comments(frag_text),
          "fragment emits no VFE0 device/HID (1428 may appear only in comments)")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged3+fragment duplicate device paths == 0 (got {dups[:5]})")
    d = fmap.get("JPGE")
    check(d is not None, "fragment has Device(JPGE)")
    if d:
        check(d["hid"] == EXPECTED_HID["JPGE"], f"JPGE fragment HID == surya QCOM1436 (got {d['hid']})")
        check(hid_in_inf(d["hid"], d["cid"], codes), f"JPGE HID in INF set (hid={d['hid']})")
        check(d["uid"] == "0x17", f"JPGE _UID == 0x17 sister (got {d['uid']})")
        known = set(mmap) | {x["path"] for x in frag}
        missing = [t for t in d["dep"] if t not in known]
        check(not missing, f"JPGE _DEP targets present in merged3+fragment (missing={missing})")
        check(d["dep"] == ["\\_SB.MMU0"],
              f"JPGE _DEP trimmed to [MMU0] (got {d['dep']}); sister CAMP absent, restore at camera lane")
        if regs:
            check(len(d["crs"]) == 2 and all(contained(w, regs) for w in d["crs"]),
                  f"JPGE _CRS subset of DT regs (got {[(hex(b), hex(l)) for b, l in d['crs']]})")
            check(all(i in acpi_irqs for i in d["ints"]) and len(d["ints"]) == 2,
                  f"JPGE _CRS IRQs subset of DT SPI+32 set (got {[hex(i) for i in d['ints']]})")
        merged_windows = [w for x in merged for w in x["crs"]]
        overlap = [(b, l) for b, l in d["crs"] for mb, ml in merged_windows
                   if b < mb + ml and mb < b + l]
        check(not overlap, f"JPGE _CRS windows overlap no merged3 _CRS window (overlap={overlap[:3]})")
    nsub = len(re.findall(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", strip_comments(frag_text)))
    check(nsub == 0, f"no _SUB Alias in fragment (INF plain-HID, no SUBSYS line); count={nsub}")
    # --- temp merged compile: merged3 + fragment ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    text = MERGED3.read_text(errors="ignore").rstrip().splitlines()
    assert text[-1].strip() == "}" and text[-2].strip() == "}", "merged3 tail shape changed; update harness insert point"
    text[-2:-2] = frag_text.rstrip().splitlines()
    merged_path = COMPILE / "merged-vfe.dsl"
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
