#!/usr/bin/env python3
"""Phase-BAM harness (stdlib only): BAM1/BAME/QGP0/QGP1/LLC.

Checks: merged3 snapshot has none of the 5 names/HIDs (no proxy);
acpi/extra-bam.dsl devices == exactly those 5; each HID in Moorea
INF Models set (live decode of tmp/phase-bam/moorea 109 UTF-16
INFs when present, else fallback constants from Moorea@3a2f39b
cross-checked against out/driver-manifest.json); fragment _CRS
memory windows subset of DT windows (mainline sm7150.dtsi +
stock sdmmagpie.dtsi/coresight); BAM1/QGP interrupts subset of
DT SPI lists (ACPI = SPI+32); BAME/LLC interrupts equal the
both-sisters EDK2 values (no DT owner -- reported, not hidden);
_DEP targets exist in merged3+fragment; _SUB alias per SEC
pattern; temp merged3+fragment compiles iasl 0 errors, no
duplicate devices.

--seed-invented-hid: fragment HIDs replaced with invented
QCOM1FFF/QCOM1FFE/QCOM1FFD (absent from every INF) -> HID checks
must FAIL, exit 1.

Usage: scripts/test-bam-acpi.py [--seed-invented-hid]
       [--moorea DIR] [--dt-main PATH] [--dt-stock PATH]
       [--dt-coresight PATH]
Exit 0=PASS, 1=FAIL.
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MERGED3 = ROOT / "acpi/merged3/a71-merged3.dsl"
FRAGMENT = ROOT / "acpi/extra-bam.dsl"
MANIFEST = ROOT / "out/driver-manifest.json"
WORK = ROOT / "tmp/phase-bam/work"
NAMES = ["BAM1", "BAME", "QGP0", "QGP1", "LLC"]
EXPECT = {  # name: (hid4, uid_token_or_None)  -- surya SM7150 values
    "BAM1": ("140A", "One"),
    "BAME": ("140A", "0x0E"),
    "QGP0": ("1493", "Zero"),
    "QGP1": ("1493", "One"),
    "LLC": ("148C", None),
}
# Interrupts with no DT owner: both sisters (surya+a52q) agree.
SISTER_ONLY_IRQ = {"BAME": {0xC7}, "LLC": {0x266}}
# Fallback INF HID constants (Moorea @3a2f39bc, 109 INFs decoded
# in logs/phase-bam-infs.log): qckmbam7150.inf:38, qcgpi7150.inf:38,
# qcsyscache7150.inf:41. Used only when no live clone is present.
INF_FALLBACK = {"140A", "1493", "148C"}

fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)
    return ok


def info(msg):
    print(f"INFO {msg}")


def strip_comments(text):
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt:
                out.append(nxt)
                i += 2
                continue
            if c == '"':
                state = None
            i += 1
        elif state == "line":
            if c == "\n":
                out.append(c)
                state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/":
                state = None
                i += 2
            else:
                if c == "\n":
                    out.append(c)
                i += 1
        else:
            if c == '"':
                state = "str"
                out.append(c)
                i += 1
            elif c == "/" and nxt == "/":
                state = "line"
                i += 2
            elif c == "/" and nxt == "*":
                state = "block"
                i += 2
            else:
                out.append(c)
                i += 1
    return "".join(out)


def block_of(text, start):
    """Text from first { at/after start to its matching }."""
    o = text.find("{", start)
    if o == -1:
        return ""
    depth, i, instr = 0, o, False
    while i < len(text):
        c = text[i]
        if instr:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                instr = False
        else:
            if c == '"':
                instr = True
            elif c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    return text[o:i + 1]
        i += 1
    return ""


def parse_devices(text):
    """name -> dict(hid, uid, dep, mem[], irqs[(trig,val)], sub)"""
    clean = strip_comments(text)
    devs = {}
    for m in re.finditer(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean):
        name = m.group(1)
        body = block_of(clean, m.start())
        hid = re.search(r'Name\s*\(\s*_HID\s*,\s*"([^"]*)"', body)
        uid = re.search(r"Name\s*\(\s*_UID\s*,\s*([^)]+)\)", body)
        dep_m = re.search(r"Name\s*\(\s*_DEP\b(.*?)\)\s*\n", body, re.S)
        dep = re.findall(r"\\_SB\.([A-Za-z0-9_]+)", dep_m.group(1)) if dep_m else []
        mem = [(int(a, 16), int(b, 16)) for a, b in
               re.findall(r"Memory32Fixed\s*\([^,]+,\s*(0x[0-9A-Fa-f]+|\d+)\s*,\s*(0x[0-9A-Fa-f]+|\d+)", body)]
        irqs = []
        for trig, vals in re.findall(
                r"Interrupt\s*\(\s*ResourceConsumer\s*,\s*(\w+).*?\)\s*\{([^}]*)\}", body, re.S):
            for v in re.findall(r"0x[0-9A-Fa-f]+|\d+", vals):
                irqs.append((trig, int(v, 16) if v.lower().startswith("0x") else int(v)))
        devs[name] = {
            "hid": hid.group(1) if hid else None,
            "uid": uid.group(1).strip() if uid else None,
            "dep": dep,
            "mem": mem,
            "irqs": irqs,
            "sub": re.search(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", body) is not None,
            "cca": re.search(r"Name\s*\(\s*_CCA\b", body) is not None,
        }
    return devs


def dt_node(lines_text, label_re):
    m = re.search(label_re, lines_text)
    return block_of(lines_text, m.start()) if m else ""


def parse_reg(body):
    """reg = <...>, <...>; -> [(base,len)] (2- or 4-cell tuples)."""
    m = re.search(r"\breg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", body)
    if not m:
        return []
    out = []
    for grp in re.findall(r"<([^>]*)>", m.group(1)):
        toks = [int(t, 0) for t in grp.split()]
        if len(toks) == 4:
            out.append((toks[1], toks[3]))
        elif len(toks) == 2:
            out.append((toks[0], toks[1]))
    return out


def parse_spis(body):
    spis = {int(n) for n in re.findall(r"GIC_SPI\s+(\d+)", body)}
    m = re.search(r"\binterrupts\s*=\s*((?:<[^>]*>\s*,?\s*)+);", body)
    if m:
        for grp in re.findall(r"<([^>]*)>", m.group(1)):
            toks = grp.split()
            if len(toks) >= 2 and toks[0] == "0":
                try:
                    spis.add(int(toks[1], 0))
                except ValueError:
                    pass
    return spis


def subset(win, windows):
    b, ln = win
    return any(b >= wb and b + ln <= wb + wl for wb, wl in windows)


def inf_hid_set(moorea_dir):
    if moorea_dir and pathlib.Path(moorea_dir).is_dir():
        hids = set()
        for p in sorted(pathlib.Path(moorea_dir).rglob("*.inf")):
            raw = p.read_bytes()
            text = None
            for enc in ("utf-16", "utf-8"):
                try:
                    t = raw.decode(enc)
                except Exception:
                    continue
                if "Models" in t or "ACPI" in t:
                    text = t
                    break
            if text is None:
                text = raw.decode("utf-16", errors="ignore")
            hids |= {h.upper() for h in re.findall(
                r"ACPI\\(?:VEN_QCOM&DEV_|QCOM)([0-9A-Fa-f]{4})", text)}
        return hids, f"live-moorea {moorea_dir} ({len(list(pathlib.Path(moorea_dir).rglob('*.inf')))} INFs)"
    return set(INF_FALLBACK), "fixture-constants (Moorea@3a2f39b, logs/phase-bam-infs.log)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-invented-hid", action="store_true")
    ap.add_argument("--moorea", default=str(ROOT / "tmp/phase-bam/moorea"))
    ap.add_argument("--dt-main", default=str(
        ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"))
    ap.add_argument("--dt-stock", default=str(
        ROOT.parent / "a71-mainline/linux-android/scripts/dtc/include-prefixes/arm64/qcom/sdmmagpie.dtsi"))
    ap.add_argument("--dt-coresight", default=str(
        ROOT.parent / "a71-mainline/linux-android/scripts/dtc/include-prefixes/arm64/qcom/sdmmagpie-coresight.dtsi"))
    args = ap.parse_args()

    check("merged3 exists", MERGED3.is_file(), str(MERGED3))
    check("fragment exists", FRAGMENT.is_file(), str(FRAGMENT))
    for p, tag in [(args.dt_main, "dt-main"), (args.dt_stock, "dt-stock"),
                   (args.dt_coresight, "dt-coresight")]:
        check(f"{tag} exists", pathlib.Path(p).is_file(), str(p))
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1

    merged_text = MERGED3.read_text(errors="ignore")
    frag_text = FRAGMENT.read_text(errors="ignore")
    if args.seed_invented_hid:
        frag_text = (frag_text.replace("QCOM140A", "QCOM1FFF")
                     .replace("QCOM1493", "QCOM1FFE")
                     .replace("QCOM148C", "QCOM1FFD"))
        info("SEED active: invented HIDs QCOM1FFF/1FFE/1FFD injected")

    merged_clean = strip_comments(merged_text)
    check("merged3 PSUB SEC07150 once",
          len(re.findall(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\)', merged_clean)) == 1)
    mdevs = parse_devices(merged_text)
    info(f"merged3 devices parsed: {len(mdevs)}")
    # NEGATIVE coverage / proxy check on pre-merge snapshot.
    check("NEGATIVE: none of BAM1/BAME/QGP0/QGP1/LLC in merged3",
          not any(n in mdevs for n in NAMES),
          f"present={[n for n in NAMES if n in mdevs]}")
    mhids = {d["hid"] for d in mdevs.values() if d["hid"]}
    want_hids = {f"QCOM{c}" for c, _ in EXPECT.values()}
    check("NEGATIVE: no merged3 HID matches 140A/1493/148C (not proxy-covered)",
          not (mhids & want_hids), f"hits={sorted(mhids & want_hids)}")

    fdevs = parse_devices(frag_text)
    check("fragment devices == exactly the 5 names",
          set(fdevs) == set(NAMES), f"got={sorted(fdevs)}")

    inf_set, inf_mode = inf_hid_set(args.moorea)
    info(f"INF HID set: mode={inf_mode} size={len(inf_set)}")
    if "fixture" in inf_mode:
        mt = MANIFEST.read_text(errors="ignore") if MANIFEST.is_file() else ""
        check("fixture HIDs cross-checked in out/driver-manifest.json",
              all(f"QCOM{h}" in mt for h in INF_FALLBACK))

    # DT nodes.
    main_t = pathlib.Path(args.dt_main).read_text(errors="ignore")
    stock_t = pathlib.Path(args.dt_stock).read_text(errors="ignore")
    core_t = pathlib.Path(args.dt_coresight).read_text(errors="ignore")
    dt = {
        "cryptobam_main": dt_node(main_t, r"cryptobam\s*:\s*dma-controller@1dc4000"),
        "qcrypto_stock": dt_node(stock_t, r"qcom_crypto\s*:\s*qcrypto@1de0000"),
        "tmc_etr": dt_node(core_t, r"tmc_etr\s*:\s*tmc@6048000"),
        "gpi_dma0": dt_node(main_t, r"gpi_dma0\s*:\s*dma-controller@800000"),
        "gpi_dma1": dt_node(main_t, r"gpi_dma1\s*:\s*dma-controller@a00000"),
        "llcc_main": dt_node(main_t, r"system-cache-controller@9200000"),
        "llcc_stock": dt_node(stock_t, r"qcom,llcc@9200000"),
    }
    for k, v in dt.items():
        check(f"DT node parsed: {k}", bool(v) and "reg" in v)
    wins = {
        "cryptobam_main": parse_reg(dt["cryptobam_main"]),
        "qcrypto_stock": parse_reg(dt["qcrypto_stock"]),
        "tmc_etr": parse_reg(dt["tmc_etr"]),
        "gpi_dma0": parse_reg(dt["gpi_dma0"]),
        "gpi_dma1": parse_reg(dt["gpi_dma1"]),
        "llcc_main": parse_reg(dt["llcc_main"]),
        "llcc_stock": parse_reg(dt["llcc_stock"]),
    }
    spis = {
        "cryptobam_main": parse_spis(dt["cryptobam_main"]),
        "qcrypto_stock": parse_spis(dt["qcrypto_stock"]),
        "gpi_dma0": parse_spis(dt["gpi_dma0"]),
        "gpi_dma1": parse_spis(dt["gpi_dma1"]),
        "llcc_main": parse_spis(dt["llcc_main"]),
    }
    info(f"DT wins: { {k: [(hex(b), hex(l)) for b, l in v] for k, v in wins.items()} }")
    info(f"DT SPIs: { {k: sorted(v) for k, v in spis.items()} }")

    all_devs = set(mdevs) | set(fdevs)
    for name in NAMES:
        d = fdevs.get(name)
        if d is None:
            continue
        hid4, uid = EXPECT[name]
        check(f"{name} HID == QCOM{hid4}", d["hid"] == f"QCOM{hid4}", f"got={d['hid']}")
        check(f"{name} HID in INF Models set",
              d["hid"] is not None and d["hid"][4:] in inf_set, f"hid={d['hid']}")
        check(f"{name} _UID == {uid}", d["uid"] == uid, f"got={d['uid']}")
        check(f"{name} _SUB alias (SEC pattern)", d["sub"])
        for tgt in d["dep"]:
            check(f"{name} _DEP target _{tgt} exists", tgt in all_devs)
        check(f"{name} _CRS has 1 Memory32Fixed", len(d["mem"]) == 1, f"mem={d['mem']}")
        if not d["mem"]:
            continue
        win = d["mem"][0]
        if name == "BAM1":
            check("BAM1 _CRS mem subset of stock crypto-bam-base window",
                  subset(win, wins["qcrypto_stock"]))
            check("BAM1 base == mainline cryptobam base",
                  wins["cryptobam_main"] and win[0] == wins["cryptobam_main"][0][0],
                  f"main={[ (hex(b),hex(l)) for b,l in wins['cryptobam_main']]}")
            info("BAM1 len 0x24000 > mainline reg 0x1C000 (mainline comment sm7150.dtsi:1209 says 0x24000); stock exact")
            dt_spis = spis["cryptobam_main"] | spis["qcrypto_stock"]
            check("BAM1 IRQs subset of DT SPIs (+32) Level",
                  {v - 32 for _, v in d["irqs"]} <= dt_spis
                  and all(t == "Level" for t, _ in d["irqs"]),
                  f"spis={[v-32 for _, v in d['irqs']]} dt={sorted(dt_spis)}")
        elif name == "BAME":
            check("BAME _CRS mem subset of tmc_etr bam-base window",
                  subset(win, wins["tmc_etr"]))
            check("BAME IRQ == both-sisters 0xC7 (DT-untraced, INFO)",
                  {v for _, v in d["irqs"]} == SISTER_ONLY_IRQ["BAME"],
                  f"irqs={[hex(v) for _, v in d['irqs']]}")
            info(f"BAME IRQ SPI{[v - 32 for _, v in d['irqs']]}: no DT owner in sm7150.dtsi/sdmmagpie*.dtsi (searched)")
        elif name in ("QGP0", "QGP1"):
            key = "gpi_dma0" if name == "QGP0" else "gpi_dma1"
            check(f"{name} _CRS mem subset of DT {key} window", subset(win, wins[key]))
            check(f"{name} IRQs subset of DT {key} SPIs (+32) Level",
                  {v - 32 for _, v in d["irqs"]} <= spis[key]
                  and all(t == "Level" for t, _ in d["irqs"]),
                  f"spis={[v-32 for _, v in d['irqs']]} dt={sorted(spis[key])}")
        elif name == "LLC":
            check("LLC _CRS mem subset of mainline llcc windows",
                  subset(win, wins["llcc_main"]))
            check("LLC _CRS mem subset of stock llcc window",
                  subset(win, wins["llcc_stock"]))
            check("LLC IRQ == both-sisters 0x266 (DT-untraced, INFO)",
                  {v for _, v in d["irqs"]} == SISTER_ONLY_IRQ["LLC"],
                  f"irqs={[hex(v) for _, v in d['irqs']]}")
            check("LLC DT nodes declare no interrupts (untraced confirmed)",
                  not spis["llcc_main"] and "interrupts" not in dt["llcc_stock"])
            check("LLC _DEP == [PEP0]", d["dep"] == ["PEP0"], f"dep={d['dep']}")

    # Temp merged compile (merged3 tail: insert before \_SB close).
    tail_m = re.search(r"\n\s*\}\s*\}\s*$", merged_text)
    check("merged3 tail structure for insertion", tail_m is not None)
    if tail_m:
        WORK.mkdir(parents=True, exist_ok=True)
        try:
            merged_path = WORK / "merged3-frag.dsl"
            merged_path.write_text(
                merged_text[:tail_m.start()] + "\n// (temp-merged extra-bam.dsl)\n"
                + frag_text + merged_text[tail_m.start():])
            r = subprocess.run(["iasl", "-p", str(WORK / "DSDT"), str(merged_path)],
                               capture_output=True, text=True, timeout=300)
            out = (r.stdout or "") + (r.stderr or "")
            m = re.search(r"(\d+) Errors?, (\d+) Warnings?", out)
            e, w = (int(x) for x in m.groups()) if m else (-1, -1)
            info(f"iasl rc={r.returncode} errors={e} warnings={w}")
            check("temp merged iasl 0 errors", r.returncode == 0 and e == 0)
            check("temp merged iasl 0 warnings", w == 0)
            check("temp merged AML produced", (WORK / "DSDT.aml").is_file())
            mt_clean = strip_comments(merged_path.read_text(errors="ignore"))
            for n in NAMES:
                check(f"temp merged: device {n} exactly once",
                      len(re.findall(rf"\bDevice\s*\(\s*{n}\s*\)", mt_clean)) == 1)
        finally:
            shutil.rmtree(WORK, ignore_errors=True)
            try:
                WORK.parent.rmdir()
            except OSError:
                pass

    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
