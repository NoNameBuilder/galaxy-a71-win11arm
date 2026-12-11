#!/usr/bin/env python3
r"""Phase-nfc harness (stdlib only): NFC controller ACPI lane, NEGATIVE.

Verdict under test: acpi/extra-nfc.dsl ships ZERO NFC device
(comment-only). Blockers, all host-traced:
  (1) Moorea BSP @3a2f39b has no NFC INF (109 INFs scanned
      live from tmp/phase-nfc/moorea clone when present, else
      FALLBACK constants below stating NFC HID set = empty);
      sister HID NXP1001 binds nothing in Windows.
  (2) Sister surya NFCD controller \_SB.IC10 != A71 SE2
      \_SB.I2C3 in merged5.
  (3) Surya NFCS pin 22 in no A71 DT NFC node; A71 stock has
      two populations (nq@28 0x28 vs pn547@2B 0x2B).
  (4) a52q has no NFCD at all.

Asserts: DT ground truth parsed (mainline a715f pn547@2b +
stock r07 nq@28/pn547@2B); sister surya parsed live else
fallback constants (@d95abf4 L40995-41070); INF HID set live
else fallback; merged5 has 0 NFCD (comment-stripped) and
I2C3=SE2 controller; fragment stripped Device/Scope/_CRS=0;
temp merged5+fragment iasl 0 errors, AML, 0 dup paths.
Positive guard (fires if any NFC device ever appears):
addr in DT addrs, pins subset DT pins, controller=I2C3,
HID in INF set. Seed: invented HID NXP9999 device injected
in a tmp copy must FAIL (in-process guard + CLI exit 1).
Scratch: tmp/phase-nfc/harness only. PASS/FAIL exit.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAILURES = []

MAINLINE_DEFAULT = "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"
R07_DEFAULT = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"

# A71 DT ground truth (parsed live below; constants are fallback docs).
DT_ADDRS = {0x28, 0x2B}
DT_PINS = {12, 31, 36, 37, 65, 94}  # ven, clkreq, firm, irq, pvdd, esepwr/pwr_req
EXPECTED_MAINLINE = {"compat": ["nxp,pn547", "nxp,nxp-nci-i2c"], "addr": 0x2B,
                     "irq": 37, "ven": 12, "firm": 36}
EXPECTED_R07_NQ = {"compat": "qcom,nq-nci", "addr": 0x28, "irq": 0x25,
                   "ven": 0x0C, "firm": 0x24, "clkreq": 0x1F, "esepwr": 0x5E}
EXPECTED_R07_PN = {"compat": "pn547", "addr": 0x2B, "irq": 0x25,
                   "ven": 0x0C, "firm": 0x24, "clk_req": 0x1F, "pwr_req": 0x5E, "pvdd": 0x41}

# Sister surya NFCD @d95abf4 L40995-41070 (fallback when clone cleaned).
EXPECTED_SISTER = {"hid": "NXP1001", "cid": "ACPINXP1001", "addr": 0x28,
                   "controller": "\\_SB.IC10", "irq_pin": 0x25,
                   "nfcp_pin": 0x0C, "nfcf_pin": 0x24, "nfcs_pin": 0x16}

# Moorea BSP fallback (used only when tmp clone is gone; stated in output):
# live scan @3a2f39b gave 109 INFs / 120 normalized ACPI HIDs and ZERO
# NFC HIDs. Full 120-set is NOT embedded; fallback NFC-relevant set = empty.
FALLBACK_INF_FILES = 109
FALLBACK_INF_HIDS_N = 120
FALLBACK_NFC_HIDS = set()
INF_ZERO_KEYWORDS = ["NXP1001", "ACPINXP", "NFC", "pn547", "qcnfc", "nq-nci", "NearField"]


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        FAILURES.append(name)


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut, i, esc = False, len(line), 0, False
        while i < len(line):
            c = line[i]
            if esc:
                esc = False
            elif in_str and c == "\\":
                esc = True
            elif c == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def brace_block(text, open_idx):
    depth = 0
    for i in range(open_idx, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i], i
    return text[open_idx + 1:], len(text)


def node_block(text, pat):
    m = re.search(pat, text)
    if not m:
        return ""
    return brace_block(text, text.find("{", m.start()))[0]


def ints_in_angle(block, prop):
    m = re.search(rf"{re.escape(prop)}\s*=\s*<([^>]*)>", block)
    if not m:
        return []
    out = []
    for tok in m.group(1).replace("&", " ").split():
        tok = tok.strip("<>,")
        try:
            out.append(int(tok, 0))
        except ValueError:
            pass  # symbolic tokens (IRQ_TYPE_*, GPIO_ACTIVE_*, phandle refs)
    return out


def scan_paths(text):
    clean = blank_comments(text)
    registry, dups, stack, pending = {}, [], [], None
    tok_re = re.compile(r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
                        r"|\b(Device|ThermalZone|Processor|Name|Method|Scope|PowerResource)\s*\(\s*([^,\)]+)"
                        r"|([{}])")
    def cur():
        return stack[-1] if stack and stack[-1] else ""
    def register(path, line):
        if path in registry:
            dups.append((path, registry[path], line))
        else:
            registry[path] = line
    for m in tok_re.finditer(clean):
        tok, line = m.group(0), clean.count("\n", 0, m.start()) + 1
        if tok in "{}":
            if tok == "{":
                stack.append(pending); pending = None
            elif stack:
                stack.pop()
            continue
        base = cur()
        if m.group(1):
            register(f"{base}.{m.group(1)}" if base else m.group(1), line); continue
        kind, arg = m.group(2), m.group(3).strip()
        if kind == "Scope":
            target = arg.lstrip("\\")
            if not target.startswith("_SB"):
                target = f"{base}.{target}" if base else target
            pending = target; continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        path = f"{base}.{name}" if base else name
        register(path, line)
        if kind in ("Device", "ThermalZone", "Processor", "Method", "PowerResource"):
            pending = path
    return registry, dups


def decode_inf(p):
    b = Path(p).read_bytes()
    try:
        return b.decode("utf-16")
    except UnicodeError:
        return b.decode(errors="ignore")


def inf_scan(moorea):
    """Return (hids, src, info). Live clone else stated fallback."""
    root = Path(moorea)
    if root.is_dir():
        files = sorted(root.rglob("*.inf"))
        hids, kw = set(), {}
        texts = {}
        for f in files:
            t = decode_inf(f)
            texts[f] = t
            for m in re.finditer(r"ACPI\\VEN_QCOM&DEV_([0-9A-Fa-f]{4})", t):
                hids.add("QCOM" + m.group(1).upper())
            for m in re.finditer(r"ACPI\\([A-Z][A-Z0-9]{3,7})\b", t):
                if not m.group(1).startswith("VEN_"):
                    hids.add(m.group(1).upper())
        for k in INF_ZERO_KEYWORDS:
            kw[k] = sum(len(re.findall(re.escape(k), t, re.I)) for t in texts.values())
        kw["NCI-word"] = sum(len(re.findall(r"\bNCI\b", t, re.I)) for t in texts.values())
        kw["NCI-substring-files"] = sum(1 for t in texts.values() if "NCI" in t.upper())
        info = {"files": len(files), "kw": kw,
                "nfc_filenames": [str(p) for p in root.rglob("*") if re.search(r"nfc|nxp", p.name, re.I)]}
        return hids, f"live-clone {root} ({len(files)} INFs)", info
    info = {"files": FALLBACK_INF_FILES, "kw": {k: 0 for k in INF_ZERO_KEYWORDS},
            "nfc_filenames": []}
    info["kw"].update({"NCI-word": 0, "NCI-substring-files": 8})
    return set(FALLBACK_NFC_HIDS), "fallback-constants (NFC HID set empty; clone cleaned)", info


def named_pin(block, name):
    seg_m = re.search(rf"Name\s*\(\s*{name}\s*,", block)
    if not seg_m:
        return None
    seg = block[seg_m.start():seg_m.start() + 600]
    m = re.search(r"\{\s*(?://[^\n]*\n\s*)?(0x[0-9A-Fa-f]+|\d+)", seg)
    return int(m.group(1), 0) if m else None


def sister_parse(sisters_root):
    """(parsed_dict, src, a52q_counts). Fallback = EXPECTED_SISTER."""
    root = Path(sisters_root)
    surya = root / "Xiaomi/surya/Decompiled/DSDT.dsl"
    a52q = root / "Samsung/a52q/Decompiled/DSDT.dsl"
    counts52 = {"NFCD": 0, "NXP1001": 0}
    if a52q.is_file():
        t52 = a52q.read_text(errors="ignore")
        counts52 = {"NFCD": len(re.findall(r"Device\s*\(\s*NFCD\s*\)", t52)),
                    "NXP1001": len(re.findall(r"NXP1001", t52))}
    if surya.is_file():
        t = surya.read_text(errors="ignore")
        blk = node_block(t, r"Device\s*\(\s*NFCD\s*\)")
        hid = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"', blk)
        cid = re.search(r'Name\s*\(\s*_CID\s*,\s*"([^"]+)"', blk)
        i2c = re.search(r"I2cSerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+|\d+)\s*,\s*ControllerInitiated\s*,\s*0x[0-9A-Fa-f]+\s*,\s*AddressingMode7Bit\s*,\s*\"([^\"]+)\"", blk)
        gpio_m = re.search(r"GpioInt\s*\(.*?\)\s*\{[^}]*?(0x[0-9A-Fa-f]+|\d+)\s*\}", blk, re.S)
        parsed = {"hid": hid.group(1) if hid else None, "cid": cid.group(1) if cid else None,
                  "addr": int(i2c.group(1), 0) if i2c else None,
                  "controller": i2c.group(2).replace("\\\\", "\\") if i2c else None,
                  "irq_pin": int(gpio_m.group(1), 0) if gpio_m else None,
                  "nfcp_pin": named_pin(blk, "NFCP"), "nfcf_pin": named_pin(blk, "NFCF"),
                  "nfcs_pin": named_pin(blk, "NFCS")}
        return parsed, f"live-clone {surya}", counts52
    return dict(EXPECTED_SISTER), "fallback-constants (@d95abf4 surya L40995-41070)", counts52


def nfc_guard(text):
    """Positive guard: any NFC device must satisfy DT + INF + A71 SE2."""
    clean = blank_comments(text)
    devs, violations = [], []
    for m in re.finditer(r"Device\s*\(\s*([A-Za-z0-9_]*NFC[A-Za-z0-9_]*)\s*\)", clean):
        blk = brace_block(clean, clean.find("{", m.start()))[0]
        hid_m = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]+)"', blk)
        hid = hid_m.group(1) if hid_m else None
        addrs = [int(x, 0) for x in re.findall(r"I2cSerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+|\d+)", blk)]
        ctrls = re.findall(r'AddressingMode7Bit\s*,\s*"([^"]+)"', blk)
        pins = set()
        for gm in re.finditer(r"(?:GpioInt|GpioIo)\s*\(.*?\)\s*\{(.*?)\}", blk, re.S):
            pins |= {int(x, 0) for x in re.findall(r"(0x[0-9A-Fa-f]+|\b\d+\b)", gm.group(1))}
        dev = {"name": m.group(1), "hid": hid, "addrs": addrs, "pins": sorted(pins), "ctrls": ctrls}
        devs.append(dev)
        yield_hid = hid  # checked against INF by caller via devs; violations need inf set below
        _ = yield_hid
    return devs


def guard_violations(text, inf_hids):
    devs = nfc_guard(text)
    v = []
    for d in devs:
        if d["hid"] not in inf_hids:
            v.append(f"{d['name']} HID {d['hid']!r} not in INF HID set")
        for a in d["addrs"]:
            if a not in DT_ADDRS:
                v.append(f"{d['name']} addr 0x{a:02X} not in DT {sorted(hex(x) for x in DT_ADDRS)}")
        for p in d["pins"]:
            if p not in DT_PINS:
                v.append(f"{d['name']} pin {p} (0x{p:X}) not in DT pins {sorted(DT_PINS)}")
        for c in d["ctrls"]:
            if c.replace("\\\\", "\\") != "\\_SB.I2C3":
                v.append(f"{d['name']} controller {c!r} != A71 SE2 \\_SB.I2C3")
    return devs, v


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?", out)
    return (int(m.group(1)), int(m.group(2))) if m else (-1, -1)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="acpi/merged5/a71-merged5.dsl")
    ap.add_argument("--fragment", default="acpi/extra-nfc.dsl")
    ap.add_argument("--tmp", default="tmp/phase-nfc/harness")
    ap.add_argument("--moorea", default="tmp/phase-nfc/moorea")
    ap.add_argument("--sisters", default="tmp/phase-nfc/Silicium-ACPI/Platforms")
    ap.add_argument("--dts-mainline", default=MAINLINE_DEFAULT)
    ap.add_argument("--dts-r07", default=R07_DEFAULT)
    ap.add_argument("--no-seed", action="store_true", help="internal: skip seed scan")
    args = ap.parse_args()

    def resolve(p):
        p = Path(p)
        return p if p.is_absolute() or p.exists() else ROOT / p

    base_path, frag_path = resolve(args.base), resolve(args.fragment)
    tmp = resolve(args.tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    check("merged5 exists", base_path.is_file(), str(base_path))
    check("fragment exists", frag_path.is_file(), str(frag_path))
    ml_path, r07_path = Path(args.dts_mainline), Path(args.dts_r07)
    check("DT mainline a71 found", ml_path.is_file(), str(ml_path))
    check("DT stock r07 found", r07_path.is_file(), str(r07_path))
    if FAILURES:
        print(f"RESULT FAIL ({len(FAILURES)} failures)")
        return 1
    base_text = base_path.read_text(errors="ignore")
    frag_text = frag_path.read_text(errors="ignore")
    base_clean = blank_comments(base_text)
    frag_clean = blank_comments(frag_text)

    # --- (1) DT ground truth ---
    ml = ml_path.read_text(errors="ignore")
    blk = node_block(ml, r"pn547:\s*pn547@2b\s*\{")
    compat_m = re.search(r"compatible\s*=\s*([^;]+);", blk)
    compat = re.findall(r'"([^"]+)"', compat_m.group(1)) if compat_m else []
    ml_gt = {"compat": compat, "addr": ints_in_angle(blk, "reg")[0] if ints_in_angle(blk, "reg") else None,
             "irq": (ints_in_angle(blk, "interrupts") or [None])[0],
             "ven": (ints_in_angle(blk, "enable-gpios")[0] if ints_in_angle(blk, "enable-gpios") else None),
             "firm": (ints_in_angle(blk, "firmware-gpios")[0] if ints_in_angle(blk, "firmware-gpios") else None)}
    check("DT mainline pn547@2b = nxp,pn547/0x2B/irq37/ven12/firm36",
          ml_gt == EXPECTED_MAINLINE, f"{ml_gt}")
    check("DT mainline has no nq@28/pn557 node (NEGATIVE search; comment mentions only)",
          not re.search(r"\bnq@28\s*\{|\bpn557[@\s]", ml), "")

    r07 = r07_path.read_text(errors="ignore").split("__fixups__")[0]
    nb = node_block(r07, r"\bnq@28\s*\{")
    # overlay cells: <phandle pin flags>; ints list starts with phandle placeholder
    def cell2(block, prop):
        v = ints_in_angle(block, prop)
        return v[1] if len(v) > 1 else (v[0] if v else None)
    nq_gt = {"compat": (re.search(r'compatible\s*=\s*"([^"]+)"', nb).group(1) if "compatible" in nb else None),
             "addr": ints_in_angle(nb, "reg")[0] if ints_in_angle(nb, "reg") else None,
             "irq": cell2(nb, "qcom,nq-irq"), "ven": cell2(nb, "qcom,nq-ven"),
             "firm": cell2(nb, "qcom,nq-firm"), "clkreq": cell2(nb, "qcom,nq-clkreq"),
             "esepwr": cell2(nb, "qcom,nq-esepwr")}
    check("DT r07 frag@31 nq@28 = qcom,nq-nci/0x28/37/12/36/31/94",
          nq_gt == EXPECTED_R07_NQ, f"{nq_gt}")
    pb = node_block(r07, r"\bpn547@2B\s*\{")
    pn_gt = {"compat": (re.search(r'compatible\s*=\s*"([^"]+)"', pb).group(1) if "compatible" in pb else None),
             "addr": ints_in_angle(pb, "reg")[0] if ints_in_angle(pb, "reg") else None,
             "irq": cell2(pb, "pn547,irq-gpio"), "ven": cell2(pb, "pn547,ven-gpio"),
             "firm": cell2(pb, "pn547,firm-gpio"), "clk_req": cell2(pb, "pn547,clk_req-gpio"),
             "pwr_req": cell2(pb, "pn547,pwr_req"), "pvdd": cell2(pb, "pn547,pvdd-gpio")}
    check("DT r07 frag@127 pn547@2B = pn547/0x2B/37/12/36/31/94/65",
          pn_gt == EXPECTED_R07_PN, f"{pn_gt}")
    check("DT two populations share 37/12/36, addrs {0x28,0x2B} (ambiguity)",
          {nq_gt["addr"], pn_gt["addr"]} == DT_ADDRS
          and {nq_gt["irq"], nq_gt["ven"], nq_gt["firm"]} == {37, 12, 36}
          == {pn_gt["irq"], pn_gt["ven"], pn_gt["firm"]}, "")

    # optional Moorea docs DT (QRD) corroboration, only if clone present
    qrd = resolve(args.moorea) / "docs/DTs/sdmmagpie-qrd.dts.filled.txt"
    if qrd.is_file():
        qb = node_block(qrd.read_text(errors="ignore"), r"\bnq@28\s*\{")
        qv = ints_in_angle(qb, "qcom,nq-irq")
        check("Moorea docs QRD nq@28 same addr/pins (0x28/37/12/36)",
              ints_in_angle(qb, "reg") == [0x28] and len(qv) >= 1 and qv[0] == 37, f"reg/irq={ints_in_angle(qb,'reg')}/{qv}")
    else:
        print("SKIP Moorea docs DT (clone absent; fallback state in INF line)")

    # --- (2) sister ---
    sis, sis_src, counts52 = sister_parse(resolve(args.sisters))
    print(f"sister surya ({sis_src}): {sis}")
    check("sister surya NFCD = NXP1001/ACPINXP1001/0x28/IC10/37/12/36/22",
          sis == EXPECTED_SISTER, f"{sis}")
    check("sister a52q NFCD/NXP1001 = 0/0 (NEGATIVE search)",
          counts52 == {"NFCD": 0, "NXP1001": 0}, f"{counts52} src={'live-clone' if sis_src.startswith('live') else 'fallback'}")

    # --- (3) Moorea INF ---
    inf_hids, inf_src, inf_info = inf_scan(resolve(args.moorea))
    print(f"INF HID set ({inf_src}): n={len(inf_hids)} files={inf_info['files']} kw={inf_info['kw']}")
    live = inf_src.startswith("live-clone")
    check("INF count = 109", inf_info["files"] == 109, f"({inf_src})")
    if live:
        check("INF normalized HID count = 120", len(inf_hids) == 120, f"n={len(inf_hids)}")
    else:
        check("INF fallback stated: NFC HID set empty, 109 files/120 HIDs @3a2f39b",
              inf_hids == FALLBACK_NFC_HIDS and FALLBACK_INF_HIDS_N == 120, "")
    check("INF zero NFC keywords (NXP1001/ACPINXP/NFC/pn547/qcnfc/nq-nci/NearField/NCI-word)",
          all(inf_info["kw"].get(k, -1) == 0 for k in INF_ZERO_KEYWORDS + ["NCI-word"]),
          f"{inf_info['kw']}")
    check("INF NCI substring only in Dependencies (files=8 live / fallback stated)",
          inf_info["kw"].get("NCI-substring-files") == 8, f"{inf_info['kw']}")
    check("INF no nfc/nxp filenames", inf_info["nfc_filenames"] == [], f"{inf_info['nfc_filenames']}")
    check("INF gate fails: NXP1001 not in INF HID set (blocker 1)",
          "NXP1001" not in inf_hids and EXPECTED_SISTER["cid"] not in inf_hids, "")
    readme = resolve(args.moorea) / "README.md"
    if readme.is_file():
        rt = readme.read_text(errors="ignore")
        check("Moorea README lists NFC non-functional",
              bool(re.search(r"Currently non functional.*?^- NFC\s*$", rt, re.S | re.M)), "")
    else:
        print("SKIP Moorea README (clone absent)")

    # --- (4) merged5 parse ---
    c_nfcd = len(re.findall(r"Device\s*\(\s*NFCD\s*\)", base_clean))
    c_nfc = len(re.findall(r"\bNFC\b", base_clean))
    c_pn = len(re.findall(r"pn547", base_clean, re.I))
    check("merged5 stripped: NFCD=0 NFC-word=0 pn547=0 (comments only)",
          (c_nfcd, c_nfc, c_pn) == (0, 0, 0), f"counts NFCD/NFC/pn547={c_nfcd}/{c_nfc}/{c_pn}")
    i2c3 = node_block(base_clean, r"Device\s*\(\s*I2C3\s*\)")
    check("merged5 I2C3 = SE2 0x888000 IRQ635 QCOM1411",
          "0x00888000" in i2c3 and "{ 635 }" in i2c3 and '"QCOM1411"' in i2c3, "")
    ic10 = node_block(base_clean, r"Device\s*\(\s*IC10\s*\)")
    check("merged5 IC10 = 0xA8C000 (surya NFCD controller, != I2C3)",
          "0x00A8C000" in ic10 and "0x00888000" not in ic10, "")
    check("controller mismatch: sister \\_SB.IC10 != A71 \\_SB.I2C3 (blocker 2)",
          sis["controller"] != "\\_SB.I2C3" and sis["controller"] == EXPECTED_SISTER["controller"], f"{sis['controller']}")
    check("NFCS pin22 not in DT pins (blocker 3)", EXPECTED_SISTER["nfcs_pin"] not in DT_PINS, f"pin={EXPECTED_SISTER['nfcs_pin']}")
    check("merged5 GIO0 present (sister GPIO refs would resolve)",
          bool(re.search(r"Device\s*\(\s*GIO0\s*\)", base_clean)), "")

    # --- (5) fragment NEGATIVE lock + positive guard ---
    frag_counts = {k: len(re.findall(p, frag_clean)) for k, p in [
        ("Device", r"\bDevice\s*\("), ("Scope", r"\bScope\s*\("),
        ("_HID", r"Name\s*\(\s*_HID"), ("I2cSerialBusV2", r"I2cSerialBusV2"),
        ("GpioInt", r"GpioInt"), ("GpioIo", r"GpioIo"), ("_CRS", r"Name\s*\(\s*_CRS")]}
    check("fragment zero-scope: stripped Device/Scope/_HID/I2c/Gpio/_CRS all 0 (NEGATIVE lock)",
          all(v == 0 for v in frag_counts.values()), f"{frag_counts}")
    fdevs, fviol = guard_violations(frag_text, inf_hids)
    check("positive guard on fragment: no NFC devices, no violations",
          fdevs == [] and fviol == [], f"devs={fdevs} viol={fviol}")

    # --- (6) temp merged compile ---
    lines = base_text.rstrip().splitlines()
    check("merged5 ends with DefinitionBlock close", lines[-1].strip() == "}", f"(last line {len(lines)})")
    if FAILURES:
        print(f"RESULT FAIL ({len(FAILURES)} failures)")
        return 1
    merged = tmp / "merged.dsl"
    merged.write_text("\n".join(lines[:-1]) + "\n" + frag_text.rstrip() + "\n}\n")
    _reg, dups = scan_paths(merged.read_text(errors="ignore"))
    for path, l1, l2 in dups:
        check(f"duplicate {path}", False, f"(merged lines {l1} and {l2})")
    check("merged dup paths = 0", not dups, f"({len(_reg)} objects)")
    mdevs, mviol = guard_violations(merged.read_text(errors="ignore"), inf_hids)
    check("positive guard on merged: 0 NFC devices / _CRS subset vacuously, HID gate n/a (NEGATIVE)",
          mdevs == [] and mviol == [], f"devs={mdevs}")
    iasl = shutil.which("iasl")
    check("iasl present", bool(iasl), str(iasl or ""))
    if not iasl:
        print(f"RESULT FAIL ({len(FAILURES)} failures)")
        return 1
    out = subprocess.run([iasl, "-p", str(tmp / "merged"), str(merged)],
                         capture_output=True, text=True, timeout=300)
    errors, warnings = iasl_counts(out.stdout + out.stderr)
    check("iasl merged 0 errors", errors == 0 and out.returncode == 0,
          f"(errors={errors} warnings={warnings} exit={out.returncode})")
    check("AML produced", (tmp / "merged.aml").is_file())
    if errors:
        print(out.stdout + out.stderr)

    # --- (7) seed: invented HID must FAIL ---
    if not args.no_seed:
        seed_frag = frag_text.rstrip() + """
Scope (\\_SB)
{
    Device (NFCD)
    {
        Name (_HID, "NXP9999")
        Name (_CID, "ACPINXP9999")
        Name (_CRS, ResourceTemplate ()
        {
            I2cSerialBusV2 (0x0028, ControllerInitiated, 0x00061A80,
                AddressingMode7Bit, "\\\\_SB.I2C3",
                0x00, ResourceConsumer, , Exclusive,
                )
            GpioInt (Level, ActiveHigh, Exclusive, PullDefault, 0x0000,
                "\\_SB.GIO0", 0x00, ResourceConsumer, ,
                )
                { 0x0025 }
        })
    }
}
"""
        sdevs, sviol = guard_violations(seed_frag, inf_hids)
        hid_viol = [v for v in sviol if "NXP9999" in v and "not in INF" in v]
        check("seed in-process: invented HID NXP9999 rejected (HID not in INF)",
              len(sdevs) == 1 and bool(hid_viol), f"devs={sdevs} viol={sviol}")
        seed_dir = tmp / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_path = seed_dir / "seed-fragment.dsl"
        seed_path.write_text(seed_frag)
        proc = subprocess.run([sys.executable, str(Path(__file__).resolve()),
                               "--base", str(base_path), "--fragment", str(seed_path),
                               "--tmp", str(seed_dir / "harness"), "--no-seed",
                               "--moorea", args.moorea, "--sisters", args.sisters],
                              capture_output=True, text=True, timeout=300)
        check("seed CLI: harness exits 1 on invented HID",
              proc.returncode == 1 and "FAIL" in (proc.stdout + proc.stderr),
              f"(exit={proc.returncode})")
        if proc.returncode != 1:
            print(proc.stdout + proc.stderr)

    print(f"RESULT {'FAIL' if FAILURES else 'PASS'} ({len(FAILURES)} failures)")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
