#!/usr/bin/env python3
"""Phase-CAMP harness (stdlib only): CAMP platform ACPI proof.

Modes:
  default   CAMP positive asserts (HID in Moorea INF set, _CRS subset
            of stock DT regs, IRQs in DT SPI set, _DEP verbatim surya
            targets in merged4+fragment, _STA present 0x0F) plus ISP
            (VFE0) re-verdict asserts (sister _CRS NOT subset of stock
            DT, 9/11 fail; fragment emits no VFE0) plus JPGE chain
            proof: temp merged4 + extra-camp + temp extra-vfe with
            FULL _DEP {CAMP,MMU0} restored compiles iasl 0/0/dup0.
            Seed detector self-checked in normal mode.
  --seed    JPGE full _DEP {CAMP,MMU0} temp fragment WITHOUT the CAMP
            fragment: _DEP target \\_SB.CAMP missing in merged4 ->
            assert FAIL (exit 1). Order proof that CAMP must land
            with (before) the JPGE _DEP restore at merged5.

DT ground-truth modes (stated in output):
  1 tmp-clone   parse tmp/phase-camp/stock-kernel/.../sdmmagpie-camera.
                dtsi + sdmmagpie.dtsi (LineageOS android_kernel_
                samsung_a71 sparse clone) live.
  2 fixture     embedded constants below (stock regs/SPIs captured
                from the same dtsi; used post-cleanup when the clone
                is gone). Same gates, same expected counts.

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-camp/moorea/Drivers/Camera/**.inf
  2 manifest    out/driver-manifest.json infs[].hid_codes + paths
  3 embedded    fallback constants below (relevant HIDs only)

Sister ground truth: live parse of tmp/phase-camp/Silicium-ACPI surya
DSDT when present, else embedded surya constants (mode stated).

Scratch only under tmp/phase-camp/harness-temp/ (removed at end).
Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-camp-acpi.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED4 = ROOT / "acpi/merged4/a71-merged4.dsl"
FRAG = ROOT / "acpi/extra-camp.dsl"
VFEFRAG = ROOT / "acpi/extra-vfe.dsl"
AUDIT = ROOT / "acpi/CAMP-AUDIT.md"
DEVGAP = ROOT / "acpi/DEVICE-GAP-AUDIT.md"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-camp"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-camp-iasl.log"
SEED = "--seed" in sys.argv
EXPECTED_HID = {"CAMP": "QCOM1435", "VFE0": "QCOM1428", "JPGE": "QCOM1436"}
SISTER_CAMP_CRS = [(0x0AC40000, 0x1000), (0x0AC42000, 0x5000),
                   (0x0AC4A000, 0x1000), (0x0AC4B000, 0x1000)]
SISTER_CAMP_INTS = [0x1EC, 0x1ED, 0x1EB]
# surya sister VFE0 _CRS windows (surya:41880-41923) + IRQs.
SISTER_VFE0_CRS = [(0x0AC00000, 0x20000), (0x0AC48000, 0x1000),
                   (0x0AC5A000, 0x4000), (0x0AC6B000, 0x1000),
                   (0x0AC6F000, 0x8000), (0x0AC87000, 0xA000),
                   (0x0AC91000, 0xA000), (0x0ACAF000, 0x6200),
                   (0x0ACB6000, 0x6200), (0x0ACC4000, 0x5000),
                   (0x8AB00000, 0x500000)]
SISTER_VFE0_INTS = [0x1EB, 0x1EF, 0x1F1, 0x1F3, 0x1D2,
                    0x1EE, 0x1FC, 0x1F0, 0x1F2, 0x1D6]
# Fixture mode 2: every reg window in stock sdmmagpie-camera.dtsi
# (captured from the tmp clone) + pil_camera_mem from sdmmagpie.dtsi.
FIXTURE_REGS = [(181272576, 8192), (181280768, 8192), (181288960, 8192),
                (181297152, 8192), (180658176, 4096), (180662272, 4096),
                (180649984, 4096), (181088256, 4096), (181071872, 20992),
                (180625408, 24576), (181116928, 4096), (181100544, 20992),
                (181174272, 4096), (181157888, 16384), (180355072, 24576),
                (180420608, 32768), (180453376, 12288), (180908032, 12288),
                (180948992, 12288), (180809728, 12288), (180674560, 16384),
                (180690944, 16384), (180723712, 4096), (180727808, 1024),
                (180793344, 2560), (180617216, 4096), (0x8AB00000, 0x500000)]
FIXTURE_SPIS = {434, 438, 459, 460, 461, 462, 463, 464, 465, 466, 467,
                468, 474, 475, 476, 477, 478, 479, 607}
FALLBACK_CODES = {"1428", "1436", "1435", "14A4"}  # INF mode 3
STOCK_CAM = TMP / "stock-kernel/arch/arm64/boot/dts/qcom/sdmmagpie-camera.dtsi"
STOCK_DTSI = TMP / "stock-kernel/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"
SURYA_DSDT = TMP / "Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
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
    """Scope-aware Device parse (cf. scripts/test-vfe-acpi.py)."""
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
    clone = TMP / "moorea/Drivers/Camera"
    if clone.is_dir():
        codes = set(); files = {}
        for p in clone.rglob("*.inf"):
            raw = p.read_bytes()
            txt = raw.decode("utf-16", errors="ignore") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", errors="ignore")
            f = re.findall(r"(?:ACPI\\QCOM|VEN_QCOM&DEV_)(\w{4})", txt, re.I)
            codes |= {c.upper() for c in f}
            files[p.name] = (sorted({c.upper() for c in f}),
                             re.findall(r"AddService\s*=\s*(\w+)", txt),
                             "SUBSYS" in txt.upper())
        if codes:
            return codes, files, f"1 tmp-clone ({clone}, {len(files)} camera INFs UTF-16 decoded)"
    if MANIFEST.exists():
        d = json.loads(MANIFEST.read_text())
        codes = set(); files = {}
        for inf in d.get("infs", []):
            path = inf.get("path", "")
            if "/Camera/" not in path: continue
            cs = {c.upper() for c in inf.get("hid_codes", [])}
            codes |= cs
            files[pathlib.Path(path).name] = (sorted(cs), [], bool(inf.get("subsys_lines")))
        if codes:
            return codes, files, "2 manifest (out/driver-manifest.json infs[].hid_codes)"
    return set(FALLBACK_CODES), {}, "3 embedded fallback constants"

def dt_line(path, pat):
    if not path: return None
    for i, l in enumerate(path.read_text(errors="ignore").splitlines(), 1):
        if re.search(pat, l): return i
    return None

def dt_regs(path):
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

def dt_ground_truth():
    if STOCK_CAM.exists() and STOCK_DTSI.exists():
        regs = dt_regs(STOCK_CAM) + dt_regs(STOCK_DTSI)
        spis = dt_spis(STOCK_CAM)
        mode = f"1 tmp-clone ({STOCK_CAM}, {len(regs)} regs; sdmmagpie.dtsi pil_camera_mem included)"
        return regs, spis, mode, STOCK_CAM
    return list(FIXTURE_REGS), set(FIXTURE_SPIS), \
        "2 fixture constants (embedded stock regs/SPIs; tmp clone absent)", None

def contained(win, regs):
    b, l = win
    return any(db <= b and b + l <= db + dl for db, dl in regs)

def hid_in_inf(hid, cid, codes):
    cands = ([hid] if hid else []) + list(cid)
    return any(c.upper().replace("QCOM", "") in codes for c in cands)

def vfe_full_text():
    txt = VFEFRAG.read_text(errors="ignore")
    full = txt.replace("Name (_DEP, Package (0x01) { \\_SB.MMU0 })",
                       "Name (_DEP, Package (0x02) { \\_SB.CAMP, \\_SB.MMU0 })", 1)
    return txt, full

def insert_fragments(base_text, frag_texts):
    lines = base_text.rstrip().splitlines()
    assert lines[-1].strip() == "}" and lines[-2].strip() == "}", \
        "merged4 tail shape changed; update harness insert point"
    ins = []
    for t in frag_texts:
        ins += t.rstrip().splitlines()
    lines[-2:-2] = ins
    return "\n".join(lines) + "\n"

def main():
    for p, lbl in [(MERGED4, "merged4"), (FRAG, "fragment"), (VFEFRAG, "extra-vfe fragment"),
                   (AUDIT, "audit"), (DEVGAP, "device-gap audit"), (MANIFEST, "driver manifest")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    frag_text = FRAG.read_text(errors="ignore")
    orig_vfe, full_vfe = vfe_full_text()
    check(full_vfe != orig_vfe and "\\_SB.CAMP" in full_vfe,
          "temp extra-vfe copy: trimmed _DEP restored to full {CAMP,MMU0} (repo file untouched)")
    merged = parse_devices(MERGED4.read_text(errors="ignore"))
    mmap = {d["path"]: d for d in merged}
    print(f"INFO merged4 devices={len(merged)} fragment={'seed(no CAMP)' if SEED else 'CAMP'}")
    # --- premise: camera devices absent in merged4, _DEP anchors present ---
    for n in ["CAMP", "JPGE", "VFE0", "MPCS", "CAMS", "CAMF"]:
        check(f"\\_SB.{n}" not in mmap, f"merged4 lacks \\_SB.{n} (gap premise; extra-vfe pending re-merge)")
    for n in ["PEP0", "PMIC", "MMU0"]:
        check(f"\\_SB.{n}" in mmap, f"merged4 has \\_SB.{n} (_DEP anchor present)")
    check("\\_SB.PML0" not in mmap, "merged4 lacks \\_SB.PML0 (a52q CAMP _DEP form not taken)")
    # --- seed branch: JPGE full _DEP without CAMP -> target FAIL ---
    if SEED:
        print("INFO seed mode: merged4 + temp JPGE full _DEP {CAMP,MMU0}, NO CAMP fragment")
        vdev = parse_devices(full_vfe)
        known = set(mmap) | {x["path"] for x in vdev}
        jpge = next((x for x in vdev if x["name"] == "JPGE"), None)
        check(jpge is not None and jpge["dep"] == ["\\_SB.CAMP", "\\_SB.MMU0"],
              f"seed temp JPGE _DEP == full sister [CAMP,MMU0] (got {jpge['dep'] if jpge else None})")
        missing = [t for t in (jpge["dep"] if jpge else []) if t not in known]
        check(not missing,
              f"seed JPGE _DEP targets present without CAMP fragment (missing={missing}); "
              "CAMP must integrate with/before JPGE _DEP restore")
        return finish()
    # --- INF set ---
    codes, inf_files, inf_mode = inf_codes()
    print(f"INFO INF HID set mode: {inf_mode}; camera codes present: {sorted(codes & {'1428','1436','1435','14A4','0828','0835','1429'})}")
    check("1435" in codes and "1428" in codes and "1436" in codes,
          "INF set has CAMP 1435 + ISP 1428 + JPGE 1436 (all gates pass on INF alone)")
    check("0835" not in codes and "0828" not in codes and "0836" not in codes,
          "INF set lacks a52q HIDs 0835/0828/0836 (surya forms required)")
    check("1429" not in codes and "1406" not in codes, "INF set lacks CAMS 1429 / CAMF 1406 (no BSP sensor/flash INF)")
    plat = inf_files.get("qccamplatform7150.inf")
    if plat:
        check(plat[0] == ["1435"] and not plat[2],
              f"INF qccamplatform7150.inf Models == plain ACPI\\QCOM1435, no SUBSYS line (got codes={plat[0]}, subsys={plat[2]})")
        if plat[1]:
            check("qcCameraPlatform" in plat[1],
                  f"INF qccamplatform7150.inf service qcCameraPlatform (got {plat[1]})")
    else:
        print("INFO INF mode 3: exact platform INF filename/service not asserted (embedded codes only)")
    # --- sister ground truth ---
    if SURYA_DSDT.exists():
        surya = {d["name"]: d for d in parse_devices(SURYA_DSDT.read_text(errors="ignore"))}
        sc = surya.get("CAMP"); sv = surya.get("VFE0")
        check(sc is not None and sc["hid"] == "QCOM1435" and sc["uid"] == "0x1B",
              f"sister live surya CAMP HID/UID ok (line {sc['line'] if sc else '?'})")
        check(sc is not None and sc["dep"] == ["\\_SB.PEP0", "\\_SB.PMIC"],
              f"sister live surya CAMP _DEP == [PEP0,PMIC] (got {sc['dep'] if sc else None})")
        check(sc is not None and sc["crs"] == SISTER_CAMP_CRS and sc["ints"] == SISTER_CAMP_INTS,
              "sister live surya CAMP _CRS/IRQs == embedded constants")
        check(sv is not None and sv["hid"] == "QCOM1428" and sv["crs"] == SISTER_VFE0_CRS,
              "sister live surya VFE0 HID/windows == embedded constants")
        print("INFO sister mode: 1 tmp-clone live parse (Silicium-ACPI@d95abf4)")
    else:
        print("INFO sister mode: 2 embedded surya constants (tmp clone absent)")
    # --- DT ground truth ---
    regs, spis, dt_mode, cam_path = dt_ground_truth()
    acpi_irqs = {s + 32 for s in spis}
    print(f"INFO DT ground truth mode: {dt_mode}")
    if cam_path:
        check(dt_line(cam_path, r"cam_cci0:") is not None,
              f"DT cam_cci0 node line {dt_line(cam_path, r'cam_cci0:')}")
        check(dt_line(cam_path, r"cam_cci1:") is not None,
              f"DT cam_cci1 node line {dt_line(cam_path, r'cam_cci1:')}")
        check(dt_line(cam_path, r"qcom,cam-cpas@ac40000") is not None,
              f"DT qcom,cam-cpas@ac40000 node line {dt_line(cam_path, r'qcom,cam-cpas@ac40000')}")
        check(dt_line(cam_path, r"cam_vfe0:") is not None,
              f"DT cam_vfe0 node line {dt_line(cam_path, r'cam_vfe0:')}")
        check(dt_line(cam_path, r"camss@|cam-ss@") is None,
              "stock DT: no camss@/cam-ss@ aggregate node (per-IP nodes under &soc; CAMP is an ACPI aggregate)")
    else:
        print("INFO DT mode 2: node-line asserts skipped (fixture constants carry regs/SPIs)")
    ml = ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
    if ml.exists():
        mlt = ml.read_text(errors="ignore").lower()
        check(all(x not in mlt for x in ("camss", "jpegenc", "cam_vfe", "csiphy", "csid")),
              "mainline sm7150.dtsi: 0 hits camss/jpegenc/vfe/csiphy/csid (camera nodes absent)")
        check(dt_line(ml, r"cam_cci0:\s*cci@ac4a000") is not None and dt_line(ml, r"cam_cci1:\s*cci@ac4b000") is not None,
              f"mainline cam_cci0/1 reg-only stubs at lines {dt_line(ml, r'cam_cci0:')}/{dt_line(ml, r'cam_cci1:')} (no IRQ/clock/compatible)")
    else:
        print("INFO mainline sm7150.dtsi not found next to repo; absence facts in CAMP-AUDIT.md (fixture mode)")
    # --- strict _CRS-subset gates against stock DT ---
    check(all(contained(w, regs) for w in SISTER_CAMP_CRS),
          "sister CAMP _CRS windows subset of stock DT regs (3 exact + AC42000 contained in 0x6000 camnoc reg)")
    check(all(i in acpi_irqs for i in SISTER_CAMP_INTS),
          f"sister CAMP IRQs subset of DT SPI+32 set (got {[hex(i) for i in SISTER_CAMP_INTS]} <- SPI459/460/461)")
    bad_vfe = [w for w in SISTER_VFE0_CRS if not contained(w, regs)]
    check(len(bad_vfe) == 9,
          f"sister VFE0 _CRS NOT subset of stock DT ({len(bad_vfe)}/11 windows exceed DT node regs; DEFER re-verdict holds)")
    check(all(b in {rb for rb, _ in regs} for b, _ in SISTER_VFE0_CRS),
          "sister VFE0 _CRS bases all trace to stock DT reg bases (lengths/gaps are the failing part)")
    check(all(i in acpi_irqs for i in SISTER_VFE0_INTS),
          "sister VFE0 IRQs all trace to stock DT SPIs+32 (IRQ gate passes; window gate fails)")
    # --- classification + audit coverage ---
    gd = DEVGAP.read_text(errors="ignore")
    for path, cls in [(r"\_SB.CAMP", "DEFERRED-BY-DESIGN"),
                      (r"\_SB.VFE0", "A71-PRESENT-MISSING-ACPI"),
                      (r"\_SB.JPGE", "A71-PRESENT-MISSING-ACPI")]:
        row = next((l for l in gd.splitlines() if re.match(r"\|\s*" + re.escape(path) + r"\s*\|", l)), "")
        check(cls in row, f"DEVICE-GAP classification {path} == {cls} (source classification; CAMP lane revisits it)")
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    for line in md.splitlines():
        m = re.match(r"\|\s*(\\_SB\.(CAMP|VFE0))\s*\|\s*([A-Z\-]+)", line)
        if m: rows[m.group(2)] = m.group(3)
    check(rows.get("CAMP") == "ADD-FRAGMENT", f"CAMP-AUDIT verdict CAMP == ADD-FRAGMENT (got {rows})")
    check((rows.get("VFE0") or "").startswith("DEFER"), "CAMP-AUDIT verdict VFE0 == DEFER* (re-verdict with stock regs)")
    check("qccamplatform7150.inf" in md and "9/11" in md and "\\_SB.CAMP, \\_SB.MMU0" in md,
          "CAMP-AUDIT covers platform INF name, VFE0 9/11 table, JPGE _DEP restore recipe")
    # --- fragment positive asserts (CAMP only; VFE0 zero-scope) ---
    frag = parse_devices(frag_text)
    fmap = {d["name"]: d for d in frag}
    frag_names = [d["name"] for d in frag]
    check(frag_names == ["CAMP"], f"fragment devices == [CAMP] only (got {frag_names}); VFE0 zero-scope")
    check("VFE0" not in fmap and '"QCOM1428"' not in strip_comments(frag_text),
          "fragment emits no VFE0 device/HID (1428 may appear only in comments)")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged4+fragment duplicate device paths == 0 (got {dups[:5]})")
    d = fmap.get("CAMP")
    check(d is not None, "fragment has Device(CAMP)")
    if d:
        check(d["hid"] == EXPECTED_HID["CAMP"], f"CAMP fragment HID == surya QCOM1435 (got {d['hid']})")
        check(hid_in_inf(d["hid"], d["cid"], codes), f"CAMP HID in INF set (hid={d['hid']})")
        check(d["uid"] == "0x1B", f"CAMP _UID == 0x1B sister (got {d['uid']})")
        check(d["dep"] == ["\\_SB.PEP0", "\\_SB.PMIC"],
              f"CAMP _DEP verbatim surya [PEP0,PMIC], no trim/invention (got {d['dep']})")
        known = set(mmap) | {x["path"] for x in frag}
        missing = [t for t in d["dep"] if t not in known]
        check(not missing, f"CAMP _DEP targets present in merged4+fragment (missing={missing})")
        check(d["crs"] == SISTER_CAMP_CRS,
              f"CAMP _CRS verbatim surya windows (got {[(hex(b), hex(l)) for b, l in d['crs']]})")
        check(all(contained(w, regs) for w in d["crs"]), "fragment CAMP _CRS subset of stock DT regs")
        check(d["ints"] == SISTER_CAMP_INTS and all(i in acpi_irqs for i in d["ints"]),
              f"fragment CAMP IRQs == sister, subset of DT SPI+32 (got {[hex(i) for i in d['ints']]})")
        merged_windows = [w for x in merged for w in x["crs"]]
        overlap = [(b, l) for b, l in d["crs"] for mb, ml2 in merged_windows
                   if b < mb + ml2 and mb < b + l]
        check(not overlap, f"CAMP _CRS windows overlap no merged4 _CRS window (overlap={overlap[:3]})")
    cleaned = strip_comments(frag_text)
    sta = re.search(r'Method\s*\(\s*_STA.*?Return\s*\(\s*([^)]*)\)', cleaned, re.S)
    check(sta is not None and sta.group(1).strip() == "0x0F",
          f"CAMP _STA == 0x0F present (a52q form; surya Zero deliberately not copied; got {sta.group(1).strip() if sta else None})")
    check("PCFG" in cleaned and "CAMP_CLK1" in cleaned and "NRT_UNCOMP_BANDWIDTH" in cleaned,
          "fragment carries sister PCFG + PERF (CAMP_CLK1/2, NRT_UNCOMP_BANDWIDTH) data-only methods")
    nsub = len(re.findall(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", cleaned))
    check(nsub == 1, f"sister _SUB Alias kept verbatim x1 (inert: INF plain HID); count={nsub}")
    # --- JPGE chain: seed detector + temp merged compile ---
    vdev = parse_devices(full_vfe)
    jpge = next((x for x in vdev if x["name"] == "JPGE"), None)
    check(jpge is not None and jpge["dep"] == ["\\_SB.CAMP", "\\_SB.MMU0"],
          f"temp JPGE _DEP == full sister [CAMP,MMU0] (got {jpge['dep'] if jpge else None})")
    known_no_camp = set(mmap) | {"\\_SB.JPGE"}
    miss_seed = [t for t in (jpge["dep"] if jpge else []) if t not in known_no_camp]
    check(miss_seed == ["\\_SB.CAMP"],
          f"seed self-check: JPGE full _DEP without CAMP fragment misses exactly [CAMP] (caught={miss_seed})")
    known_full = set(mmap) | {x["path"] for x in frag} | {"\\_SB.JPGE"}
    miss_full = [t for t in (jpge["dep"] if jpge else []) if t not in known_full]
    check(not miss_full, f"JPGE full _DEP satisfiable in merged4+CAMP+JPGE (missing={miss_full})")
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    try:
        text = insert_fragments(MERGED4.read_text(errors="ignore"), [frag_text, full_vfe])
    except AssertionError as e:
        check(False, f"merged4 insert point: {e}")
        return finish()
    merged_path = COMPILE / "merged-camp.dsl"
    merged_path.write_text(text)
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path)],
                       capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged4+CAMP+JPGE(full _DEP) iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged4+CAMP+JPGE(full _DEP) iasl 0 warnings (got {warns})")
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
