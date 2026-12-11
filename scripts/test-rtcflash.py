#!/usr/bin/env python3
"""Phase-RTCFLASH harness (stdlib only): RTC/flash/vibrator/LED proof.

Verdict under test: ZERO-SCOPE NEGATIVE fragment. RTC PRTC already in
merged; flash/vibrator/LED candidates all lack a traced (DT + sister
device + BSP INF) HID triple. acpi/extra-rtcflash.dsl emits no Device().

Modes:
  default   positive proof of the negative: merged PRTC/PMAP/ABD
            shape, DT ground truth (rtc@6000/6100, led@d300,
            vibrator@5300 vs LPG-PWM conflict, s2mu107-fled conflict,
            AW36515 zero-hit), sister constants (+ live clone re-parse
            when present), INF HID set (142F/146D in; 000E/1406/146E
            out), audit verdict coverage, fragment has zero devices,
            temp merged+fragment iasl 0/0 no-dup, _CRS subset DT.
  --seed    invented-HID negative: temp fragment gains Device(SEED0)
            HID QCOM9999; harness must FAIL (exit 1). Normal mode
            self-checks the same detector in-memory.

INF HID set modes (stated in output):
  1 tmp-clone   UTF-16 decode of tmp/phase-rtcflash/moorea/**/*.inf
  2 manifest    out/driver-manifest.json infs[].hid_codes (in-repo)
  3 embedded    fallback constants below (clone-verified pre-cleanup)

DT sources (first existing wins, stated in output):
  ../a71-mainline/linux-mainline/.../{pm6150,pm6150l,sm7150}.dtsi,
  sm7150-samsung-a71.dts, ../a71-mainline/linux-android/.../
  sm7150-sec-a71-eur-overlay-r07.dts, optional ../a71-mainline/
  stock-a71.dts; env RTCFLASH_DTDIR overrides root.
Scratch only under tmp/phase-rtcflash/harness-temp (removed at end).
Exit 0 = PASS, 1 = FAIL. Usage: python3 scripts/test-rtcflash.py [--seed]
"""
import json, os, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# merged was renamed to merged7 by the parallel merge lane during
# this audit; first existing wins (stated in output).
MERGED_CANDIDATES = [ROOT / "acpi/merged/a71-merged.dsl",
                     ROOT / "acpi/merged7/a71-merged7.dsl"]
FRAG = ROOT / "acpi/extra-rtcflash.dsl"
AUDIT = ROOT / "acpi/RTCFLASH-AUDIT.md"
MANIFEST = ROOT / "out/driver-manifest.json"
TMP = ROOT / "tmp/phase-rtcflash"
COMPILE = TMP / "harness-temp"
IASL_LOG = ROOT / "logs/phase-rtcflash-iasl.log"
SEED = "--seed" in sys.argv

# Embedded sister constants (Silicium-ACPI@d95abf4; clone-verified).
SISTER = {
    "surya": {"PMAP": "QCOM142F", "PRTC": "ACPI000E", "HWN0": "QCOM146D",
              "HWN1": "QCOM146E", "CAMF": "QCOM1406"},
    "a52q": {"PMAP": "QCOM082F", "PRTC": "ACPI000E", "HWN0": "QCOM086D",
             "HWN1": "QCOM086E", "CAMF": "QCOM0806", "HWNS": "SECHWN"},
}
SISTER_RELS = {"surya": "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
               "a52q": "Platforms/Samsung/a52q/Decompiled/DSDT.dsl"}
# Embedded fallback (Moorea@3a2f39b decoded, clone-verified pre-cleanup):
FALLBACK_CODES = {"142F", "146D"}
EXPECTED_VERDICTS = {
    "RTC-PRTC": "ALREADY-IN-MERGED6",
    "FLASH-CAMF": "NEGATIVE-SISTER-DISABLED-NO-INF",
    "FLASH-PM6150L": "NEGATIVE-NO-DRIVER",
    "FLASH-S2MU107": "NEGATIVE-CONFLICT-POPULATION",
    "AW36515": "NEGATIVE-NO-HARDWARE",
    "VIBRATOR-HWN1": "NEGATIVE-NO-INF",
    "HWN0-LED": "NEGATIVE-DEFERRED-LED-LANE",
    "HWNS-LED": "NEGATIVE-NO-SM7150-INF",
}
DT_CANDIDATES = {
    "pm6150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/pm6150.dtsi"],
    "pm6150l.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/pm6150l.dtsi"],
    "sm7150.dtsi": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"],
    "sm7150-samsung-a71.dts": ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"],
    "sm7150-sec-a71-eur-overlay-r07.dts": ["linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"],
    "stock-a71.dts": ["stock-a71.dts"],
}
REQUIRED_DT = ["pm6150.dtsi", "pm6150l.dtsi", "sm7150-samsung-a71.dts",
               "sm7150-sec-a71-eur-overlay-r07.dts"]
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
    """Scope-aware Device/ThermalZone/Processor parse (cf. test-sensors-acpi.py)."""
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
                devices.append({"path": full, "name": name, "kind": kind, "hid": hid,
                                "cid": cid, "line": ln, "dep": dep, "body": body,
                                "crs": [(int(b, 16), int(l, 16)) for b, l in crs]})
                parse_range(brace + 1, close, base + [name])
            i = close + 1
    parse_range(0, len(text), [])
    return devices

def decode_inf(p):
    raw = p.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"): return raw.decode("utf-16", errors="ignore")
    if b"\x00" in raw[:2000]: return raw.decode("utf-16-le", errors="ignore")
    return raw.decode("utf-8", errors="ignore")

def inf_codes_of(text):
    return {c.upper() for c in re.findall(r"(?:ACPI\\QCOM|VEN_QCOM&DEV_|ACPI\\VEN_QCOM&DEV_)(\w{4})", text, re.I)}

def inf_codes():
    """Return (codes:set[str] 4-hex suffixes, mode:str, clone_dir|None)."""
    clone = TMP / "moorea"
    if clone.is_dir():
        codes = set()
        n = 0
        for p in clone.rglob("*.inf"):
            n += 1
            codes |= inf_codes_of(decode_inf(p))
        if codes:
            return codes, f"1 tmp-clone ({clone}, {n} INFs UTF-16 decoded)", clone
    if MANIFEST.exists():
        d = json.loads(MANIFEST.read_text())
        codes = set()
        for inf in d.get("infs", []):
            codes |= {c.upper() for c in inf.get("hid_codes", [])}
        if codes:
            return codes, "2 manifest (out/driver-manifest.json infs[].hid_codes)", None
    return set(FALLBACK_CODES), "3 embedded fallback constants (Moorea@3a2f39b, clone-verified pre-cleanup)", None

def hid_traced(hid, cid, codes):
    cands = ([hid] if hid else []) + list(cid)
    return any(c.upper().replace("QCOM", "") in codes for c in cands)

def dt_files():
    out = {}
    override = os.environ.get("RTCFLASH_DTDIR")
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
    MERGED_SRC = next((p for p in MERGED_CANDIDATES if p.exists()), MERGED_CANDIDATES[0])
    MLBL = MERGED_SRC.relative_to(ROOT).as_posix()
    for p, lbl in [(MERGED_SRC, f"merged DSDT ({MLBL})"), (FRAG, "fragment"), (AUDIT, "audit")]:
        check(p.exists(), f"{lbl} exists: {p.relative_to(ROOT)}")
    if failures: return finish()
    print(f"INFO merged DSDT source: {MLBL}")

    frag_text = FRAG.read_text(errors="ignore")
    if SEED:
        frag_text = frag_text + '\nScope (\\_SB) { Device (SEED0) { Name (_HID, "QCOM9999") } }\n'
        print("INFO seed mode: temp fragment gains Device(SEED0) HID QCOM9999 (invented)")

    merged_text = MERGED_SRC.read_text(errors="ignore")
    merged = parse_devices(merged_text)
    frag = parse_devices(frag_text)
    mmap = {d["path"]: d for d in merged}
    print(f"INFO merged DSDT devices={len(merged)} fragment devices={[d['name'] for d in frag]}")

    # --- merged snapshot: PRTC present, flash/vib/LED leftovers absent ---
    prtcs = [d for d in merged if d["name"] == "PRTC"]
    prtc = prtcs[0] if len(prtcs) == 1 else None
    check(prtc is not None and prtc["path"] == "\\_SB.PRTC",
          f"merged DSDT has exactly one PRTC at \\_SB.PRTC (got {[d['path'] for d in prtcs]})")
    if prtc:
        check(prtc["hid"] == "ACPI000E", f"PRTC HID == ACPI000E (got {prtc['hid']}, line {prtc['line']})")
        check("\\_SB.PMAP" in prtc["dep"], f"PRTC _DEP references PMAP (got {prtc['dep']})")
        check(not prtc["crs"] and "Memory32Fixed" not in prtc["body"],
              "PRTC has no _CRS (ABD field transport; _CRS-subset-DT vacuous)")
        check("GenericSerialBus" in prtc["body"] or "I2cSerialBus" in prtc["body"],
              "PRTC transport is a serial-bus Field on ABD.ROP1")
    pmap = mmap.get("\\_SB.PMAP")
    check(pmap is not None and pmap["hid"] == "QCOM142F",
          f"merged PMAP HID == QCOM142F (got {pmap['hid'] if pmap else None})")
    if pmap:
        check(not pmap["crs"], "PMAP _CRS has no Memory32Fixed (end-tag dummy; subset vacuous)")
    abd = mmap.get("\\_SB.ABD")
    check(abd is not None and abd["hid"] == "QCOM1427",
          f"merged ABD HID == QCOM1427 (got {abd['hid'] if abd else None})")
    leftover_re = re.compile(r"^(FLASH|VIB|HWN|CAMF|RTC\d|LED)")
    bad_names = sorted(d["path"] for d in merged if leftover_re.match(d["name"]))
    check(not bad_names, f"merged leftover FLASH/VIB/HWN/CAMF/LED device names == 0 (got {bad_names})")
    check("PNP0B00" not in merged_text, "merged: PNP0B00 literal absent (no CMOS RTC device)")
    check("QCOM146D" not in merged_text and "QCOM146E" not in merged_text
          and "QCOM1406" not in merged_text and "SECHWN" not in merged_text,
          "merged: HWN0/HWN1/CAMF/HWNS HIDs absent")

    # --- sister constants embedded + live clone re-parse when present ---
    clone_root = TMP / "Silicium-ACPI"
    if clone_root.is_dir():
        print(f"INFO sister clone present: {clone_root} (live re-parse)")
        for brand in ("surya", "a52q"):
            p = clone_root / SISTER_RELS[brand]
            check(p.exists(), f"sister {brand} DSDT exists in clone")
            if not p.exists(): continue
            t = p.read_text(errors="ignore")
            devs = {d["name"]: d for d in parse_devices(t)}
            for name, hid in SISTER[brand].items():
                d = devs.get(name)
                check(d is not None and d["hid"] == hid,
                      f"clone {brand} {name} HID == {hid} (got {d['hid'] if d else None}, line {d['line'] if d else '-'})")
            camf = devs.get("CAMF")
            if camf:
                sta_zero = "Return (Zero)" in camf["body"]
                sta_full = "Return (0x0F)" in camf["body"]
                exp_zero = (brand == "surya")
                check(sta_zero == exp_zero and sta_full == (not exp_zero),
                      f"clone {brand} CAMF _STA {'Zero' if exp_zero else '0x0F'} (sisters disagree)")
            check("PNP0B00" not in t, f"clone {brand}: PNP0B00 absent")
            check(not re.search(r"\bRTC\b", t), f"clone {brand}: RTC identifier absent (no PEP0/GLNK RTC _DSM)")
            check("RtcAlarm" not in t, f"clone {brand}: RtcAlarm absent from DSDT")
    else:
        print("INFO sister clone absent; embedded constants used (clone-verified pre-cleanup)")

    # --- INF HID set ---
    codes, mode, clone = inf_codes()
    print(f"INFO INF HID set mode: {mode}; 142F={'142F' in codes} 146D={'146D' in codes} "
          f"000E={'000E' in codes} 1406={'1406' in codes} 146E={'146E' in codes}")
    check("142F" in codes, "INF set contains 142F (QcPmicApps binds PMAP)")
    check("146D" in codes, "INF set contains 146D (qchwnled7150 binds HWN0)")
    check("000E" not in codes, "INF set lacks 000E (no BSP INF binds PRTC)")
    check("1406" not in codes and "0806" not in codes, "INF set lacks CAMF HIDs 1406/0806")
    check("146E" not in codes and "086E" not in codes, "INF set lacks HWN1 HIDs 146E/086E")
    if clone is not None:
        infs = sorted(clone.rglob("*.inf"))
        check(len(infs) == 109, f"clone: exactly 109 INFs decoded (got {len(infs)})")
        for tok in (r"\bvibrator\b", r"\bhaptic", r"AW36515", r"s2mu107", r"SECHWN"):
            hits = [p.name for p in infs if re.search(tok, decode_inf(p), re.I)]
            check(not hits, f"clone: token {tok} in 0 INFs (got {hits[:3]})")
        for fname, exp in [("qchwnled7150.inf", {"146D"}), ("QcPmicApps7150.inf", {"142F"})]:
            ps = [p for p in infs if p.name.lower() == fname.lower()]
            got = inf_codes_of(decode_inf(ps[0])) if ps else set()
            check(bool(ps) and got == exp, f"clone: {fname} binds exactly {sorted(exp)} (got {sorted(got)})")
    else:
        print("INFO clone absent; per-INF token checks use embedded constants (mode 2/3)")

    # --- DT ground truth ---
    dts = dt_files()
    print(f"INFO DT files: { {k: str(v) for k, v in dts.items()} }")
    check(all(k in dts for k in REQUIRED_DT),
          f"required DT sources located (got {sorted(dts)})")
    pm = dt_text(dts, "pm6150.dtsi"); pml = dt_text(dts, "pm6150l.dtsi")
    a71 = dt_text(dts, "sm7150-samsung-a71.dts")
    ovl = dt_text(dts, "sm7150-sec-a71-eur-overlay-r07.dts")
    stk = dt_text(dts, "stock-a71.dts")
    if dts:
        # RTC: PM6150 SID0 rtc@6000 + alarm@6100, board enables
        check(bool(re.search(r"pm6150_rtc:\s*rtc@6000", pm))
              and 'compatible = "qcom,pm8941-rtc"' in pm
              and re.search(r"reg\s*=\s*<0x6000>,\s*<0x6100>", pm)
              and re.search(r"<0x0\s+0x61\s+0x1\s+IRQ_TYPE_EDGE_RISING>", pm),
              f"pm6150.dtsi: pm6150_rtc rtc@6000 qcom,pm8941-rtc reg 6000/6100 IRQ61 (line {dt_line(pm, r'pm6150_rtc:')})")
        blk = re.search(r"&pm6150_rtc\s*\{([^}]*)\}", a71, re.S)
        check(bool(blk) and 'status = "okay"' in blk.group(1),
              f"a715f.dts: &pm6150_rtc status okay (line {dt_line(a71, r'&pm6150_rtc')})")
        check(cnt(ovl, r"\brtc\b") == 0, "overlay r07: RTC word 0 hits (inherits base RTC node)")
        # Flash: PM6150L led@d300, board flash_0/1
        check(bool(re.search(r"pm6150l_flash:\s*led-controller@d300", pml))
              and 'compatible = "qcom,pm6150l-flash-led", "qcom,spmi-flash-led"' in pml
              and re.search(r"reg\s*=\s*<0xd300>", pml),
              f"pm6150l.dtsi: led-controller@d300 qcom,pm6150l-flash-led (line {dt_line(pml, r'pm6150l_flash:')})")
        fi = a71.find("&pm6150l_flash")
        fseg = a71[fi:fi+1200] if fi >= 0 else ""
        check(fi >= 0 and fseg.count("LED_FUNCTION_FLASH") >= 2
              and "led-0" in fseg and "led-1" in fseg and "led-sources = <1>" in fseg and "led-sources = <2>" in fseg,
              f"a715f.dts: &pm6150l_flash led-0/led-1 LED_FUNCTION_FLASH src1/src2 (line {dt_line(a71, r'&pm6150l_flash')})")
        check('compatible = "qcom,camera-flash"' in ovl and "qcom,flash_0" in ovl and "qcom,torch_0" in ovl,
              f"overlay r07: qcom,flash_0/torch_0/camera-flash@0 fragment (camera-flash line {dt_line(ovl, r'qcom,camera-flash')})")
        # Flash conflict population: s2mu107-fled
        blk = re.search(r"flash_led\s*\{([^}]*)\}", ovl, re.S)
        check('qcom,s2mu107-fled' in ovl and blk is not None and "reg = <0x74>" in blk.group(1),
              f"overlay r07: s2mu107-fled flash_led reg 0x74 conflict population (line {dt_line(ovl, r's2mu107-fled')})")
        # Vibrator conflict: PM6150 LDO @5300 vs samsung LPG-PWM
        check(bool(re.search(r"pm6150_vib:\s*vibrator@5300", pm))
              and 'compatible = "qcom,pm6150-vib", "qcom,pmi632-vib"' in pm
              and re.search(r"reg\s*=\s*<0x5300>", pm),
              f"pm6150.dtsi: vibrator@5300 qcom,pm6150-vib SID1 (line {dt_line(pm, r'pm6150_vib:')})")
        blk = re.search(r"&pm6150_vib\s*\{([^}]*)\}", a71, re.S)
        check(bool(blk) and 'status = "okay"' in blk.group(1),
              f"a715f.dts: &pm6150_vib status okay (line {dt_line(a71, r'&pm6150_vib')})")
        blk = re.search(r"samsung,vibrator\s*\{([^}]*)\}", ovl, re.S)
        check(bool(blk) and 'samsung,vib_type = "COINDC"' in blk.group(1)
              and re.search(r"pwms\s*=\s*<0xffffffff\s+0x0\s+0xf4240>", blk.group(1)),
              f"overlay r07: samsung,vibrator COINDC pwms=<LPG 0 1000000> conflict (line {dt_line(ovl, r'samsung,vibrator')})")
        check("pm6150l_pwm" in ovl, "overlay r07: pm6150l_pwm symbol names the LPG PWM source")
        # Notification LED LPG tri-led (HWN0 DT leg)
        check(bool(re.search(r"pm6150l_pwm:\s*pm6150l_lpg:\s*pwm", pml)) and "qcom,pm6150l-lpg" in pml,
              f"pm6150l.dtsi: pm6150l_lpg pwm node (line {dt_line(pml, r'pm6150l_lpg')})")
        li = a71.find("&pm6150l_lpg")
        lseg = a71[li:li+900] if li >= 0 else ""
        check(li >= 0 and all(f"led@{i}" in lseg for i in (1, 2, 3)),
              f"a715f.dts: &pm6150l_lpg led@1/2/3 tri-led (line {dt_line(a71, r'&pm6150l_lpg')})")
        # AW36515 zero-hit across every located DT source
        check(all(cnt(t, r"aw36515") == 0 for t in (pm, pml, a71, ovl, stk)),
              "AW36515 literal 0 hits in all located DT sources")
        # Stock corroboration (optional source)
        if stk:
            check(all(s in stk for s in ('"qcom,qpnp-rtc"', "pm6150_rtc_rw@6000", "pm6150_rtc_alarm@6100",
                                         '"qcom,qpnp-vibrator-ldo"', '"qcom,qpnp-flash-led-v2"')),
                  "stock-a71.dts: qpnp-rtc rw/alarm + vibrator-ldo + flash-led-v2 nodes present")
            si = stk.find("qcom,leds@d300")
            sseg = stk[si:si+700] if si >= 0 else ""
            check(si >= 0 and 'compatible = "qcom,qpnp-flash-led-v2"' in sseg
                  and 'status = "okay"' in sseg and "reg = <0xd300 0x100>" in sseg,
                  f"stock-a71.dts: flash-led-v2@d300 status okay reg d300/100 (line {dt_line(stk, r'qpnp-flash-led-v2')})")

    # --- audit classification coverage (both modes) ---
    md = AUDIT.read_text(errors="ignore")
    rows = {}
    for line in md.splitlines():
        m = re.match(r"\|\s*([A-Z0-9][A-Z0-9-]*)\s*\|", line)
        if m and m.group(1) in EXPECTED_VERDICTS and m.group(1) not in rows: rows[m.group(1)] = line
    check(set(rows) == set(EXPECTED_VERDICTS), f"audit table covers all 8 candidates (got {sorted(rows)})")
    for k, v in EXPECTED_VERDICTS.items():
        check(v in rows.get(k, ""), f"audit verdict {k} == {v}")
    check("HWN0" in md and "HWN1" in md and "UNKNOWN" in md,
          "audit identifies HWN0/HWN1 as this lane's UNKNOWN-12 rows")

    # --- fragment: zero devices; seed detector ---
    def detector(devs):
        return [d["name"] for d in devs]  # any device in zero-scope fragment is a failure
    if not SEED:
        seeded = parse_devices(frag_text + '\nScope (\\_SB) { Device (SEED0) { Name (_HID, "QCOM9999") } }\n')
        caught = any(d["name"] == "SEED0" and d["hid"] == "QCOM9999"
                     and not hid_traced(d["hid"], d["cid"], codes) for d in seeded)
        check(caught and len(detector(seeded)) > 0,
              "seed self-check: invented SEED0/QCOM9999 in temp fragment detected (device + HID untraced)")
    check(len(frag) == 0, f"negative mode: fragment emits zero devices (got {[d['name'] for d in frag]})")
    for d in frag:
        check(not d["crs"], f"{d['name']} _CRS subset DT (vacuous: no Memory32Fixed expected)")
    all_paths = [d["path"] for d in merged] + [d["path"] for d in frag]
    dups = [p for p in set(all_paths) if all_paths.count(p) > 1]
    check(not dups, f"merged+fragment duplicate device paths == 0 (got {dups[:5]})")

    # --- temp merged + fragment compile ---
    if COMPILE.exists(): shutil.rmtree(COMPILE)
    COMPILE.mkdir(parents=True)
    text = merged_text.rstrip().splitlines()
    assert text[-1].strip() == "}" and text[-2].strip() == "}", "merged tail shape changed; update harness insert point"
    text[-2:-2] = frag_text.rstrip().splitlines()
    merged_path = COMPILE / "merged-rtcflash.dsl"
    merged_path.write_text("\n".join(text) + "\n")
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(COMPILE / "out"), str(merged_path)], capture_output=True, text=True)
    IASL_LOG.write_text(r.stdout + r.stderr)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    errs = int(m.group(1)) if m else -1; warns = int(m.group(2)) if m else -1
    print(f"INFO iasl rc={r.returncode} errors={errs} warnings={warns} log={IASL_LOG.relative_to(ROOT)}")
    check(r.returncode == 0 and errs == 0, f"temp merged+fragment iasl 0 errors (rc={r.returncode} errors={errs})")
    check(warns == 0, f"temp merged+fragment iasl 0 warnings (got {warns})")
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
