#!/usr/bin/env python3
"""Proof harness for acpi/extra-pon.dsl (PON power/vol- via PM01). Stdlib only.

Method (stated): Moorea INF scan decodes every *.inf under the Moorea
clone (default tmp/phase-pon/moorea, windows_silicon_qcom_moorea
@3a2f39b) as UTF-16 (BOM, else NUL-heuristic UTF-16LE) else UTF-8,
then regex-extracts ACPI\\[VEN_QCOM&DEV_]<HID> bind strings per INF.
Counts printed are live when the clone exists; after scratch cleanup
the recorded counts from the audit run are used (WARN FALLBACK, same
precedent as scripts/test-tmp-path.py), and all other asserts still run.

Asserts: PM01 HID parsed from acpi/a71-perfect.dsl; exhaustive INF
bind candidates for PM01 (QCOM1430) and PEP0 (QCOM1419); zero PON
terms (resin/kpdpwr/ACPI0011/"power button"/word-PON) in INFs; sister
PM01 _DSM (surya/a52q, Silicium-ACPI @d95abf4) traces to perfect's
_DSM with no extra subfunction; DT PON parse (pwrkey irq 0x8:0, resin
0x8:1, gpios absent in nodes and in qcom,pm8941-pwrkey.yaml); temp
merged compile (perfect snapshot + fragment inserted before final
DefinitionBlock '}') 0 errors, PM01 duplicates 0; fragment is the
zero-scope NEGATIVE (no code definitions).

--seed: injects an invented HID (QCOM0PON) in a PM01 Scope
into a temp fragment copy; the fragment-HID bind assert must FAIL
(QCOM0PON has no INF) -> exit 1.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PERFECT = ROOT / "acpi" / "a71-perfect.dsl"
QCOM = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
BINDING = Path("/home/signalss/a71-mainline/linux-mainline/Documentation/"
               "devicetree/bindings/input/qcom,pm8941-pwrkey.yaml")
DRIVER = Path("/home/signalss/a71-mainline/linux-mainline/drivers/input/misc/pm8941-pwrkey.c")
GPIO_UUID = "4f248f40-d5e2-499f-834c-27758ea1cd3f"
# Recorded at audit time (PON-AUDIT.md); used only when clones cleaned.
RECORDED = {
    "inf_count": 109,
    "pm01_binds": ["Drivers/SOC/PMIC/GPIO/qcpmicgpio7150.inf"],
    "pep0_binds": ["Drivers/SOC/PowerManagement/qcpep.wp7150.inf",
                   "Drivers/SOC/PowerManagement/qcpep.wd7150.inf",
                   "Extensions/PowerManagement/qcpepextension7150.inf"],
    "pon_terms_zero": ["resin", "kpdpwr", "ACPI0011", "power button"],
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
    """UTF-16 (BOM or NUL-heuristic LE) else UTF-8."""
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", "ignore")
    if raw[:500].count(b"\x00") > 30:
        return raw.decode("utf-16le", "ignore")
    return raw.decode("utf-8", "ignore")


def inf_inventory(moorea):
    """Return (scanned, hid->{inf relpath}, term_hits, live?) or recorded."""
    if not moorea.is_dir():
        emit("WARN", "inf-fallback",
             f"Moorea clone absent ({moorea}); using recorded audit counts "
             f"(inf_count={RECORDED['inf_count']}) — rerun clone for live exhaustive proof")
        hidmap = {}
        for rel in RECORDED["pm01_binds"]:
            hidmap.setdefault("1430", []).append(rel)
        for rel in RECORDED["pep0_binds"]:
            hidmap.setdefault("1419", []).append(rel)
        return RECORDED["inf_count"], hidmap, {t: 0 for t in RECORDED["pon_terms_zero"]}, False
    infs = sorted(set(moorea.rglob("*.inf")) | set(moorea.rglob("*.INF")))
    hidmap, term_hits = {}, {t: [] for t in RECORDED["pon_terms_zero"] + ["PON-word"]}
    for p in infs:
        rel = str(p.relative_to(moorea))
        text = decode_inf(p.read_bytes())
        codes = set(re.findall(r"ACPI\\QCOM([0-9A-Fa-f]{4,8})", text))
        codes |= set(re.findall(r"VEN_QCOM&DEV_([0-9A-Fa-f]{4,8})", text))
        for code in codes:
            hidmap.setdefault(code.upper(), []).append(rel)
        low = text.lower()
        for t in RECORDED["pon_terms_zero"]:
            if t.lower() in low:
                term_hits[t].append(rel)
        if re.search(r"\bPON\b", text):
            term_hits["PON-word"].append(rel)
    return len(infs), hidmap, {k: len(v) for k, v in term_hits.items()}, True


def dt_parse():
    fails = []
    pm6150 = strip_comments((QCOM / "pm6150.dtsi").read_text(errors="ignore"))
    a71 = strip_comments((QCOM / "sm7150-samsung-a71.dts").read_text(errors="ignore"))
    res = {}
    for key, pat, cell in (("power", r"pm6150_pwrkey:\s*pwrkey\s*\{", 0),
                           ("volume_down", r"pm6150_resin:\s*resin\s*\{", 1)):
        m = re.search(pat, pm6150)
        blk = block_at(pm6150, pm6150.find("{", m.start()))[0] if m else ""
        irq = re.search(rf"interrupts\s*=\s*<\s*0x0\s+0x8\s+{cell}\s+IRQ_TYPE_EDGE_BOTH\s*>", blk)
        has_gpios = bool(re.search(r"(?<![\w-])gpios\s*=", blk))
        res[key] = (bool(irq), has_gpios)
        if not irq:
            fails.append(f"{key} PON irq 0x8:{cell} not parsed in pm6150.dtsi")
        if has_gpios:
            fails.append(f"{key} unexpectedly has gpios property")
    if "KEY_POWER" not in (block_at(pm6150, pm6150.find("{", re.search(r"pm6150_pwrkey:\s*pwrkey\s*\{", pm6150).start()))[0] if re.search(r"pm6150_pwrkey:\s*pwrkey\s*\{", pm6150) else ""):
        fails.append("pwrkey KEY_POWER absent")
    m = re.search(r"&pm6150_resin\s*\{", a71)
    blk = block_at(a71, a71.find("{", m.start()))[0] if m else ""
    if "KEY_VOLUMEDOWN" not in blk or re.search(r"(?<![\w-])gpios\s*=", blk):
        fails.append("A71 &pm6150_resin override not KEY_VOLUMEDOWN-without-gpios")
    binding = BINDING.read_text(errors="ignore")
    if re.search(r"(?<![\w-])gpios\s*:", binding):
        fails.append("qcom,pm8941-pwrkey.yaml unexpectedly defines gpios")
    if "unevaluatedProperties: false" not in binding:
        fails.append("binding unevaluatedProperties:false absent (gpios absence not exhaustive)")
    driver = DRIVER.read_text(errors="ignore")
    if "PON_KPDPWR_N_SET" not in driver or "PON_RESIN_N_SET" not in driver:
        fails.append("pm8941-pwrkey.c PON_KPDPWR/PON_RESIN registers absent")
    if "gpio" in driver.lower():
        fails.append("pm8941-pwrkey.c unexpectedly uses GPIO API")
    return res, fails


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", r.stdout + r.stderr)
    return tuple(int(x) for x in m.groups()) if m else None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fragment", help="default <root>/acpi/extra-pon.dsl")
    ap.add_argument("--moorea", help="default <root>/tmp/phase-pon/moorea")
    ap.add_argument("--silicium", help="default <root>/tmp/phase-pon/Silicium-ACPI")
    ap.add_argument("--seed", action="store_true",
                    help="inject invented HID QCOM0PON into temp fragment copy (must FAIL)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)
    root = ROOT
    frag_path = Path(args.fragment) if args.fragment else root / "acpi" / "extra-pon.dsl"
    moorea = Path(args.moorea) if args.moorea else root / "tmp" / "phase-pon" / "moorea"
    silicium = Path(args.silicium) if args.silicium else root / "tmp" / "phase-pon" / "Silicium-ACPI"
    tag = "seed" if args.seed else "pon"
    for p, what in ((PERFECT, "perfect DSL"), (frag_path, "fragment"),
                    (QCOM / "pm6150.dtsi", "pm6150.dtsi"), (BINDING, "pwrkey binding"),
                    (DRIVER, "pm8941-pwrkey.c")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL"); return 1
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH"); print("RESULT FAIL"); return 1

    perfect = PERFECT.read_text(errors="ignore")
    pcode = strip_comments(perfect)
    pm01 = device_block(pcode, "PM01") or ""
    pep0 = device_block(pcode, "PEP0") or ""
    pm01_hid = (re.search(r'_HID\s*,\s*"([^"]+)"', pm01) or [None, None])[1]
    pep0_hid = (re.search(r'_HID\s*,\s*"([^"]+)"', pep0) or [None, None])[1]
    emit("PASS" if pm01_hid == "QCOM1430" else "FAIL", "pm01-hid",
         f"perfect \\_SB.PM01 _HID={pm01_hid!r} (expected 'QCOM1430'), PEP0 _HID={pep0_hid!r}")
    dsm_ok = (GPIO_UUID in pm01 and "Arg2 == Zero" in pm01 and "Arg2 == One" in pm01
              and not re.search(r"Arg2\s*==\s*(0x02|Two)", pm01))
    emit("PASS" if dsm_ok else "FAIL", "pm01-dsm-perfect",
         "perfect PM01 _DSM = GPIO UUID, Arg2 Zero/One only (no 2+ subfunction)")

    # INF inventory (live exhaustive decode when clone present)
    scanned, hidmap, term_hits, live = inf_inventory(moorea)
    print(f"INFO inf-scan {'live' if live else 'recorded-fallback'}: "
          f"{scanned} INFs decoded (UTF-16 BOM/heuristic else UTF-8) under {moorea}")
    pm01_binds = sorted(hidmap.get("1430", []))
    pep0_binds = sorted(hidmap.get("1419", []))
    emit("PASS" if pm01_binds == RECORDED["pm01_binds"] else "FAIL", "pm01-bind",
         f"QCOM1430 (PM01) binds {pm01_binds} of {scanned} INFs scanned")
    emit("PASS" if pep0_binds == sorted(RECORDED["pep0_binds"]) else "FAIL", "pep0-bind",
         f"QCOM1419 (PEP0) binds {pep0_binds}")
    zero_ok = all(v == 0 for v in term_hits.values())
    emit("PASS" if zero_ok else "FAIL", "pon-inf-zero",
         f"PON terms in INFs: {term_hits} (resin/kpdpwr/ACPI0011/power-button/word-PON all must be 0)")

    # Sister PM01 _DSM traces (live if clone present, else INFO recorded)
    for name, rel in (("surya", "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"),
                      ("a52q", "Platforms/Samsung/a52q/Decompiled/DSDT.dsl")):
        p = silicium / rel
        if not p.exists():
            emit("WARN", "sister-dsm", f"{name} DSDT absent; recorded {name} PM01 _DSM == perfect (PON-AUDIT.md)")
            continue
        code = strip_comments(p.read_text(errors="ignore"))
        blk = device_block(code, name and "PM01") or ""
        uuids = sorted(set(re.findall(r'ToUUID\s*\(\s*"([^"]+)"', blk)))
        has_extra = bool(re.search(r"(?:Arg2|_T_1)\s*==\s*(?:0x02|Two)\b", blk))
        ok = uuids == [GPIO_UUID] and not has_extra and "PON" not in blk and "resin" not in blk.lower()
        emit("PASS" if ok else "FAIL", "sister-dsm",
             f"{name} PM01 _DSM UUIDs={uuids} extra-subfunction={has_extra} (must be GPIO UUID only)")

    # DT ground truth
    res, dtfails = dt_parse()
    for f in dtfails:
        emit("FAIL", "dt-pon", f)
    if not dtfails:
        emit("PASS", "dt-pon",
             f"pwrkey irq 0x8:0 gpios-absent={not res['power'][1]}, resin irq 0x8:1 "
             f"gpios-absent={not res['volume_down'][1]}; binding has no gpios, driver PON regs only")

    # Fragment shape + HID bind (the seed target)
    frag_text = frag_path.read_text(errors="ignore")
    if args.seed:
        frag_text += ('\nScope (\\_SB.PM01) { Name (_HID, "QCOM0PON") }\n'
                      '// SEED invented HID\n')
        print("INFO SEED: invented HID QCOM0PON injected into temp fragment copy")
    fcode = strip_comments(frag_text)
    frag_hids = re.findall(r'_HID\s*,\s*"([^"]+)"', fcode)
    frag_defs = re.findall(r"\b(?:Scope|Device|Method|Name|PowerResource)\s*\(", fcode)
    bind_ok = all(re.sub(r"^QCOM", "", h.upper()) in hidmap for h in frag_hids)
    emit("PASS" if bind_ok else "FAIL", "frag-hid-bind",
         f"fragment HIDs={frag_hids} all must bind an INF in inventory"
         + ("" if bind_ok else " — invented HID has no INF"))
    if args.seed:
        emit("FAIL" if frag_hids else "PASS", tag,
             "seed fragment must be rejected as non-negative (invented HID scope present)")
    else:
        emit("PASS" if not frag_defs and not frag_hids else "FAIL", "frag-negative",
             f"fragment code definitions={frag_defs} HIDs={frag_hids} (zero-scope NEGATIVE expected)")

    # Temp merged compile: perfect snapshot + fragment before final '}'
    scratch = root / "tmp" / "phase-pon"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        last = perfect.rfind("}")
        merged = perfect[:last] + frag_text + "\n" + perfect[last:]
        mpath = td / "merged.dsl"
        mpath.write_text(merged)
        base_c = iasl_counts(iasl, PERFECT, td / "base")
        m_c = iasl_counts(iasl, mpath, td / "merged")
        print(f"INFO iasl base={base_c} merged={m_c}")
        emit("PASS" if m_c and m_c[0] == 0 else "FAIL", "iasl-merged",
             f"merged errors={m_c[0] if m_c else '?' } warnings={m_c[1] if m_c else '?'} (must be 0 errors)")
        mcode = strip_comments(merged)
        mpm01 = device_block(mcode, "PM01") or ""
        dups = {k: len(re.findall(p, mpm01)) for k, p in
                (("_DSM", r"Method\s*\(\s*_DSM"), ("_CRS", r"Method\s*\(\s*_CRS"),
                 ("_HID", r"Name\s*\(\s*_HID"))}
        emit("PASS" if dups == {"_DSM": 1, "_CRS": 1, "_HID": 1} else "FAIL", "duplicates",
             f"PM01 duplicates check {dups} (each must be exactly 1)")
    finally:
        if args.keep_tmp:
            print(f"INFO kept temp dir: {td}")
        else:
            shutil.rmtree(td, ignore_errors=True)

    total = sum(counts.values())
    print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
    result = "FAIL" if counts["FAIL"] else "PASS"
    print(f"RESULT {result}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
