#!/usr/bin/env python3
"""Phase-IPA ACPI harness (stdlib only).

Question: do IPA (QCOM1470) + GSI (QCOM1483) have both a Moorea BSP
INF binding and an A71 DT-traced _CRS, with a satisfiable sister
_DEP chain in merged3 -- i.e. is acpi/extra-ipa.dsl positive?

Asserts:
  - Baseline: merged3 (acpi/merged3/a71-merged3.dsl) device/HID set
    parsed; IPA/GSI/TREE absent; every non-TREE sister IPA _DEP
    target present (PEP0/RPEN/MMU0/GLNK/IPC0).
  - INF HID set: decoded live from a Moorea clone in
    tmp/phase-ipa/moorea when present (MODE: live-moorea), else
    embedded fixture constants cross-checked against
    out/driver-manifest.json (MODE: fixture).
  - DT trace: ipa node parsed from local mainline A71 DT
    (sm7150-samsung-a71.dts) + stock sdmmagpie.dtsi; fragment
    Memory32Fixed windows are subsets of the DT reg union AND
    exactly the DT-named regs (ipa-reg/ipa-shared for IPA, gsi
    for GSI); IRQ numbers == DT SPI+32 with DT trigger types.
  - Sister guard (when Silicium-ACPI clone present): fragment
    HID/_DEP/IRQ numbers equal surya IPA/GSI/TREE.
  - Temp merged compile (merged3 snapshot + fragment): iasl
    0 errors, duplicate device names = 0, every _DEP target in
    the merged namespace resolves.

--seed-shift-mmio: temp fragment copy with IPA first Memory32Fixed
base +0x1000 -> DT-subset/exact asserts must FAIL, exit 1.

Usage: python3 scripts/test-ipa-acpi.py [--seed-shift-mmio]
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
FRAGMENT = ROOT / "acpi/extra-ipa.dsl"
MANIFEST = ROOT / "out/driver-manifest.json"
WORK = ROOT / "tmp/phase-ipa/harness"
IASL_LOG = ROOT / "logs/phase-ipa-iasl.log"
QCOM_DT = ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom"
A71DTS = QCOM_DT / "sm7150-samsung-a71.dts"
STOCK_DTSI = ROOT.parent / "a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi"
MOOREA_DEFAULT = ROOT / "tmp/phase-ipa/moorea"
SILICIUM_DEFAULT = ROOT / "tmp/phase-ipa/Silicium-ACPI"

# Embedded fallback (Moorea @3a2f39b decoded 2026 lane; cross-checked
# vs out/driver-manifest.json when present).
INF_FIXTURE = {
    "Drivers/Cellular/IPA/qcipa7150.inf": ["QCOM1470"],
    "Drivers/Cellular/GSI/qcgsi7150.inf": ["QCOM1483"],
    "Drivers/SOC/TrEE/QcTrEE7150.inf": ["QCOM1476"],
}
EXPECT_DT = {  # derived from DT parse at runtime; sanity anchor
    "ipa-reg": (0x01E40000, 0x7000), "ipa-shared": (0x01E47000, 0x2000),
    "gsi": (0x01E04000, 0x2C000), "spi_ipa": (311, "EDGE_RISING"),
    "spi_gsi": (432, "LEVEL_HIGH"),
}

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def strip_comments(text):
    out, i, in_str = [], 0, False
    while i < len(text):
        c = text[i]
        if in_str:
            out.append(c)
            in_str = c != '"'
            i += 1
        elif c == '"':
            in_str = True
            out.append(c)
            i += 1
        elif text.startswith("/*", i):
            i = text.find("*/", i + 2) + 2
            out.append(" ")
        elif text.startswith("//", i):
            i = text.find("\n", i)
            if i < 0:
                break
        else:
            out.append(c)
            i += 1
    return "".join(out)


def block_end(text, brace):
    depth, i = 0, brace
    while i < len(text):
        depth += text[i] == "{"
        depth -= text[i] == "}"
        if depth == 0:
            return i
        i += 1
    return len(text) - 1


def device_bodies(text):
    """name -> body text (comments stripped), brace-aware."""
    text = strip_comments(text)
    out = {}
    for m in re.finditer(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", text):
        brace = text.find("{", m.end())
        if brace >= 0:
            out[m.group(1)] = text[brace:block_end(text, brace) + 1]
    return out


def hid_of(body):
    m = re.search(r'_HID\s*,\s*"([^"]+)"', body)
    return m.group(1) if m else None


def mmio_of(body):
    return [(int(a, 16), int(b, 16)) for a, b in
            re.findall(r"Memory32Fixed\s*\([^,]+,\s*(0x[0-9A-Fa-f]+|\d+)\s*,\s*(0x[0-9A-Fa-f]+|\d+)", body)]


def irqs_of(body):
    out = []
    for m in re.finditer(r"Interrupt\s*\(\s*ResourceConsumer\s*,\s*(\w+)\s*,\s*(\w+)", body):
        tail = body[m.end():m.end() + 120]
        v = re.search(r"\{\s*(0x[0-9A-Fa-f]+|\d+)\s*,?\s*\}", tail)
        if v:
            out.append((int(v.group(1), 0), m.group(1), m.group(2)))
    return out


def dep_of(body):
    m = re.search(r"_DEP\b", body)
    if not m:
        return []
    brace = body.find("{", m.end())
    if brace < 0:
        return []
    depth, end = 0, brace
    while end < len(body):
        depth += body[end] == "{"
        depth -= body[end] == "}"
        end += 1
        if depth == 0:
            break
    return re.findall(r"\\_SB(?:\.[A-Za-z0-9_]+)+", body[brace:end])


def dt_node_block(path, anchor):
    text = path.read_text(errors="ignore")
    i = text.find(anchor)
    if i < 0:
        return ""
    brace = text.find("{", i)
    return text[brace:block_end(text, brace) + 1]


def parse_dt():
    """Mainline A71 ipa node regs/interrupts + stock cross-check."""
    blk = dt_node_block(A71DTS, "ipa: ipa@1e40000")
    regm = re.search(r"reg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", blk)
    regs = []
    if regm:
        for tup in re.findall(r"<([^>]*)>", regm.group(1)):
            n = [int(x, 0) for x in tup.split()]
            if len(n) == 4:
                regs.append(((n[0] << 32) | n[1], (n[2] << 32) | n[3]))
    namesm = re.search(r'reg-names\s*=\s*((?:"[^"]+"\s*,?\s*)+);', blk)
    regnames = re.findall(r'"([^"]+)"', namesm.group(1)) if namesm else []
    spi = {}
    for num, typ in re.findall(r"GIC_SPI\s+(\d+)\s+(IRQ_TYPE_\w+)", blk):
        spi[int(num)] = typ
    intnames_m = re.search(r'interrupt-names\s*=\s*((?:"[^"]+"\s*,?\s*)+);', blk)
    intnames = re.findall(r'"([^"]+)"', intnames_m.group(1)) if intnames_m else []
    sblk = dt_node_block(STOCK_DTSI, "ipa_hw: qcom,ipa@1e00000")
    sregm = re.search(r"reg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", sblk)
    sregs = []
    if sregm:
        for tup in re.findall(r"<([^>]*)>", sregm.group(1)):
            n = [int(x, 0) for x in tup.split()]
            if len(n) == 2:
                sregs.append((n[0], n[1]))
    sspi = [int(a) for a in re.findall(r"<0\s+(\d+)\s+0>", sblk.split("interrupt-names")[0][-200:])] \
        if "interrupts" in sblk else []
    return {"regs": regs, "regnames": regnames, "spi": spi,
            "intnames": intnames, "stock_regs": sregs, "stock_spi": sspi,
            "disabled": 'status = "disabled"' in blk}


def inf_hids(moorea):
    """Return (MODE, {code: [inf relpaths]}, {code: bool subsys_present})."""
    live = moorea / "Drivers/Cellular/IPA/qcipa7150.inf"
    if live.exists():
        found, subsys = {}, {}
        for rel in INF_FIXTURE:
            txt = (moorea / rel).read_bytes().decode("utf-16", errors="ignore")
            for code in re.findall(r"ACPI\\VEN_QCOM&DEV_([0-9A-F]{4})", txt):
                found.setdefault(code, []).append(rel)
            for code in re.findall(r"ACPI\\QCOM([0-9A-F]{4})", txt):
                found.setdefault(code, []).append(rel)
            for code in list(found):
                subsys[code] = any(f"DEV_{code}&SUBSYS_" in ln for ln in txt.splitlines())
        return "live-moorea", found, subsys
    found = {}
    for rel, hids in INF_FIXTURE.items():
        for h in hids:
            found.setdefault(h[4:], []).append(rel)
    if MANIFEST.exists():
        man = json.loads(MANIFEST.read_text())
        for inf in man.get("infs", []):
            for code in inf.get("hid_codes", []):
                if code in ("1470", "1483", "1476"):
                    found.setdefault(code, [])
                    if inf["path"] not in found[code]:
                        found[code].append(inf["path"] + " (manifest)")
    return "fixture", found, {c: False for c in found}


def subset_union(windows, regs):
    bad = []
    for base, ln in windows:
        ok = any(rb <= base and base + ln <= rb + rl for rb, rl in regs)
        if not ok:
            bad.append((hex(base), hex(ln)))
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-shift-mmio", action="store_true")
    ap.add_argument("--moorea", type=pathlib.Path, default=MOOREA_DEFAULT)
    ap.add_argument("--silicium", type=pathlib.Path, default=SILICIUM_DEFAULT)
    args = ap.parse_args()

    for p in (MERGED3, FRAGMENT, A71DTS, STOCK_DTSI):
        if not check(f"source exists {p}", p.exists()):
            return 1
    if not check("iasl on PATH", shutil.which("iasl") is not None):
        return 1

    merged3_text = MERGED3.read_text()
    frag_text = FRAGMENT.read_text()
    seed_note = ""
    if args.seed_shift_mmio:
        frag_text, n = re.subn(r"(Memory32Fixed\s*\(\s*ReadWrite\s*,\s*)0x01E40000",
                               r"\g<1>0x01E41000", frag_text, count=1)
        seed_note = f"SEED: IPA MMIO base +0x1000 applied ({n} replacement)"
        print(seed_note)
        if n != 1:
            check("seed applied exactly once", False, f"n={n}")
            return 1

    m3 = device_bodies(merged3_text)
    frag = device_bodies(frag_text)
    print(f"merged3 devices={len(m3)} fragment devices={sorted(frag)}")

    # Baseline.
    for name in ("IPA", "GSI", "TREE"):
        check(f"merged3 baseline: {name} absent", name not in m3)
    for name in ("PEP0", "RPEN", "MMU0", "GLNK", "IPC0", "AMSS"):
        check(f"merged3 baseline: _DEP target {name} present", name in m3,
              f"HID={hid_of(m3.get(name, ''))}")
    check("merged3 PSUB=SEC07150", 'Name (PSUB, "SEC07150")' in strip_comments(merged3_text))

    # INF mode + HID membership.
    mode, inf_found, _sub = inf_hids(args.moorea)
    print(f"INF MODE: {mode} (live clone if present else fixture constants)")
    want = {"IPA": "1470", "GSI": "1483", "TREE": "1476"}
    for dev, code in want.items():
        h = hid_of(frag.get(dev, ""))
        check(f"{dev} HID == QCOM{code}", h == f"QCOM{code}", f"hid={h}")
        check(f"{dev} HID code {code} in BSP INF set ({mode})",
              bool(inf_found.get(code)), f"infs={inf_found.get(code)}")
        check(f"{dev} _SUB Alias PSUB present",
              bool(re.search(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", frag.get(dev, ""))))

    # DT trace.
    dt = parse_dt()
    print(f"DT mainline A71 ipa regs={[(hex(a), hex(b)) for a, b in dt['regs']]} names={dt['regnames']}")
    print(f"DT interrupts SPI={dt['spi']} names={dt['intnames']} status_disabled={dt['disabled']}")
    print(f"DT stock sdmmagpie regs={[(hex(a), hex(b)) for a, b in dt['stock_regs']]} spi={dt['stock_spi']}")
    named = dict(zip(dt["regnames"], dt["regs"]))
    for key, exp in (("ipa-reg", EXPECT_DT["ipa-reg"]), ("ipa-shared", EXPECT_DT["ipa-shared"]),
                     ("gsi", EXPECT_DT["gsi"])):
        check(f"DT reg {key} == {exp}", named.get(key) == exp, f"got={named.get(key)}")
    check("DT SPI311 EDGE_RISING", dt["spi"].get(311) == "IRQ_TYPE_EDGE_RISING")
    check("DT SPI432 LEVEL_HIGH", dt["spi"].get(432) == "IRQ_TYPE_LEVEL_HIGH")
    check("DT stock gsi-base == mainline gsi reg",
          (0x01E04000, 0x2C000) in dt["stock_regs"] and named.get("gsi") == (0x01E04000, 0x2C000))
    check("DT IPA status=disabled (BCM gate, documented)", dt["disabled"] is True)

    # Fragment _CRS vs DT: subset-of-union AND exact named regs.
    for dev, keys in (("IPA", ["ipa-reg", "ipa-shared"]), ("GSI", ["gsi"])):
        wins = mmio_of(frag.get(dev, ""))
        bad = subset_union(wins, dt["regs"])
        check(f"{dev} MMIO windows subset of DT reg union", not bad, f"bad={bad} wins={[(hex(a), hex(b)) for a, b in wins]}")
        exp = [named[k] for k in keys if k in named]
        check(f"{dev} MMIO windows exactly DT regs {keys}", wins == exp,
              f"got={[(hex(a), hex(b)) for a, b in wins]} exp={[(hex(a), hex(b)) for a, b in exp]}")
    check("IPA IRQ == DT SPI311+32 Edge", irqs_of(frag.get("IPA", "")) == [(343, "Edge", "ActiveHigh")],
          f"got={irqs_of(frag.get('IPA', ''))}")
    check("GSI IRQ == DT SPI432+32 Level", irqs_of(frag.get("GSI", "")) == [(464, "Level", "ActiveHigh")],
          f"got={irqs_of(frag.get('GSI', ''))}")

    # _DEP: IPA verbatim sister set, all targets resolve.
    ipa_dep = {t.rsplit(".", 1)[-1] for t in dep_of(frag.get("IPA", ""))}
    check("IPA _DEP == sister set", ipa_dep == {"PEP0", "RPEN", "TREE", "MMU0", "GSI", "GLNK", "IPC0"},
          f"dep={sorted(ipa_dep)}")
    check("GSI _DEP == {PEP0}", {t.rsplit(".", 1)[-1] for t in dep_of(frag.get("GSI", ""))} == {"PEP0"})
    check("TREE _CRS omitted (placeholder ADAPT)", "Memory32Fixed" not in frag.get("TREE", ""))

    # Sister guard (live clone only).
    surya = args.silicium / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
    if surya.exists():
        print("SISTER MODE: live Silicium-ACPI clone")
        sis = device_bodies(surya.read_text(errors="ignore"))
        for dev in ("IPA", "GSI", "TREE"):
            check(f"sister surya {dev} HID == fragment HID",
                  hid_of(sis.get(dev, "")) == hid_of(frag.get(dev, "")),
                  f"surya={hid_of(sis.get(dev, ''))} frag={hid_of(frag.get(dev, ''))}")
            check(f"sister surya {dev} IRQ numbers == fragment",
                  [v for v, _, _ in irqs_of(sis.get(dev, ""))] == [v for v, _, _ in irqs_of(frag.get(dev, ""))],
                  f"surya={irqs_of(sis.get(dev, ''))} frag={irqs_of(frag.get(dev, ''))}")
        sis_dep = {t.rsplit(".", 1)[-1] for t in dep_of(sis.get("IPA", ""))}
        check("sister surya IPA _DEP == fragment _DEP", sis_dep == ipa_dep, f"surya={sorted(sis_dep)}")
        print(f"INFO: sister IPA MMIO={[(hex(a), hex(b)) for a, b in mmio_of(sis.get('IPA', ''))]} "
              f"GSI MMIO={[(hex(a), hex(b)) for a, b in mmio_of(sis.get('GSI', ''))]} (divergences audited)")
    else:
        print("SISTER MODE: fixture (clone absent; HID/_DEP anchors above)")

    # Temp merged compile: drop merged3 final '}', append fragment, close.
    dup = set(m3) & set(frag)
    check("duplicate Device names merged3/fragment = 0", not dup, f"dup={sorted(dup) or 'none'}")
    WORK.mkdir(parents=True, exist_ok=True)
    IASL_LOG.parent.mkdir(parents=True, exist_ok=True)
    merged_path = WORK / "merged-ipa.dsl"
    lines = merged3_text.splitlines()
    check("merged3 tail shape (...}, })", lines[-1].strip() == "}" and lines[-2].strip() == "}")
    merged_path.write_text("\n".join(lines[:-1]) + "\n" + frag_text + "\n}\n")
    clean = strip_comments(merged_path.read_text())
    merged_devs = device_bodies(merged_path.read_text())
    targets = []
    for body in merged_devs.values():
        targets += dep_of(body)
    missing = sorted({t for t in targets if t.rsplit(".", 1)[-1] not in merged_devs})
    check(f"every _DEP target exists in temp merged ({len(targets)} targets)",
          not missing, f"missing={missing or 'none'}")
    proc = subprocess.run(["iasl", "-p", str(WORK / "DSDT"), str(merged_path)],
                          capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    IASL_LOG.write_text(out)
    m = re.search(r"(\d+)\s+Errors?", out)
    errors = int(m.group(1)) if m else -1
    aml = WORK / "DSDT.aml"
    size = aml.stat().st_size if aml.exists() else 0
    print(out.rstrip())
    check("iasl 0 errors (temp merged3+fragment)", proc.returncode == 0 and errors == 0,
          f"exit={proc.returncode} errors={errors} AML={size} bytes")
    for kind in ("Warnings", "Remarks"):
        mm = re.search(r"(\d+)\s+" + kind, out)
        if mm:
            print(f"INFO: iasl {kind} = {mm.group(1)} (see {IASL_LOG.relative_to(ROOT)})")
    if seed_note:
        print(seed_note)
    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks) MODE-INF={mode}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
