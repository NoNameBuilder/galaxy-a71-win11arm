#!/usr/bin/env python3
"""Proof harness for acpi/extra-pon-win.dsl (PON via PM01-emulated GpioInt
pins in BTNS, POSITIVE construct). Stdlib only.

Method (stated): corpus dir (default tmp/phase-ponwin/corpus) holds shallow
clones made for this lane: Silicium-ACPI @d95abf4 (27 DSDTs), Project-Aloha
windows_silicon_qcom_moorea @3a2f39b (109 INFs), WOA lahaina @b15ff64d
(160 INFs), kona @22221a09 (136 INFs), rennell @b9b9f48 / warlock @bfc0a7e7
(0 INFs, empty skeleton trees), edk2-porting WOA-Drivers @52434637
(143 .inf_), Lumia950XLPkg @cfc68a4d (UEFI Pm8x41 PON + BTNS ASL),
LumiaButtonsGPIO @1e67adc1, LiberNT @3813724d (genbtn.inf binds ACPI0011),
plus fold3-buttons.asl (agcarbajo Fold3 @4deac2f9, saved file).
INF scan decodes UTF-16 (BOM / NUL heuristic) else UTF-8, deterministic
sorted file list per repo.

Modes: LIVE when the corpus Silicium-ACPI clone is present (all counts
recomputed from clones). RECORDED after scratch cleanup: corpus counts
fall back to the recorded table below (WARN), while perfect2/DT/fragment/
merge/audit asserts still run live. Mode is printed.

Asserts (positive mode): perfect2 SPMI/PMIC/PM01/PEP0/BTNS HIDs + PM01
_DSM1 {0,1}; DT PON parse (pwrkey 0x8:0, resin 0x8:1, no gpios, surya
same wiring); BSP INF corpus PON terms = 0 and pmicgpio bind map;
Silicium corpus: PON/resin/kpdpwr = 0 in 27 DSDTs, BTNS power entry
(_CRS index 0, ExclusiveAndWake, controller PM01) in all 15 full DSDTs,
_DSM1 == {power pin, vol- pin} always; Fold3 annotation KPDPWR/RESIN;
fragment HID bind (ACPI0011 bound in found INF corpus: LiberNT genbtn.inf;
in-box Windows HidInterrupt.sys per MS doc); fragment GpioInt pins
[0, 2, 1] all on \\_SB.PM01 mapping to DT PON irq pins 0/1; temp-merge
compile (perfect2 with BTNS _CRS/_DSD replaced by fragment) 0 iasl
errors, no duplicates.

--seed: appends an invented-HID device (QCOM0PON) to a temp fragment
copy; the HID-bind assert must FAIL -> exit 1.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PERFECT2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
AUDIT = ROOT / "acpi" / "PON-WIN-AUDIT.md"
QCOM = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
GPIO_UUID = "4f248f40-d5e2-499f-834c-27758ea1cd3f"
BTN_UUID = "fa6bd625-9ce8-470d-a2c7-b3ca36c4282e"

# Recorded at audit time (PON-WIN-AUDIT.md); used only in RECORDED mode.
RECORDED = {
    "bsp_inf_counts": {"moorea": 109, "lahaina": 160, "kona": 136,
                       "renegade-woa-drivers": 143, "rennell": 0, "warlock": 0},
    "bsp_inf_total": 548,
    "silicium_dsdt_count": 27,
    "silicium_btns_count": 15,
    "pmicgpio_binds": {"1430": ["Drivers/SOC/PMIC/GPIO/qcpmicgpio7150.inf"],
                       "1A2D": ["Drivers/SOC/PMIC/GPIO/qcpmicgpio8350.inf"],
                       "2530": ["Drivers/SOC/PMIC/GPIO/qcpmicgpio8250.inf"],
                       "0066": ["components/MSM8998/Platform/minimal/PMIC/qcpmicgpio8998.inf_"],
                       "0269": ["components/SDM845/Platform/minimal/PMIC/qcpmicgpio850.inf_"]},
    "acpi0011_binds": ["drivers/acpi/genbtn/genbtn.inf"],
}
counts = {"PASS": 0, "FAIL": 0, "WARN": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def strip_comments(text):
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt:
                out.append(nxt); i += 2; continue
            if c == '"':
                state = None
            i += 1
        elif state == "line":
            if c == "\n":
                out.append(c); state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/":
                state = None; i += 2
            else:
                if c == "\n":
                    out.append(c)
                i += 1
        else:
            if c == '"':
                state = "str"; out.append(c); i += 1
            elif c == "/" and nxt == "/":
                state = "line"; i += 2
            elif c == "/" and nxt == "*":
                state = "block"; i += 2
            else:
                out.append(c); i += 1
    return "".join(out)


def block_at(text, open_idx):
    depth, i = 0, open_idx
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i], i
        i += 1
    return text[open_idx + 1:], len(text) - 1


def device_block(code, name):
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", code)
    if not m:
        return None
    brace = code.find("{", m.end())
    return block_at(code, brace)[0] if brace >= 0 else None


def decode_inf(raw):
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", "ignore")
    if raw[:500].count(b"\x00") > 30:
        return raw.decode("utf-16le", "ignore")
    return raw.decode("utf-8", "ignore")


def gpioints(blk):
    """Return [(controller, pin_int, segment)] per GpioInt in block order."""
    out = []
    for m in re.finditer(r"GpioInt\s*\(", blk):
        seg_end = blk.find("{", m.end())
        seg = blk[m.start():seg_end] if seg_end >= 0 else blk[m.start():m.start() + 400]
        # ASL strings escape the leading backslash differently across
        # sources (decompiled "\_SB.PM01" vs siblings "\\_SB.PM01");
        # normalize both to canonical \_SB.PM01 form.
        ctrl = re.search(r'"(\\*_SB\.\w+)"', seg)
        pinm = re.search(r"\{\s*(0x[0-9A-Fa-f]+|\d+)\s*\}", blk[seg_end:seg_end + 80]) if seg_end >= 0 else None
        pin = int(pinm.group(1), 0) if pinm else None
        ctrl_norm = ("\\" + ctrl.group(1).lstrip("\\")) if ctrl else None
        out.append((ctrl_norm, pin, seg))
    return out


def dsm1_package(pm01_blk):
    seg = pm01_blk[pm01_blk.find("_DSM"):] if "_DSM" in pm01_blk else ""
    m = re.search(r"Package\s*\(\s*0x02\s*\)\s*\{([^}]*)\}", seg[:3000])
    if not m:
        return None
    vals = []
    for tok in m.group(1).split(","):
        tok = tok.strip()
        if not tok:
            continue
        vals.append({"Zero": 0, "One": 1}.get(tok, int(tok, 0) if re.fullmatch(r"0x[0-9A-Fa-f]+|\d+", tok) else None))
    return vals


def scan_bsp(corpus):
    """Live BSP INF scan. Returns (counts_by_repo, term_totals, pmicgpio_map, acpi0011_binds)."""
    repos = {"moorea": [".inf"], "lahaina": [".inf"], "kona": [".inf"],
             "renegade-woa-drivers": [".inf_"], "rennell": [".inf"], "warlock": [".inf"]}
    counts_by_repo, totals, pmicgpio, a0011 = {}, {}, {}, []
    for name, sufs in repos.items():
        d = corpus / name
        files = []
        if d.is_dir():
            for suf in sufs:
                files += list(d.rglob("*" + suf))
        files = sorted(set(p for p in files if ".git" not in p.parts))
        counts_by_repo[name] = len(files)
        for p in files:
            text = decode_inf(p.read_bytes())
            rel = str(p.relative_to(d))
            low = text.lower()
            for key, hit in (("resin", "resin" in low), ("kpdpwr", "kpdpwr" in low),
                             ("pon_word", bool(re.search(r"\bPON\b", text))),
                             ("power button", "power button" in low)):
                if hit:
                    totals[key] = totals.get(key, 0) + 1
            codes = set(re.findall(r"ACPI\\QCOM([0-9A-Fa-f]{4,8})", text)) | \
                set(re.findall(r"VEN_QCOM&DEV_([0-9A-Fa-f]{4,8})", text))
            for code in codes:
                if "pmicgpio" in p.name.lower():
                    pmicgpio.setdefault(code.upper(), []).append(rel)
            if "ACPI0011" in text:
                a0011.append(f"{name}/{rel}")
    # ACPI0011 bind outside BSPs: LiberNT genbtn.inf (generic buttons driver)
    g = corpus / "liberNT" / "drivers" / "acpi" / "genbtn" / "genbtn.inf"
    if g.exists() and "ACPI\\ACPI0011" in decode_inf(g.read_bytes()).replace(" ", ""):
        a0011.append("liberNT/drivers/acpi/genbtn/genbtn.inf")
    return counts_by_repo, totals, pmicgpio, a0011


def dt_parse():
    fails, res = [], {}
    pm6150 = strip_comments((QCOM / "pm6150.dtsi").read_text(errors="ignore"))
    a71 = strip_comments((QCOM / "sm7150-samsung-a71.dts").read_text(errors="ignore"))
    surya = strip_comments((QCOM / "sm7125-xiaomi-common.dtsi").read_text(errors="ignore"))
    for key, pat, cell in (("power", r"pm6150_pwrkey:\s*pwrkey\s*\{", 0),
                           ("volume_down", r"pm6150_resin:\s*resin\s*\{", 1)):
        m = re.search(pat, pm6150)
        blk = block_at(pm6150, pm6150.find("{", m.start()))[0] if m else ""
        irq = bool(re.search(rf"interrupts\s*=\s*<\s*0x0\s+0x8\s+{cell}\s+IRQ_TYPE_EDGE_BOTH\s*>", blk))
        res[key] = (irq, bool(re.search(r"(?<![\w-])gpios\s*=", blk)))
        if not irq:
            fails.append(f"{key} PON irq 0x8:{cell} not parsed in pm6150.dtsi")
        if res[key][1]:
            fails.append(f"{key} node unexpectedly has gpios")
    m = re.search(r"&pm6150_resin\s*\{", a71)
    blk = block_at(a71, a71.find("{", m.start()))[0] if m else ""
    if "KEY_VOLUMEDOWN" not in blk:
        fails.append("A71 &pm6150_resin KEY_VOLUMEDOWN absent")
    if not re.search(r"pm6150l_gpios\s+2\s+GPIO_ACTIVE_LOW", a71):
        fails.append("A71 vol-up PM6150L GPIO2 ACTIVE_LOW absent")
    # surya common: resin enabled vol-down, gpio-keys vol-up only (no power GPIO key)
    if "KEY_VOLUMEDOWN" not in surya or "&pm6150_resin" not in surya:
        fails.append("surya &pm6150_resin KEY_VOLUMEDOWN absent")
    gk = re.search(r"gpio_keys:\s*gpio-keys\s*\{", surya)
    gkblk = block_at(surya, surya.find("{", gk.start()))[0] if gk else ""
    if "KEY_VOLUMEUP" not in gkblk or "KEY_POWER" in gkblk:
        fails.append("surya gpio-keys is not vol-up-only (power must be PON-only in DT)")
    if not re.search(r"pm6150l_gpios\s+2\s+GPIO_ACTIVE_LOW", surya):
        fails.append("surya vol-up PM6150L GPIO2 absent")
    return res, fails


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", r.stdout + r.stderr)
    return tuple(int(x) for x in m.groups()) if m else None


def transplant(perfect_text, frag_code):
    """Replace BTNS _CRS method + _DSD name in perfect2 with fragment's. Returns merged text."""
    # Extract fragment Method (_CRS...) block and Name (_DSD...) block (with headers).
    def extract(pattern):
        m = re.search(pattern, frag_code)
        if not m:
            return None
        brace = frag_code.find("{", m.end())
        # Method blocks: find closing brace of method body; Name(_DSD...): package brace nesting handled by block_at on first '{' after '(' args... simpler: balanced from first '{'
        _, end = block_at(frag_code, brace)
        return frag_code[m.start():end + 1]

    crs_frag = extract(r"Method\s*\(\s*_CRS\b")
    dsd_frag = extract(r"Name\s*\(\s*_DSD\b")
    if not crs_frag or not dsd_frag:
        return None

    def replace_in_btns(text):
        m = re.search(r"\bDevice\s*\(\s*BTNS\s*\)", text)
        bstart = text.find("{", m.end())
        bbody, bend = block_at(text, bstart)
        body = bbody
        for pat, repl in ((r"Method\s*\(\s*_CRS\b[^)]*\)\s*\{", crs_frag),):
            mm = re.search(pat, body)
            if not mm:
                return None
            brace = body.find("{", mm.start())
            _, end = block_at(body, brace)
            # header is single-line in perfect2; replace from mm.start to end
            body = body[:mm.start()] + repl + body[end + 1:]
        mm = re.search(r"Name\s*\(\s*_DSD\b", body)
        if not mm:
            return None
        brace = body.find("{", mm.start())
        _, end = block_at(body, brace)
        body = body[:mm.start()] + dsd_frag + body[end + 1:]
        return text[:bstart + 1] + body + text[bend:]

    return replace_in_btns(perfect_text)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fragment", help="default <root>/acpi/extra-pon-win.dsl")
    ap.add_argument("--corpus", help="default <root>/tmp/phase-ponwin/corpus")
    ap.add_argument("--seed", action="store_true",
                    help="append invented-HID QCOM0PON device to temp fragment copy (must FAIL)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)
    root = ROOT
    frag_path = Path(args.fragment) if args.fragment else root / "acpi" / "extra-pon-win.dsl"
    corpus = Path(args.corpus) if args.corpus else root / "tmp" / "phase-ponwin" / "corpus"
    silicium = corpus / "Silicium-ACPI" / "Platforms"
    live = silicium.is_dir()
    print(f"INFO mode={'LIVE' if live else 'RECORDED'} corpus={corpus}")
    for p, what in ((PERFECT2, "perfect2 DSL"), (frag_path, "fragment"), (AUDIT, "audit"),
                    (QCOM / "pm6150.dtsi", "pm6150.dtsi"), (QCOM / "sm7125-xiaomi-common.dtsi", "surya common dtsi")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL"); return 1
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH"); print("RESULT FAIL"); return 1

    perfect = PERFECT2.read_text(errors="ignore")
    pcode = strip_comments(perfect)
    devs = {}
    for name in ("SPMI", "PMIC", "PM01", "PEP0", "PMAP", "BTNS"):
        devs[name] = device_block(pcode, name) or ""
    hids = {n: (re.search(r'_HID\s*,\s*"([^"]+)"', b) or [None, None])[1] for n, b in devs.items()}
    exp_hids = {"SPMI": "QCOM140C", "PMIC": "QCOM142E", "PM01": "QCOM1430",
                "PEP0": "QCOM1419", "PMAP": "QCOM142F", "BTNS": "ACPI0011"}
    emit("PASS" if hids == exp_hids else "FAIL", "perfect2-hids", f"perfect2 HIDs={hids}")
    pm01_ok = ("0x00000201" in devs["PM01"] and GPIO_UUID in devs["PM01"]
               and "0x0C400000" in devs["SPMI"])
    emit("PASS" if pm01_ok else "FAIL", "perfect2-pm01",
         "PM01 _CRS IRQ 0x201 + GPIO _DSM present, SPMI window 0x0C400000")
    emit("PASS" if dsm1_package(devs["PM01"]) == [0, 1] else "FAIL", "perfect2-dsm1",
         f"perfect2 PM01 _DSM1 ActiveBoth-high pins={dsm1_package(devs['PM01'])} (expected [0, 1])")
    pbtns = gpioints(devs["BTNS"])
    emit("PASS" if [p for _, p, _ in pbtns] == [2] else "FAIL", "perfect2-btns-baseline",
         f"perfect2 BTNS baseline pins={[p for _, p, _ in pbtns]} (vol-up pin 2 only)")

    # DT ground truth (A71 + surya identical key wiring)
    res, dtfails = dt_parse()
    for f in dtfails:
        emit("FAIL", "dt-pon", f)
    if not dtfails:
        emit("PASS", "dt-pon",
             f"pwrkey 0x8:0 gpios-absent={not res['power'][1]}, resin 0x8:1 gpios-absent={not res['volume_down'][1]}; "
             "A71+surya vol-up PM6150L GPIO2, surya gpio-keys vol-up-only")

    # Corpus: BSP INFs + Silicium DSDTs (live) or recorded table
    if live:
        by_repo, totals, pmicgpio, a0011 = scan_bsp(corpus)
        total_inf = sum(by_repo.values())
        emit("PASS" if by_repo == RECORDED["bsp_inf_counts"] else "FAIL", "bsp-inf-counts",
             f"BSP INF counts={by_repo} total={total_inf} (recorded total 548)")
        emit("PASS" if totals == {} else "FAIL", "bsp-pon-zero",
             f"PON terms (resin/kpdpwr/word-PON/power-button) in BSP INFs={totals} (must be 0)")
        emit("PASS" if pmicgpio == RECORDED["pmicgpio_binds"] else "FAIL", "pmicgpio-binds",
             f"qcpmicgpio binds={pmicgpio}")
        bind_inventory = set(pmicgpio.keys()) | {"ACPI0011"}
        emit("PASS" if any("genbtn.inf" in a for a in a0011) else "FAIL", "acpi0011-bind",
             f"ACPI0011 binds in found corpus={a0011} (LiberNT genbtn.inf; BSP INFs bind it 0x)")

        dsds = sorted(silicium.rglob("DSDT.dsl"))
        pon_tot = {"PON_word": 0, "resin": 0, "kpdpwr": 0}
        btns_n = 0
        sister_fails = []
        surya_pins = a52q_pins = None
        for p in dsds:
            plat = "/".join(p.relative_to(silicium).parts[:2])
            code = strip_comments(p.read_text(errors="ignore"))
            pon_tot["PON_word"] += len(re.findall(r"\bPON\b", code))
            pon_tot["resin"] += code.lower().count("resin")
            pon_tot["kpdpwr"] += code.lower().count("kpdpwr")
            btns = device_block(code, "BTNS")
            pm01 = device_block(code, "PM01")
            if btns and pm01:
                btns_n += 1
                pins = gpioints(btns)
                pinvals = [x[1] for x in pins]
                ctrls = [x[0] for x in pins]
                d1 = dsm1_package(pm01)
                if not (len(pinvals) >= 3 and ctrls[0] == "\\_SB.PM01" and ctrls[2] == "\\_SB.PM01"
                        and "ExclusiveAndWake" in pins[0][2]
                        and d1 == [pinvals[0], pinvals[2]]):
                    sister_fails.append(f"{plat}: pins={pinvals} ctrls={ctrls} dsm1={d1}")
                if plat == "Xiaomi/surya":
                    surya_pins = pinvals
                if plat == "Samsung/a52q":
                    a52q_pins = pinvals
        emit("PASS" if len(dsds) == RECORDED["silicium_dsdt_count"] else "FAIL", "silicium-count",
             f"Silicium DSDTs={len(dsds)} (recorded 27)")
        emit("PASS" if all(v == 0 for v in pon_tot.values()) else "FAIL", "silicium-pon-zero",
             f"Silicium PON/resin/kpdpwr totals={pon_tot} (must be 0)")
        emit("PASS" if btns_n == RECORDED["silicium_btns_count"] and not sister_fails else "FAIL",
             "sister-btns-pattern",
             f"full BTNS+PM01 DSDTs={btns_n}/15 pattern-fails={sister_fails} "
             f"(power=_CRS[0] PM01 ExclusiveAndWake, _DSM1={{pin0,pin2}} always)")
        emit("PASS" if surya_pins == [0, 0x0209, 1] and a52q_pins == [0, 0x020F, 1] else "FAIL",
             "surya-a52q-power", f"surya BTNS pins={surya_pins}, a52q pins={a52q_pins} "
             "(power=pin0 PM01 both; vol- =pin1 both)")

        fold = corpus / "fold3-buttons.asl"
        fold_ok = fold.exists() and "Interrupt 0 (KPDPWR)" in fold.read_text(errors="ignore") \
            and "Interrupt 2 (RESIN)" in fold.read_text(errors="ignore")
        emit("PASS" if fold_ok else "FAIL", "fold3-annotation",
             "Fold3 buttons.asl annotates Interrupt0=KPDPWR / Interrupt2=RESIN (PM01 pins 7/6, 8350 family)")
    else:
        emit("WARN", "corpus-fallback",
             f"corpus absent ({corpus}); using recorded audit counts (BSP INFs={RECORDED['bsp_inf_total']}, "
             f"Silicium DSDTs={RECORDED['silicium_dsdt_count']}, BTNS-full={RECORDED['silicium_btns_count']})")
        bind_inventory = set(RECORDED["pmicgpio_binds"].keys()) | {"ACPI0011"}

    # Fragment shape (positive construct) + HID bind
    frag_text = frag_path.read_text(errors="ignore")
    if args.seed:
        frag_text += '\nDevice (PON0) { Name (_HID, "QCOM0PON") }\n// SEED invented HID\n'
        print("INFO SEED: invented HID QCOM0PON appended to temp fragment copy")
    fcode = strip_comments(frag_text)
    frag_hids = re.findall(r'_HID\s*,\s*"([^"]+)"', fcode)
    scopes = re.findall(r"Scope\s*\(\s*\\_SB\.(\w+)\s*\)", fcode)
    bind_ok = all(h in bind_inventory or h.upper().replace("QCOM", "", 1) in bind_inventory
                  or h == "ACPI0011" for h in frag_hids)
    emit("PASS" if bind_ok else "FAIL", "frag-hid-bind",
         f"fragment-defined HIDs={frag_hids}; BTNS HID ACPI0011 (inherited, not redefined) "
         f"binds in found INF corpus={'ACPI0011' in bind_inventory} (LiberNT genbtn.inf + in-box HidInterrupt.sys)")
    emit("PASS" if scopes == ["BTNS"] and not re.search(r"\bDevice\s*\(", fcode) else "FAIL",
         "frag-scope", f"fragment Scope targets={scopes}, Device definitions={len(re.findall(r'.Device..', fcode))} "
         "(expected exactly Scope(\\_SB.BTNS), no new Device; seed adds Device -> FAIL) "
         if not args.seed else f"seed scopes={scopes} (must FAIL scope assert)")
    fbtns = gpioints(fcode)
    fpins = [p for _, p, _ in fbtns]
    fctrls = [c for c, _, _ in fbtns]
    emit("PASS" if fpins == [0, 2, 1] and all(c == "\\_SB.PM01" for c in fctrls) else "FAIL",
         "frag-pins", f"fragment BTNS GpioInt pins={fpins} controllers={fctrls} (expected [0,2,1] on PM01; "
         "0=power/KPDPWR->DT 0x8:0, 1=vol-/RESIN->DT 0x8:1, 2=vol-up kept)")
    dsd_ctrls = re.findall(r"Package\s*\(\s*0x05\s*\)\s*\{\s*One,\s*(Zero|One|0x02|\d+),", fcode)
    emit("PASS" if dsd_ctrls == ["Zero", "One", "0x02"] else "FAIL", "frag-dsd-indexes",
         f"fragment _DSD control interrupt indexes={dsd_ctrls} (expected [0, 1, 2] power/vol+/vol-)")

    # Audit counts table present (both modes)
    audit_txt = AUDIT.read_text(errors="ignore")
    audit_ok = all(s in audit_txt for s in ("548", "d95abf4", "surya", "QCOM1430", "0x0209"))
    emit("PASS" if audit_ok else "FAIL", "audit-table",
         "PON-WIN-AUDIT.md contains corpus counts (548 INFs, Silicium @d95abf4, surya/a52q rows)")

    # Temp merge compile: perfect2 BTNS _CRS/_DSD replaced by fragment's
    scratch = root / "tmp" / "phase-ponwin"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        merged = transplant(perfect, fcode if not args.seed else strip_comments(frag_text))
        if merged is None:
            emit("FAIL", "merge-transplant", "could not transplant fragment _CRS/_DSD into perfect2 BTNS")
        else:
            mpath = td / "merged.dsl"
            mpath.write_text(merged)
            base_c = iasl_counts(iasl, PERFECT2, td / "base")
            m_c = iasl_counts(iasl, mpath, td / "merged")
            print(f"INFO iasl base(perfect2)={base_c} merged={m_c}")
            emit("PASS" if m_c and m_c[0] == 0 else "FAIL", "iasl-merged",
                 f"merged errors={m_c[0] if m_c else '?'} warnings={m_c[1] if m_c else '?'} (must be 0 errors)")
            mcode = strip_comments(merged)
            mpm01 = device_block(mcode, "PM01") or ""
            mbtns = device_block(mcode, "BTNS") or ""
            dups_pm = {k: len(re.findall(p, mpm01)) for k, p in
                       (("_DSM", r"Method\s*\(\s*_DSM"), ("_CRS", r"Method\s*\(\s*_CRS"),
                        ("_HID", r"Name\s*\(\s*_HID"))}
            dups_bt = {k: len(re.findall(p, mbtns)) for k, p in
                       (("_CRS", r"Method\s*\(\s*_CRS"), ("_DSD", r"Name\s*\(\s*_DSD"))}
            mpins = [p for _, p, _ in gpioints(mbtns)]
            ok = dups_pm == {"_DSM": 1, "_CRS": 1, "_HID": 1} and dups_bt == {"_CRS": 1, "_DSD": 1} and mpins == [0, 2, 1]
            emit("PASS" if ok else "FAIL", "merge-duplicates",
                 f"PM01 dups={dups_pm} BTNS dups={dups_bt} merged BTNS pins={mpins} (each exactly 1, pins [0,2,1])")
    finally:
        if args.keep_tmp:
            print(f"INFO kept temp dir: {td}")
        else:
            shutil.rmtree(td, ignore_errors=True)

    total = sum(counts.values())
    print(f"SUMMARY mode={'LIVE' if live else 'RECORDED'} pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
    result = "FAIL" if counts["FAIL"] else "PASS"
    print(f"RESULT {result}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
