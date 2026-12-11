#!/usr/bin/env python3
"""UFS0/SDC2 SMMU stream-ID harness (stdlib only).

Scope: UFS0 (0x1d84000) + SDC2/sdhc2 (0x8804000) only. Reuses
scripts/test-smmu-iort.py parse_dts (imported read-only) for DT iommus
tuples, plus a node-span scan (brace counting) to prove presence/absence
of an iommus property inside each ufs/sdhci node (the imported parser
only returns nodes that HAVE iommus).

IORT method (stated): regex on ASL/DSL source text. Finds
`Device Name : "\\_SB.UFS0"` / `"\\_SB.SDC2"`, then collects following
`Input base : X` / `Output Base : Y` pairs until the next Device Name /
Type node. Works on the pristine Decompiled/IORT.dsl comment dump and
on acpi/moorea-fixed/IORT.asl (same field format). This is NOT a table
decode; the structural decode is scripts/test-smmu-iort.py's job.

Winner set (verdict, see acpi/UFS-SDC-SMMU-AUDIT.md): mainline DT and
stock DT both carry NO iommus for either device, so the prestigious
packaged EDK2 IORT allocation is the only evidence and is kept as-is
(packaged-unresolved, TRUST-IORT-as-is). Harness asserts the (patched
temp) IORT SIDs == WINNERS below.

Exit: 0 PASS, 1 SID mismatch, 2 parse/IO failure.
"""
import argparse
import importlib.util
import pathlib
import re
import sys

WINNERS = {  # device -> {input_base: sid}
    "UFS0": {0x81030000: 0xA0},
    "SDC2": {0x86030000: 0x80, 0x86030001: 0x60},
}
DEV_PAT = re.compile(r"(ufs|sdhc)", re.I)


def load_parse_dts():
    here = pathlib.Path(__file__).resolve().parent
    for cand in (here / "test-smmu-iort.py", pathlib.Path("scripts/test-smmu-iort.py")):
        if cand.exists():
            spec = importlib.util.spec_from_file_location("smmu_harness", cand)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod.parse_dts
    raise FileNotFoundError("scripts/test-smmu-iort.py not found (needed for parse_dts reuse)")


def node_spans(lines):
    """Yield (header_line_idx0, end_idx0, header_text, segment_text) for
    nodes whose header matches DEV_PAT. Brace-count span from header."""
    out = []
    for i, line in enumerate(lines):
        if "{" not in line or not DEV_PAT.search(line):
            continue
        depth, j = 0, i
        started = False
        while j < len(lines):
            depth += lines[j].count("{") - lines[j].count("}")
            if "{" in lines[j]:
                started = True
            if started and depth <= 0:
                break
            j += 1
        out.append((i, min(j, len(lines) - 1), line.strip(), "\n".join(lines[i:j + 1])))
    return out


def scan_dt(path, parse_dts):
    p = pathlib.Path(path)
    if not p.exists():
        raise FileNotFoundError(f"DTS not found: {path}")
    lines = p.read_text(errors="ignore").splitlines()
    tuples, _ = parse_dts(p)
    mine = [t for t in tuples if DEV_PAT.search(t["node"]) or DEV_PAT.search(" ".join(t["labels"]))
            or DEV_PAT.search(t["path"])]
    spans = []
    for a, b, hdr, seg in node_spans(lines):
        m = re.search(r"iommus\s*=\s*<([^>]*)>", seg)
        spans.append({"file": str(p), "line": a + 1, "end": b + 1, "header": hdr,
                      "iommus": m.group(1).strip() if m else None})
    return {"file": str(p), "tuples": mine, "spans": spans, "total_iommus": len(tuples)}


def parse_iort_asl(path):
    p = pathlib.Path(path)
    if not p.exists():
        raise FileNotFoundError(f"IORT ASL not found: {path}")
    text = p.read_text(errors="ignore")
    result = {}
    for dev in WINNERS:
        m = re.search(r'Device Name\s*:\s*"\\_SB\.' + dev + r'"', text)
        if not m:
            result[dev] = {}
            continue
        window = text[m.end():m.end() + 4000]
        stop = re.search(r'Device Name\s*:', window)
        if stop:
            window = window[:stop.start()]
        pairs = {}
        for ib, ob in re.findall(r"Input base\s*:\s*([0-9A-Fa-f]+).*?Output Base\s*:\s*([0-9A-Fa-f]+)",
                                 window, re.S):
            pairs[int(ib, 16)] = int(ob, 16)
        result[dev] = pairs
    return result


def verdict(main_sids, stock_sids, iort_sids):
    if main_sids and main_sids == stock_sids == iort_sids:
        return "MATCH"
    if stock_sids and iort_sids == stock_sids and main_sids < stock_sids:
        return "DT-COLLAPSED (IORT+stock agree, mainline subset)"
    if stock_sids and not main_sids and not iort_sids:
        return "STOCK-ONLY"
    if main_sids and not stock_sids and not iort_sids:
        return "MAINLINE-ONLY"
    if iort_sids and not main_sids and not stock_sids:
        return "packaged-unresolved (TRUST-IORT-as-is)"
    if main_sids == stock_sids == iort_sids:
        return "MATCH"
    return "packaged-unresolved (mixed; see table)"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mainline-dts", action="append", dest="mainline",
                    help="mainline DTS (repeatable)")
    ap.add_argument("--stock-dts", action="append", dest="stock",
                    help="stock/downstream DTS (repeatable)")
    ap.add_argument("--iort-asl", help="IORT ASL/DSL source (regex parse); "
                    "default: patched temp copy, else moorea-fixed, else pristine Decompiled")
    args = ap.parse_args(argv)

    mainline_files = args.mainline or [
        "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
        "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts",
    ]
    stock_files = args.stock or [
        "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi",
        "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts",
    ]
    try:
        parse_dts = load_parse_dts()
        main_scans = [scan_dt(f, parse_dts) for f in mainline_files]
        stock_scans = [scan_dt(f, parse_dts) for f in stock_files]
    except Exception as e:
        print(f"FAIL parse-dt {e}")
        return 2

    iort_path = args.iort_asl
    if not iort_path:
        for c in ("tmp/phase-ufssdc/patched/IORT.asl", "acpi/moorea-fixed/IORT.asl",
                  "tmp/phase-ufssdc/Silicium-ACPI/Silicon/Qualcomm/Moorea/Decompiled/IORT.dsl"):
            if pathlib.Path(c).exists():
                iort_path = c
                break
    try:
        iort = parse_iort_asl(iort_path) if iort_path else (_ for _ in ()).throw(FileNotFoundError("no IORT ASL found"))
    except Exception as e:
        print(f"FAIL parse-iort {e}")
        return 2
    print(f"PASS parse iort-asl (regex DeviceName/Input/Output) {iort_path}")

    def sids(scans):
        s = set()
        dev = {}
        for sc in scans:
            for t in sc["tuples"]:
                if t["sid"] is not None:
                    s.add(t["sid"])
        return s

    # Per-device DT SID sets: attribute tuples by node span device kind.
    def dev_sids(scans):
        ufs, sdc = set(), set()
        for sc in scans:
            for sp in sc["spans"]:
                if not sp["iommus"]:
                    continue
                toks = sp["iommus"].split()
                sid = None
                # <&label SID mask> form in source DTS
                m = re.search(r"&\w+\s+(0[xX][0-9A-Fa-f]+|\d+)", sp["iommus"])
                if m:
                    sid = int(m.group(1), 0)
                if sid is None:
                    continue
                if re.search(r"ufs", sp["header"], re.I):
                    ufs.add(sid)
                elif re.search(r"sdhc|sdhci", sp["header"], re.I):
                    sdc.add(sid)
            for t in sc["tuples"]:
                if t["sid"] is None:
                    continue
                blob = t["node"] + " " + " ".join(t["labels"])
                if re.search(r"ufs", blob, re.I):
                    ufs.add(t["sid"])
                elif DEV_PAT.search(blob):
                    sdc.add(t["sid"])
        return ufs, sdc

    m_ufs, m_sdc = dev_sids(main_scans)
    s_ufs, s_sdc = dev_sids(stock_scans)

    print("== DT node spans (ufs/sdhc) ==")
    for tag, scans in (("mainline", main_scans), ("stock", stock_scans)):
        for sc in scans:
            for sp in sc["spans"]:
                print(f"INFO {tag} {pathlib.Path(sp['file']).name}:{sp['line']}-{sp['end']} "
                      f"{sp['header'][:70]} iommus={sp['iommus'] if sp['iommus'] else 'ABSENT'}")
            if not sc["spans"]:
                print(f"INFO {tag} {pathlib.Path(sc['file']).name} no-ufs-sdhc-node-headers total-iommus-tuples={sc['total_iommus']}")

    print("== per-SID verdict table ==")
    print(f"{'device':8} {'input':10} {'mainline':22} {'stock':22} {'iort':10} verdict")
    fail = False
    for dev, main_set, stock_set in (("UFS0", m_ufs, s_ufs), ("SDC2", m_sdc, s_sdc)):
        iort_map = iort.get(dev, {})
        iort_set = set(iort_map.values())
        all_sids = main_set | stock_set | iort_set
        if not all_sids:
            print(f"{dev:8} {'-':10} {'(none)':22} {'(none)':22} {'(none)':10} NO-EVIDENCE")
            fail = True
            continue
        for sid in sorted(all_sids):
            ms = {sid} & main_set
            ss = {sid} & stock_set
            is_ = {sid} & iort_set
            v = verdict(ms, ss, is_)
            # per-SID verdict: collapse semantics applied per SID
            if ms and ss and is_:
                v = "MATCH"
            elif ss and is_ and not ms:
                v = "DT-COLLAPSED (IORT+stock agree, mainline subset)"
            elif ss and not ms and not is_:
                v = "STOCK-ONLY"
            elif ms and not ss and not is_:
                v = "MAINLINE-ONLY"
            elif is_ and not ms and not ss:
                v = "packaged-unresolved (TRUST-IORT-as-is)"
            inp = next((i for i, o in iort_map.items() if o == sid), None)
            print(f"{dev:8} {hex(inp) if inp is not None else '-':10} "
                  f"{','.join(hex(x) for x in sorted(ms)) or '(absent)':22} "
                  f"{','.join(hex(x) for x in sorted(ss)) or '(absent)':22} "
                  f"{hex(sid) if is_ else '(absent)':10} {v}")

    print("== winner assertion (patched IORT == WINNERS) ==")
    for dev, want in WINNERS.items():
        got = iort.get(dev, {})
        status = "PASS" if got == want else "FAIL"
        if got != want:
            fail = True
        print(f"{status} {dev} got={ {hex(k): hex(v) for k, v in sorted(got.items())} } "
              f"want={ {hex(k): hex(v) for k, v in sorted(want.items())} }")

    if fail:
        print("RESULT FAIL")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
