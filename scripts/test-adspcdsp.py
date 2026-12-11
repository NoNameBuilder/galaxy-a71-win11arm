#!/usr/bin/env python3
"""Phase-ADSPCDSP subsystem-load binding harness (stdlib only).

Question: do the Moorea ext INFs (qcsubsys_ext_adsp7150 /
qcsubsys_ext_cdsp7150) bind on A71, and via which ACPI device --
ADSP/CDSP own devices, an AMSS/SAM0 proxy, or PILC?

Asserts:
  - Baseline: merged2/perfect3 device HID sets parsed; 141D/1423
    absent; PILC(14DF)/PDSR(14DC) present in merged2 with
    _SUB=SEC07150 (their ext sections already bind).
  - INF Models HID set: decoded live from a Moorea clone in
    tmp/phase-adsp/moorea when present (MODE: live-moorea), else
    embedded fixture constants (MODE: fixture, post-cleanup).
    Fixture is always cross-checked against
    patches/moorea-pil-ext-subsys.patch (SEC07150 lines) and,
    when present, out/driver-manifest.json hid_models.
  - Positive mode: merged2 + acpi/extra-adspcdsp.dsl temp copy
    compiles with iasl 0 errors, duplicate device names = 0, and
    every ext-INF DEV code has a bound device (HID match +
    _SUB resolves SEC07150) in the merged set.
  - DT trace (positive mode): fragment _CRS interrupts ==
    DT wdog SPI + 32 (ADSP SPI162, CDSP SPI578, Edge); any
    fragment Memory32Fixed (base,size) subset of DT
    reserved-memory regions; DT adsp/cdsp regions ==
    0x97F00000+0x2800000 / 0x96100000+0x1E00000.
  - Sister guard (when Silicium-ACPI clone present): surya
    ADSP/CDSP/ARPC HID/_DEP/_CRS equal the fragment's.

--seed-invented-hid: temp fragment copy with invented HIDs
QCOM1FFF/QCOM1FFE (absent from every INF Models set) -> bind
asserts for 141D/1423 must FAIL, exit 1.

Usage: scripts/test-adspcdsp.py [--seed-invented-hid]
       [--moorea DIR] [--silicium DIR] [--dt PATH]
"""
import argparse
import collections
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED2 = ROOT / "acpi/merged2/a71-merged2.dsl"
PERFECT3 = ROOT / "acpi/perfect3/a71-perfect3.dsl"
FRAGMENT = ROOT / "acpi/extra-adspcdsp.dsl"
PATCH = ROOT / "patches/moorea-pil-ext-subsys.patch"
MANIFEST = ROOT / "out/driver-manifest.json"
WORK = ROOT / "tmp/phase-adsp/work"
DT_DEFAULT = ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
A71DTS = ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"

REL_ADSP = "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf"
REL_CDSP = "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf"
REL_BASE = "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
REL_PIL = "Drivers/SOC/HexagonLoader/qcpil7150.inf"
REL_PDSR = "Drivers/Subsystems/ProtectionDomainServiceRegistry/qcpdsr.inf"

# Embedded fixture (decoded Moorea @3a2f39b source Models, IDP07150
# lines; SEC07150 twins come from patches/moorea-pil-ext-subsys.patch).
FIXTURE_EXT = {
    "qcsubsys_ext_adsp7150.inf": {
        "141D": "SUBSYS_Device_ADSP_ext",
        "14DF": "PIL_Device_Ext",
        "14DC": "PDSR_Device_JSN_EXT",
    },
    "qcsubsys_ext_cdsp7150.inf": {
        "1423": "SUBSYS_Device_CDSP_ext",
        "14DF": "PIL_Device_Ext",
        "14DC": "PDSR_Device_JSN_EXT",
    },
}
FIXTURE_BASE_PLAIN = {"141D", "1423"}  # qcsubsys7150.inf plain ACPI\QCOM141D/1423

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" -- {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def info(msg):
    print(f"INFO: {msg}")


# --- DSL parsing (brace-aware, comments stripped) ---
def strip_comments(text):
    text = re.sub(r"//[^\n]*", "", text)
    return re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)


def device_blocks(text):
    """[(name, body_without_nested_devices, lineno)] for Device(...) blocks."""
    clean = strip_comments(text)
    out = []
    for m in re.finditer(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)\s*\{", clean):
        depth, i = 1, m.end()
        while i < len(clean) and depth:
            if clean[i] == "{":
                depth += 1
            elif clean[i] == "}":
                depth -= 1
            i += 1
        body = clean[m.end():i - 1]
        # drop nested Device blocks from body for field extraction
        while True:
            nm = re.search(r"Device\s*\(\s*[A-Za-z0-9_]+\s*\)\s*\{", body)
            if not nm:
                break
            depth, j = 1, nm.end()
            while j < len(body) and depth:
                if body[j] == "{":
                    depth += 1
                elif body[j] == "}":
                    depth -= 1
                j += 1
            body = body[:nm.start()] + " " + body[j:]
        out.append((m.group(1), body, clean[:m.start()].count("\n") + 1))
    return out


def psub_value(text):
    m = re.search(r'Name\s*\(\s*PSUB\s*,\s*"([^"]+)"', strip_comments(text))
    return m.group(1) if m else None


def dev_info(text, psub=None):
    """{name: {hid, sub_eff, dep, irqs[(val,edge)], mem[(base,size)]}}"""
    if psub is None:
        psub = psub_value(text)
    devs = {}
    for name, body, _ln in device_blocks(text):
        hid_m = re.search(r'_HID\s*,\s*"([^"]+)"', body)
        if re.search(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", body):
            sub_eff = psub
        else:
            lit = re.search(r'Name\s*\(\s*_SUB\s*,\s*"([^"]+)"', body)
            meth = re.search(r"Method\s*\(\s*_SUB\b.*?Return\s*\(\s*(?:\\_SB\.PSUB|\"([^\"]+)\")", body, re.S)
            if lit:
                sub_eff = lit.group(1)
            elif meth:
                sub_eff = meth.group(1) or psub
            else:
                sub_eff = None
        dep_m = re.search(r"_DEP\s*,\s*Package\s*\([^)]*\)\s*\{([^}]*)\}", body)
        dep = re.findall(r"\\_SB\.([A-Za-z0-9_]+)", dep_m.group(1)) if dep_m else []
        irqs = []
        for im in re.finditer(r"Interrupt\s*\(([^)]*)\)\s*\{([^}]*)\}", body):
            for tok in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", im.group(2)):
                irqs.append((int(tok, 0), "Edge" in im.group(1)))
        mem = [(int(a, 0), int(b, 0)) for a, b in
               re.findall(r"Memory32Fixed\s*\([^,]+,\s*(0[xX][0-9A-Fa-f]+|\d+)\s*,\s*(0[xX][0-9A-Fa-f]+|\d+)", body)]
        devs.setdefault(name, []).append(
            {"hid": hid_m.group(1).upper() if hid_m else None, "sub": sub_eff,
             "dep": dep, "irqs": irqs, "mem": mem})
    return devs


def bound_device(devs, code):
    """Device name whose HID == QCOM<code> and _SUB resolves SEC07150."""
    for name, entries in devs.items():
        for e in entries:
            if e["hid"] == "QCOM" + code and e["sub"] == "SEC07150":
                return name
    return None


# --- DT parsing (reserved-memory + wdog SPI; cf. test-pil-ext.py) ---
def dt_reserved(text):
    clean = re.sub(r"//[^\n]*", "", text)
    clean = re.sub(r"/\*.*?\*/", "", clean, flags=re.S)
    regions = {}
    for m in re.finditer(r"([A-Za-z0-9_]+\s*:\s*)?([A-Za-z0-9_.\-]+)@([0-9A-Fa-fx]+)\s*\{\s*reg\s*=\s*<([^>]*)>\s*;", clean):
        name = (m.group(2) or "").lower()
        cells = [int(t, 0) for t in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", m.group(4))]
        if len(cells) >= 4:
            regions[name] = ((cells[0] << 32) | cells[1], (cells[2] << 32) | cells[3],
                             clean[:m.start()].count("\n") + 1)
    return regions


def wdog_spi(text, label):
    i = text.find(label)
    if i < 0:
        return None
    m = re.search(r"interrupts-extended\s*=\s*<\s*&intc\s+GIC_SPI\s+(\d+)", text[i:i + 2000])
    return int(m.group(1)) if m else None


# --- INF decoding ---
def decode_inf(path):
    raw = pathlib.Path(path).read_bytes()
    return raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "surrogateescape")


def ext_models(text):
    """{(DEV, SUBSYS): install_section} for extension Models lines."""
    out = {}
    for line in text.splitlines():
        m = re.search(r"=\s*([A-Za-z0-9_]+),\s*ACPI\\VEN_QCOM&DEV_([0-9A-Fa-f]+)&SUBSYS_([A-Za-z0-9]+)", line)
        if m:
            out[(m.group(2).upper(), m.group(3).upper())] = m.group(1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-invented-hid", action="store_true",
                    help="invented-HID temp fragment copy (expect FAIL)")
    ap.add_argument("--moorea", help="Moorea tree (INFs UTF-16LE)")
    ap.add_argument("--silicium", help="Silicium-ACPI tree")
    ap.add_argument("--dt", help="sm7150.dtsi path")
    args = ap.parse_args()

    for path, tag in [(MERGED2, "merged2"), (PERFECT3, "perfect3"), (FRAGMENT, "fragment"), (PATCH, "pil-ext patch")]:
        if not check(f"{tag} exists", path.exists(), str(path)):
            print(f"RESULT: FAIL ({len(fails)} failing checks)")
            return 1
    merged2_text = MERGED2.read_text(errors="ignore")
    perfect3_text = PERFECT3.read_text(errors="ignore")
    fragment_text = FRAGMENT.read_text(errors="ignore")
    patch_text = PATCH.read_text(errors="replace")

    check("merged2 PSUB == SEC07150", psub_value(merged2_text) == "SEC07150", psub_value(merged2_text))
    check("perfect3 PSUB == SEC07150", psub_value(perfect3_text) == "SEC07150")

    devs2 = dev_info(merged2_text)
    devs3 = dev_info(perfect3_text)
    all2 = {n for n in devs2}
    info(f"merged2 devices={len(all2)} perfect3 devices={len(devs3)}")
    check("NEGATIVE: no SAM0/PROXY device in merged2/perfect3",
          "SAM0" not in all2 and "PROXY" not in all2 and "SAM0" not in devs3 and "PROXY" not in devs3)
    check("AMSS in merged2 is QCOM141E (cannot match DEV_141D/1423)",
          devs2.get("AMSS", [{}])[0].get("hid") == "QCOM141E")
    for code, devname in [("14DF", "PILC"), ("14DC", "PDSR")]:
        check(f"baseline merged2: {devname}(QCOM{code}) binds SEC07150",
              bound_device(devs2, code) == devname,
              f"bound={bound_device(devs2, code)}")
    for code in ("141D", "1423"):
        check(f"baseline merged2+perfect3: no device binds DEV_{code} (gap)",
              bound_device(devs2, code) is None and bound_device(devs3, code) is None)

    # --- INF Models set: live decode or fixture ---
    moorea = None
    for cand in ([pathlib.Path(args.moorea)] if args.moorea else []) + \
                ([pathlib.Path(os.environ["MOOREA_DIR"])] if os.environ.get("MOOREA_DIR") else []) + \
                [ROOT / "tmp/phase-adsp/moorea", ROOT / "tmp/phase-pilext/moorea"]:
        if cand and cand.is_dir() and (cand / REL_ADSP).exists():
            moorea = cand
            break
    live = moorea is not None
    print(f"MODE: {'live-moorea' if live else 'fixture'} (moorea={moorea}, post-cleanup fixture expected after scratch removal)")
    if live:
        for rel, fname in [(REL_ADSP, "qcsubsys_ext_adsp7150.inf"), (REL_CDSP, "qcsubsys_ext_cdsp7150.inf")]:
            models = ext_models(decode_inf(moorea / rel))
            got = {dev: sec for (dev, sub), sec in models.items() if sub == "IDP07150"}
            check(f"live {fname}: IDP07150 DEV->section == fixture",
                  got == FIXTURE_EXT[fname], str(got))
        base = decode_inf(moorea / REL_BASE)
        check("live qcsubsys7150.inf: plain ACPI\\QCOM141D + QCOM1423 Models",
              "ACPI\\QCOM141D" in base and "ACPI\\QCOM1423" in base)
        pil = decode_inf(moorea / REL_PIL)
        check("live qcpil7150.inf: plain ACPI\\QCOM14DF, 0 SUBSYS models",
              "ACPI\\QCOM14DF" in pil and not ext_models(pil))
        pdsr = decode_inf(moorea / REL_PDSR)
        check("live qcpdsr.inf: plain ACPI\\QCOM14DC Models", "ACPI\\QCOM14DC" in pdsr)
    else:
        info("fixture constants used without live decode (see FIXTURE_EXT)")

    # Fixture <-> patch + manifest cross-check (both modes)
    for fname, codes in FIXTURE_EXT.items():
        for code in codes:
            check(f"patch carries DEV_{code}&SUBSYS_SEC07150 ({fname})",
                  f"DEV_{code}&SUBSYS_SEC07150" in patch_text)
    if MANIFEST.exists():
        man = json.loads(MANIFEST.read_text())
        byname = {}
        for inf in man.get("infs", []):
            p = str(inf.get("path") or inf.get("rel") or "")
            byname[pathlib.Path(p).name] = inf.get("hid_models", [])
        for fname, codes in FIXTURE_EXT.items():
            hids = byname.get(fname, [])
            for code in codes:
                check(f"manifest {fname}: SEC07150 hid_model for DEV_{code}",
                      any(f"DEV_{code}&SUBSYS_SEC07150" in h for h in hids))

    # --- DT trace ---
    dt_path = pathlib.Path(args.dt) if args.dt else DT_DEFAULT
    if not check("DT sm7150.dtsi exists", dt_path.exists(), str(dt_path)):
        print(f"RESULT: FAIL ({len(fails)} failing checks)")
        return 1
    dt_text = dt_path.read_text(errors="replace")
    regions = dt_reserved(dt_text)
    check("DT adsp region == 0x97F00000+0x2800000",
          regions.get("adsp", (None, None))[:2] == (0x97F00000, 0x2800000),
          str(regions.get("adsp")))
    check("DT cdsp region == 0x96100000+0x1E00000",
          regions.get("cdsp", (None, None))[:2] == (0x96100000, 0x1E00000),
          str(regions.get("cdsp")))
    adsp_spi, cdsp_spi = wdog_spi(dt_text, "remoteproc_adsp:"), wdog_spi(dt_text, "remoteproc_cdsp:")
    check("DT adsp wdog SPI == 162", adsp_spi == 162, str(adsp_spi))
    check("DT cdsp wdog SPI == 578", cdsp_spi == 578, str(cdsp_spi))
    region_set = {(b, s) for b, s, _ in regions.values()}
    if A71DTS.exists():
        a71 = A71DTS.read_text(errors="replace")
        check("A71 DTS references &remoteproc_adsp + &remoteproc_cdsp",
              "&remoteproc_adsp" in a71 and "&remoteproc_cdsp" in a71)

    # --- fragment (or seed copy) ---
    frag = fragment_text
    if args.seed_invented_hid:
        frag = frag.replace("QCOM141D", "QCOM1FFF").replace("QCOM1423", "QCOM1FFE")
        assert "QCOM1FFF" in frag and "QCOM1FFE" in frag
        check("seed: invented HIDs 1FFF/1FFE absent from all INF fixture codes",
              all("1FFF" not in c and "1FFE" not in c for codes in FIXTURE_EXT.values() for c in codes))
        info("SEED MODE: temp fragment HIDs invented; bind FAIL expected below")

    frag_devs = dev_info(frag, psub=psub_value(merged2_text))
    for name, code, spi in [("ADSP", "141D", adsp_spi), ("CDSP", "1423", cdsp_spi)]:
        e = frag_devs.get(name, [{}])[0]
        check(f"fragment {name}: HID == QCOM{code}", e.get("hid") == "QCOM" + code, str(e.get("hid")))
        check(f"fragment {name}: _SUB resolves SEC07150", e.get("sub") == "SEC07150", str(e.get("sub")))
        want_irq = (spi + 32) if spi is not None else None
        check(f"fragment {name}: _CRS == [(wdog SPI+32, Edge)]",
              e.get("irqs") == [(want_irq, True)], f"got={e.get('irqs')} want={want_irq}")
    e = frag_devs.get("ARPC", [{}])[0]
    check("fragment ARPC: HID QCOM1460 + _SUB SEC07150",
          e.get("hid") == "QCOM1460" and e.get("sub") == "SEC07150")
    frag_mem = [m for entries in frag_devs.values() for x in entries for m in x["mem"]]
    check("fragment Memory32Fixed values subset of DT reserved regions",
          all(m in region_set for m in frag_mem), f"frag_mem={frag_mem}")
    info(f"fragment Memory32Fixed count={len(frag_mem)} (sisters emit none; PIL regions stay registry)")

    # --- sister guard (optional, clone-present only) ---
    sil = None
    for cand in ([pathlib.Path(args.silicium)] if args.silicium else []) + \
                [ROOT / "tmp/phase-adsp/silicium", ROOT / "tmp/phase-amss/silicium"]:
        if cand and (cand / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").exists():
            sil = cand
            break
    if sil:
        surya = dev_info((sil / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl").read_text(errors="ignore"))
        for name in ("ADSP", "CDSP", "ARPC"):
            s, f = surya.get(name, [{}])[0], frag_devs.get(name, [{}])[0]
            check(f"sister surya {name}: _DEP == fragment _DEP", s.get("dep") == f.get("dep"),
                  f"surya={s.get('dep')} frag={f.get('dep')}")
            check(f"sister surya {name}: _CRS irqs == fragment irqs", s.get("irqs") == f.get("irqs"),
                  f"surya={s.get('irqs')} frag={f.get('irqs')}")
        check("sister surya HIDs == fragment HIDs",
              all(surya[n][0]["hid"] == frag_devs[n][0]["hid"] for n in ("ADSP", "CDSP", "ARPC")))
    else:
        info("sister clone absent; sister guard skipped (quotes in ADSPCDSP-AUDIT.md)")

    # --- temp merged compile + bind asserts ---
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)
    merged_path = WORK / "merged2-frag.dsl"
    # merged2 ends with \_SB close + DefinitionBlock close; fragments
    # insert before \_SB close (merged2 header convention).
    tail_m = re.search(r"\n\s*\}\s*\}\s*$", merged2_text)
    assert tail_m, "merged2 tail structure unexpected"
    merged_text = (merged2_text[:tail_m.start()] +
                   "\n\n        // ---- extra-adspcdsp (temp harness merge) ----\n" + frag +
                   merged2_text[tail_m.start():])
    merged_path.write_text(merged_text)
    merged_devs = dev_info(merged_path.read_text(errors="ignore"))
    dupes = sorted(n for n, es in collections.Counter(
        name for name, _b, _l in device_blocks(merged_path.read_text(errors="ignore"))).items() if es > 1)
    check("temp merged: duplicate device names == 0", dupes == [], str(dupes))
    for name, entries in frag_devs.items():
        for x in entries:
            missing = [d for d in x["dep"] if d not in merged_devs]
            check(f"temp merged: {name} _DEP targets resolve", missing == [], f"missing={missing}")

    proc = subprocess.run(["iasl", "-p", str(WORK / "merged2-frag"), str(merged_path)],
                          cwd=WORK, capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    print("INFO: iasl tail: " + " | ".join(out.strip().splitlines()[-2:]))
    check("iasl temp merged compile: 0 errors", proc.returncode == 0 and "0 Errors" in out,
          f"exit={proc.returncode}")

    for fname, codes in FIXTURE_EXT.items():
        for code, section in sorted(codes.items()):
            bound = bound_device(merged_devs, code)
            check(f"bind {fname} DEV_{code} ({section}): bound device in merged2+fragment",
                  bound is not None, f"bound={bound}")

    print(f"RESULT: {'FAIL' if fails else 'PASS'} ({len(fails)} failing checks)")
    if args.seed_invented_hid and not fails:
        print("RESULT: FAIL (seed invented-HID corruption not detected)")
        return 1
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
