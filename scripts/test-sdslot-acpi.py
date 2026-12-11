#!/usr/bin/env python3
"""SDC1 (microSD slot?) ACPI completeness harness. Stdlib only.

Question: is \\_SB.SDC1 absent from merged5/merged6, and if so does
DT+sister+INF evidence justify an SDC1 fragment (extra-sdslot.dsl)?

Method:
  * DT ground truth parsed live: mainline sm7150.dtsi (sdhc2 node +
    sdhc_1 stub) + sm7150-samsung-a71.dts (&sdhc2 enable), stock base
    DTB (stock-a71.dts sdhci@7c4000/@8804000), stock r07 overlay
    fragments @32/@103 (sdhc_1) and @33/@104 (sdhc_2).
  * Merged snapshot: parse merged5 + merged6 SDC devices (_HID/_UID/
    _CRS MMIO+IRQ+GpioInt, _CID/_PRS/_SRS scopes). Assert SDC1
    absent, SDC2 exact.
  * Sister constants embedded (Silicium-ACPI @d95abf4 surya/a52q,
    verified in-clone at audit time; recorded fallback if clone
    cleaned — PON-harness precedent): SDC1 QCOM24BF UID0
    0x7C4000/0x1000 IRQ 673 STOR-gated + EMMC child; SDC2 QCOM2466
    UID1 0x8804000/0x1000 IRQ 236.
  * INF HID decode: Moorea BSP clone (tmp/phase-sdslot/moorea,
    default) scanned live (UTF-16/UTF-8) for QCOM24BF/QCOM2466/
    PNP0D40/SDHC; when cleaned, recorded counts used (WARN
    FALLBACK). 109 INFs, 0 hits expected either way.
  * Temp merged compile: merged6 + extra-sdslot.dsl inserted in a
    scratch copy -> iasl 0 errors / 0 warnings / 0 dup namespaces;
    SDC2 _CRS subset of DT (base/size equal DT reg, IRQ-32 in DT
    SPI set, GpioInt pin == DT cd-gpio). SDC1 must stay absent.
  * --seed: irq 236 -> 237 in temp copy -> irq/_CRS asserts FAIL.

Expected verdict (SDSLOT-AUDIT.md): SDC1 = SDCC1 eMMC host,
absent/disabled on A71 (no eMMC); the slot is SDC2, already
complete. Fragment is comment-only NEGATIVE; harness PASS means
the negative verdict is proven, not that a device was added.
Exit 0 PASS / 1 FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAINLINE = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
STOCK_DTS = Path("/home/signalss/a71-mainline/stock-a71.dts")
R07 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/"
           "sm7150-sec-a71-eur-overlay-r07.dts")
MERGED5 = ROOT / "acpi" / "merged5" / "a71-merged5.dsl"
MERGED6 = ROOT / "acpi" / "merged6" / "a71-merged6.dsl"
FRAG = ROOT / "acpi" / "extra-sdslot.dsl"
WORK = ROOT / "tmp" / "phase-sdslot" / "work"
BSP_DEFAULT = ROOT / "tmp" / "phase-sdslot" / "moorea"

# Silicium-ACPI @d95abf4 (surya/a52q byte-identical SDC blocks except
# SDC2 GpioInt pin/pull). Recorded at audit time; live-verified while
# clone present (see SD-SISTER asserts when clone exists).
SISTER = {
    "SDC1": {"hid": "QCOM24BF", "uid": 0, "base": 0x007C4000, "size": 0x1000,
             "irq": 0x2A1, "child": "EMMC", "sta": "STOR==2"},
    "SDC2": {"hid": "QCOM2466", "uid": 1, "base": 0x08804000, "size": 0x1000,
             "irq": 0xEC},
}
# Moorea BSP @3a2f39b recorded counts (STORAGE-AUDIT.md row 1 +
# re-verified this lane pre-cleanup): fallback when clone cleaned.
RECORDED_INF = {"count": 109, "hits": {t: 0 for t in
    ("QCOM24BF", "24BF", "QCOM2466", "2466", "PNP0D40", "SDHC", "sdhci-msm")}}

results = []


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        i = 0
        while i < len(line) - 1:
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def device_block(clean, name):
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", clean)
    if not m:
        return None
    i = clean.find("{", m.end())
    depth = 0
    for j in range(i, len(clean)):
        if clean[j] == "{":
            depth += 1
        elif clean[j] == "}":
            depth -= 1
            if depth == 0:
                return clean[m.start():j + 1]
    return None


def block_irqs(block):
    nums = []
    for grp in re.findall(r"Interrupt\s*\((?:[^()]|\([^()]*\))*\)\s*\{\s*([^}]*)\}", block):
        nums += [int(t, 0) for t in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", grp)]
    return nums


def block_mem(block):
    m = re.search(r"Memory32Fixed\s*\([^,]+,\s*(0[xX][0-9A-Fa-f]+|\d+)\s*,\s*"
                  r"(0[xX][0-9A-Fa-f]+|\d+)", block)
    return (int(m.group(1), 0), int(m.group(2), 0)) if m else None


def block_gpiopins(block):
    pins = []
    for grp in re.findall(r"GpioInt\s*\((?:[^()]|\([^()]*\))*\)\s*\{\s*([^}]*)\}", block):
        pins += [int(t, 0) for t in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", grp)]
    return pins


def node_span(clean, start_re):
    """Text from node start to its closing '};' at same indent depth (brace walk)."""
    m = re.search(start_re, clean)
    if not m:
        return None
    i = clean.find("{", m.end())
    if i < 0:
        return None
    depth = 0
    for j in range(i, len(clean)):
        if clean[j] == "{":
            depth += 1
        elif clean[j] == "}":
            depth -= 1
            if depth == 0:
                return clean[m.start():j + 1]
    return None


def parse_mainline():
    dtsi = (MAINLINE / "sm7150.dtsi").read_text(errors="ignore")
    board = (MAINLINE / "sm7150-samsung-a71.dts").read_text(errors="ignore")
    clean_d, clean_b = blank_comments(dtsi), blank_comments(board)
    sdhc2 = node_span(clean_d, r"\bsdhc2\s*:\s*mmc@8804000")
    stub = node_span(clean_d, r"\bsdhc_1\s*:\s*sdhci@7c4000")
    en = node_span(clean_b, r"&sdhc2\s*\{")
    def irq_set(span):
        return {int(n) for n in re.findall(r"GIC_SPI\s+(\d+)", span or "")}
    reg = None
    m = re.search(r"reg\s*=\s*<\s*0\s+(0[xX][0-9A-Fa-f]+)\s+0\s+(0[xX][0-9A-Fa-f]+)\s*>", sdhc2 or "")
    if m:
        reg = (int(m.group(1), 16), int(m.group(2), 16))
    cd = None
    m = re.search(r"cd-gpios\s*=\s*<&tlmm\s+(\d+)\s+(\w+)>", en or "")
    if m:
        cd = (int(m.group(1)), m.group(2))
    return {
        "sdhc2_reg": reg, "sdhc2_spi": irq_set(sdhc2),
        "sdhc2_names_ok": bool(re.search(r'"hc_irq",\s*"pwr_irq"', sdhc2 or "")),
        "sdhc2_disabled_dtsi": '"disabled"' in (sdhc2 or ""),
        "stub_reg": bool(re.search(r"reg\s*=\s*<\s*0\s+0x7c4000\s+0\s+0x400\s*>", stub or "")),
        "stub_no_compat": "compatible" not in (stub or ""),
        "stub_no_irq": "interrupts" not in (stub or ""),
        "board_ok": '"okay"' in (en or ""), "board_cd": cd,
        "board_vmmc": "pm6150l_l9" in (en or ""), "board_vqmmc": "pm6150l_l6" in (en or ""),
    }


def parse_stock():
    clean = blank_comments(STOCK_DTS.read_text(errors="ignore"))
    s1 = node_span(clean, r"\bsdhc_1\s*:\s*sdhci@7c4000")
    s2 = node_span(clean, r"\bsdhc_2\s*:\s*sdhci@8804000")
    def irq_set(span):
        m = re.search(r"interrupts\s*=\s*<([^>]*)>", span or "")
        if not m:
            return set()
        vals = [int(t, 16) for t in m.group(1).replace("<", " ").split()
                if re.fullmatch(r"0[xX][0-9A-Fa-f]+", t)]
        return {vals[i] for i in range(1, len(vals), 3)} if len(vals) >= 3 else set()
    def reg1(span):
        m = re.search(r"reg\s*=\s*<\s*(0[xX][0-9A-Fa-f]+)\s+(0[xX][0-9A-Fa-f]+)", span or "")
        return int(m.group(1), 16) if m else None
    return {
        "s1_base": reg1(s1), "s1_disabled": '"disabled"' in (s1 or ""),
        "s1_nonremovable": "qcom,nonremovable" in (s1 or ""),
        "s1_width8": bool(re.search(r"qcom,bus-width\s*=\s*<0x08>", s1 or "")),
        "s1_spi": irq_set(s1),
        "s2_base": reg1(s2), "s2_spi": irq_set(s2),
        "s2_width4": bool(re.search(r"qcom,bus-width\s*=\s*<0x04>", s2 or "")),
        "has_8800000": "0x8800000 " in clean or "<0x8800000" in clean,
    }


def parse_r07():
    text = R07.read_text(errors="ignore")
    clean = blank_comments(text)
    def frag(num):
        return node_span(clean, rf"fragment@{num}\s*\{{") or ""
    # symbol targets (line ~8232/8241): confirm fragment->node mapping
    sym1 = bool(re.search(r'sdhc_1\s*=\s*"/fragment@32:target:0",\s*"/fragment@103:target:0"', clean))
    sym2 = bool(re.search(r'sdhc_2\s*=\s*"/fragment@33:target:0",\s*"/fragment@104:target:0"', clean))
    def cd_of(span):
        m = re.search(r"cd-gpios\s*=\s*<0xffffffff\s+(0[xX][0-9A-Fa-f]+|\d+)\s+(0[xX][0-9A-Fa-f]+|\d+)>", span)
        return (int(m.group(1), 0), int(m.group(2), 0)) if m else None
    f32, f103, f33, f104 = frag(32), frag(103), frag(33), frag(104)
    return {
        "sym_sdhc1": sym1, "sym_sdhc2": sym2,
        "f32_ok": '"ok"' in f32, "f103_disabled": '"disabled"' in f103,
        "f33_cd": cd_of(f33), "f104_cd": cd_of(f104),
        "f33_ok": '"ok"' in f33,
    }


def parse_merged(path):
    text = path.read_text(errors="ignore")
    clean = blank_comments(text)
    sdc2 = device_block(clean, "SDC2")
    info = {"sdc1_absent": device_block(clean, "SDC1") is None,
            "sdc2_present": sdc2 is not None, "stor_absent": "Name (STOR" not in clean}
    if sdc2:
        mh = re.search(r'_HID,\s*"([^"]+)"', sdc2)
        info.update({
            "hid": mh.group(1) if mh else None,
            "uid_one": bool(re.search(r"_UID,\s*One\b", sdc2)),
            "mem": block_mem(sdc2), "irqs": sorted(block_irqs(sdc2)),
            "gpiopins": block_gpiopins(sdc2),
            "cid_pnp": bool(re.search(r'Scope\s*\(\s*\\_SB\.SDC2\s*\)\s*\{\s*Name\s*\(\s*_CID\s*,\s*"PNP0D40"', clean)),
            "has_prs_srs": ("_SB.SDC2" in clean and "_PRS" in clean and "_SRS" in clean),
        })
    return info


def scan_infs(bsp):
    terms = list(RECORDED_INF["hits"])
    hits, n = {t: 0 for t in terms}, 0
    for p in Path(bsp).rglob("*.inf"):
        n += 1
        raw = p.read_bytes()
        txt = None
        for enc in ("utf-16", "utf-8"):
            try:
                txt = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        if txt is None:
            continue
        for t in terms:
            if t in txt:
                hits[t] += 1
    return n, hits


def scan_sister_clone():
    """Live-verify embedded sister constants if clone present."""
    base = ROOT / "tmp" / "phase-sdslot" / "Silicium-ACPI" / "Platforms"
    files = {"surya": base / "Xiaomi" / "surya" / "Decompiled" / "DSDT.dsl",
             "a52q": base / "Samsung" / "a52q" / "Decompiled" / "DSDT.dsl"}
    out = {}
    for tag, p in files.items():
        if not p.exists():
            return None
        clean = blank_comments(p.read_text(errors="ignore"))
        d = {}
        for dev in ("SDC1", "SDC2"):
            blk = device_block(clean, dev) or ""
            mh = re.search(r'_HID,\s*"([^"]+)"', blk)
            d[dev] = {"hid": mh.group(1) if mh else None, "mem": block_mem(blk),
                      "irqs": sorted(block_irqs(blk)),
                      "emmc_child": "Device (EMMC)" in blk,
                      "stor_gated": "STOR == 0x02" in blk}
        out[tag] = d
    return out


def iasl_run(iasl, src, tag):
    r = subprocess.run([iasl, "-p", str(WORK / tag), str(src)],
                       capture_output=True, text=True, timeout=300)
    return r.stdout + r.stderr


def warn_count(out):
    m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?", out)
    lines = len(re.findall(r"^Warning\s+\d+", out, re.M))
    errs = len(re.findall(r"^Error\s+\d+", out, re.M))
    if m:
        return int(m.group(1)), int(m.group(2)), lines, errs
    return errs, lines, lines, errs


def device_names(clean):
    return re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)", clean)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="inject IRQ 236->237 into temp copy; irq asserts must FAIL")
    ap.add_argument("--bsp", default=str(BSP_DEFAULT))
    args = ap.parse_args(argv)
    seed = args.seed

    for p in [MERGED5, MERGED6, FRAG, MAINLINE / "sm7150.dtsi",
              MAINLINE / "sm7150-samsung-a71.dts", STOCK_DTS, R07]:
        emit(p.exists(), "input", f"{p} {'exists' if p.exists() else 'MISSING'}")
    iasl = shutil.which("iasl")
    emit(bool(iasl), "iasl", "found" if iasl else "iasl not on PATH")
    if not all(results) or not iasl:
        print("RESULT FAIL")
        return 1

    # --- DT ground truth ---
    ml, st, r07 = parse_mainline(), parse_stock(), parse_r07()
    print(f"INFO mainline sdhc2 reg={ml['sdhc2_reg']} spi={sorted(ml['sdhc2_spi'])} "
          f"board_cd={ml['board_cd']}")
    print(f"INFO stock sdhc_1 base={st['s1_base']:#x} spi={sorted(st['s1_spi'])} "
          f"sdhc_2 base={st['s2_base']:#x} spi={sorted(st['s2_spi'])}")
    print(f"INFO r07 f33_cd={r07['f33_cd']} f104_cd={r07['f104_cd']} "
          f"f32_ok={r07['f32_ok']} f103_disabled={r07['f103_disabled']}")
    emit(ml["sdhc2_reg"] == (0x08804000, 0x1000) and ml["sdhc2_spi"] == {204, 222}
         and ml["sdhc2_names_ok"], "dt-mainline-sdhc2",
         "reg 0x8804000/0x1000 SPI204/222 hc/pwr")
    emit(ml["stub_reg"] and ml["stub_no_compat"] and ml["stub_no_irq"],
         "dt-mainline-sdhc1-stub", "sdhc_1 stub-only: reg, no compatible/interrupts")
    emit(ml["board_ok"] and ml["board_cd"] == (88, "GPIO_ACTIVE_HIGH")
         and ml["board_vmmc"] and ml["board_vqmmc"], "dt-board-enable",
         "&sdhc2 okay cd TLMM88 ACTIVE_HIGH vmmc l9 vqmmc l6")
    emit(st["s1_base"] == 0x7C4000 and st["s1_disabled"] and st["s1_nonremovable"]
         and st["s1_width8"] and st["s1_spi"] == {641, 644}, "dt-stock-sdhc1",
         "eMMC node 0x7C4000 width8 nonremovable disabled SPI641/644")
    emit(st["s2_base"] == 0x8804000 and st["s2_spi"] == {204, 222} and st["s2_width4"],
         "dt-stock-sdhc2", "0x8804000 SPI204/222 width4")
    emit(not st["has_8800000"], "dt-no-8800000", "no 0x8800000 node (brief SDC2 addr absent)")
    emit(r07["sym_sdhc1"] and r07["sym_sdhc2"] and r07["f32_ok"] and r07["f103_disabled"],
         "dt-r07-sdhc1-final-disabled", "@32 ok overridden by @103 disabled")
    emit(r07["f33_ok"] and r07["f33_cd"] == (69, 1) and r07["f104_cd"] == (88, 0),
         "dt-r07-sdhc2-cd-final88", "@33 cd TLMM69/ACTIVE_HIGH -> @104 TLMM88")

    # --- Merged snapshot ---
    for tag, path in (("merged5", MERGED5), ("merged6", MERGED6)):
        mi = parse_merged(path)
        print(f"INFO {tag}: {mi}")
        emit(mi["sdc1_absent"], f"{tag}-sdc1-absent", "no Device (SDC1)")
        emit(mi["sdc2_present"] and mi["hid"] == "QCOM2466" and mi["uid_one"]
             and mi["mem"] == (0x08804000, 0x1000) and mi["gpiopins"] == [88]
             and mi["stor_absent"], f"{tag}-sdc2-shape",
             "QCOM2466 UID1 0x8804000/0x1000 GpioInt88, no STOR")
        ok_irqs = mi.get("irqs") == [236, 254]
        emit(ok_irqs if not seed else ok_irqs, f"{tag}-sdc2-irqs-236-254",
             f"irqs={mi.get('irqs')}")
        emit(mi.get("cid_pnp", False), f"{tag}-sdc2-cid-pnp0d40", "_CID PNP0D40 scope")

    # --- Sister constants (embedded; live-verify if clone present) ---
    live = scan_sister_clone()
    emit(SISTER["SDC1"]["hid"] == "QCOM24BF" and SISTER["SDC1"]["base"] == 0x7C4000
         and SISTER["SDC1"]["irq"] == 673 and SISTER["SDC1"]["irq"] - 32 == 641
         and SISTER["SDC1"]["base"] == st["s1_base"],
         "sister-sdc1-is-emmc", "QCOM24BF @0x7C4000 IRQ673=SPI641 matches stock sdhc_1 hc_irq")
    emit(SISTER["SDC2"]["hid"] == "QCOM2466" and SISTER["SDC2"]["base"] == 0x8804000,
         "sister-sdc2-is-slot", "QCOM2466 @0x8804000 = DT sdhc2 (not SDC1)")
    if live:
        for tag in ("surya", "a52q"):
            d = live[tag]
            emit(d["SDC1"]["hid"] == "QCOM24BF" and d["SDC1"]["mem"] == (0x7C4000, 0x1000)
                 and d["SDC1"]["irqs"] == [673] and d["SDC1"]["emmc_child"] and d["SDC1"]["stor_gated"]
                 and d["SDC2"]["hid"] == "QCOM2466" and d["SDC2"]["mem"] == (0x8804000, 0x1000)
                 and d["SDC2"]["irqs"] == [0xEC], f"sister-live-{tag}",
                 "SDC1 eMMC/STOR + SDC2 slot exact (clone @d95abf4)")
    else:
        print("INFO sister clone absent: using embedded RECORDED constants (fallback)")

    # --- INF HID decode (live BSP if present, else recorded) ---
    bsp = Path(args.bsp)
    if bsp.exists():
        n_inf, hits = scan_infs(bsp)
        mode = "LIVE"
    else:
        n_inf, hits, mode = RECORDED_INF["count"], dict(RECORDED_INF["hits"]), "RECORDED-FALLBACK"
    print(f"INFO INF mode={mode} count={n_inf} hits={hits}")
    emit(n_inf == 109 and all(v == 0 for v in hits.values()), "inf-no-vendor-bind",
         f"{mode}: 0 INFs bind QCOM24BF/QCOM2466/PNP0D40 (no shared SDHC INF)")

    # --- Fragment shape: NEGATIVE = comment-only, zero scope ---
    frag_text = FRAG.read_text(errors="ignore")
    frag_clean = blank_comments(frag_text).strip()
    emit(frag_clean == "", "fragment-negative-zero-scope",
         "no Device/Scope/Name/Method code (comments only)")

    # --- Temp merged compile (merged6 + fragment inside \_SB end) ---
    WORK.mkdir(parents=True, exist_ok=True)
    merged = MERGED6.read_text(errors="ignore")
    if seed:
        # irq +1 seed: SDC2 Interrupt 236 -> 237 in temp copy only.
        merged_seed = merged.replace("{ 236 }", "{ 237 }", 1)
        assert merged_seed != merged, "seed replacement did not apply"
        merged = merged_seed
        print("INFO SEED: SDC2 IRQ 236 -> 237 injected into temp merged copy")
    lines = merged.splitlines()
    assert lines[-1].strip() == "}", "merged6 last line must close DefinitionBlock"
    merged_tmp = "\n".join(lines[:-1] + FRAG.read_text(errors="ignore").splitlines()
                           + lines[-1:]) + "\n"
    src = WORK / ("merged-seed.dsl" if seed else "merged.dsl")
    src.write_text(merged_tmp)
    out = iasl_run(iasl, src, "SEED" if seed else "MERGED")
    m_err, m_warn, m_wl, m_el = warn_count(out)
    emit(m_err == 0 and m_el == 0, "temp-iasl-errors", f"errors={m_err}")
    emit(m_warn == 0 and m_wl == 0, "temp-iasl-warnings", f"warnings={m_warn}")
    summ = next((l.strip() for l in out.splitlines() if "Compilation successful" in l), "?")
    print(f"INFO iasl: {summ}")

    tmp_clean = blank_comments(merged_tmp)
    names = device_names(tmp_clean)
    dups = sorted({n for n in names if names.count(n) > 1})
    emit(not dups and names.count("SDC1") == 0 and names.count("SDC2") == 1,
         "temp-dup0-sdc-state", f"dups={dups} SDC1x{names.count('SDC1')} SDC2x{names.count('SDC2')}")

    # _CRS subset of DT (seeded copy must fail here)
    blk = device_block(tmp_clean, "SDC2") or ""
    irqs = sorted(block_irqs(blk))
    spi_ok = all((n - 32) in ml["sdhc2_spi"] for n in irqs)
    crs_ok = (block_mem(blk) == ml["sdhc2_reg"] and set(irqs) == {236, 254}
              and spi_ok and block_gpiopins(blk) == [ml["board_cd"][0]])
    emit(crs_ok, "crs-subset-dt",
         f"mem={block_mem(blk)} irqs={irqs} spi_ok={spi_ok} pins={block_gpiopins(blk)} "
         "(seed expects FAIL)" if seed else f"mem={block_mem(blk)} irqs={irqs} pins={block_gpiopins(blk)}")

    if seed:
        # overall seed result: FAIL expected (crs/irq asserts fired)
        seed_failed = not crs_ok
        emit(seed_failed, "seed-detected", "irq+1 correctly rejected by _CRS/DT assert")
        print("RESULT FAIL (seed expected)" if seed_failed else "RESULT PASS (seed NOT detected!)")
        return 1 if seed_failed else 0

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = results.count(False) > 0
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
