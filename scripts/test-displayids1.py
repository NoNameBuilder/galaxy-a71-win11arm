#!/usr/bin/env python3
"""DISPLAYIDS1 harness: live re-grep/re-count asserts vs DISPLAYIDS1-AUDIT.md actuals.
Stdlib only. Scratch only tmp/phase-displayids1/ (seed audit copy), self-cleaned+verified absent.
--seed flips DISPLAYIDS-PARTIAL->DISPLAYIDS-SEEDFLIP in tmp audit copy; token check FAILs rc1."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displayids1"
AUDIT = ROOT / "DISPLAYIDS1-AUDIT.md"
VENDOR = ROOT / "vendor/drivers"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
HAKIOS = pathlib.Path("/home/signalss/a71/hakios")
DTSI = pathlib.Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
A71DTS = pathlib.Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
fails = []

def ck(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" {detail}" if detail and not cond else ""))
    if not cond: fails.append(name)

def inf_text(p):
    b = p.read_bytes()
    return b.decode("utf-16", errors="replace") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", errors="replace")

def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)
    gone = not SCRATCH.exists()
    print(f"SCRATCH {'removed+absent' if gone else 'STILL-PRESENT'} {SCRATCH}")
    return gone

def main():
    if "--seed" in sys.argv or "--seed-only" in sys.argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-audit.md"
        seed.write_text(AUDIT.read_text(errors="ignore").replace("DISPLAYIDS-PARTIAL", "DISPLAYIDS-SEEDFLIP"), errors="ignore")
        ok = "DISPLAYIDS-PARTIAL" in seed.read_text(errors="ignore")
        print("SEED-ONLY token DISPLAYIDS-PARTIAL present in flipped copy: " + str(ok))
        print("SEED RESULT: " + ("PASS (unexpected)" if ok else "FAIL (expected: flipped verdict token)"))
        gone = cleanup()
        return 1 if (not ok and gone) else 0
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        # audit tokens (exact actuals phrasing in audit)
        a = AUDIT.read_text(errors="ignore")
        for tok in ["DISPLAYIDS-PARTIAL", "NO-ID-EVIDENCE", "GAP-DOD-ID", "GAP-CHILD-HID", "GAP-DXKM-ONDEVICE",
                    "0x00024321", "EVIDENCED-IN-STOCK-INF", "EVIDENCED-DTSI-ONLY", "INVENTED",
                    "S6E3FA9 ascii=0 utf16le=0", "110 INFs"]:
            ck(f"audit token {tok}", tok in a)
        # INF census live
        unis = [p for p in sorted(VENDOR.rglob("*")) if p.is_file() and p.suffix.lower() == ".inf"]
        ck("INF count 110", len(unis) == 110, f"n={len(unis)}")
        qcdx = VENDOR / "Drivers/Graphics/DXKM/qcdx7150.inf"
        qt = inf_text(qcdx)
        hwids = ["ACPI\\QCOM143A", "ACPI\\VEN_QCOM&DEV_143A", "DEV_143A&REV_0D13", "DEV_143A&REV_0912",
                 "SUBSYS_IDP07150", "SUBSYS_SEC07150", "SUBSYS_IDPA7150"]
        ck("qcdx 7 model HWIDs", all(h in qt for h in hwids))
        ck("qcdx ACPI model lines ==7", sum(1 for l in qt.splitlines() if "ACPI\\" in l) == 7)
        disp = [str(p.relative_to(VENDOR)) for p in unis if re.search(r"^\s*Class\s*=\s*Display", inf_text(p), re.M)]
        ck("only Display INF is qcdx", disp == ["Drivers/Graphics/DXKM/qcdx7150.inf"], str(disp))
        for tok in ["MDP", "DSI", "PANEL", "DISP", "MDSS", "DPU"]:
            n = sum(1 for p in unis for l in inf_text(p).splitlines() if tok in l and "ACPI\\" in l)
            ck(f"INF ACPI model lines tok {tok} ==0", n == 0, f"n={n}")
        ck("no INF S6E3FA9/AMB667", all("S6E3FA9" not in inf_text(p) and "AMB667" not in inf_text(p) for p in unis))
        # _DOD sweeps live
        m9 = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
        ck("merged9 _DOD Zero stub", "Name (_DOD, Package (0x01) { Zero })" in m9)
        dod_vals = []
        for p in sorted(UEFI.rglob("*")):
            if p.is_file() and p.suffix.lower() in (".dsl", ".asl"):
                ls = p.read_text(errors="ignore").splitlines()
                for i, l in enumerate(ls):
                    if "_DOD" in l and "Name" in l:
                        dod_vals.append(ls[i + 2].strip() if i + 2 < len(ls) else "?")
        ck("_DOD uefi dsl/asl hits ==18", len(dod_vals) == 18, f"n={len(dod_vals)} {dod_vals[:3]}")
        ck("_DOD all values 0x00024321", all(v == "0x00024321" for v in dod_vals), str(dod_vals))
        for root, exts, label in [(UEFI, (".c", ".h", ".inc", ".dsc"), "uefi C/H"),
                                  (HAKIOS, (".c", ".h", ".inc"), "hakios C/H")]:
            n = sum(1 for p in root.rglob("*") if p.is_file() and p.suffix.lower() in exts and b"_DOD" in p.read_bytes())
            ck(f"_DOD {label} files ==0", n == 0, f"n={n}")
        # DTSI compatibles exact lines
        dl = DTSI.read_text(errors="ignore").splitlines()
        ck("dtsi mdss :1993", 'compatible = "qcom,sm7150-mdss"' in dl[1992])
        ck("dtsi dpu :2016", 'compatible = "qcom,sm7150-dpu"' in dl[2015])
        ck("dtsi dsi-ctrl :2178-79", "qcom,sm7150-dsi-ctrl" in dl[2177] and "qcom,mdss-dsi-ctrl" in dl[2178])
        ck("dtsi phy :2243", 'compatible = "qcom,dsi-phy-10nm"' in dl[2242])
        al = A71DTS.read_text(errors="ignore").splitlines()
        ck("a71 panel :2206", 'compatible = "samsung,s6e3fa9-amb667um06"' in al[2205])
        # DXKM binary counts exact actuals
        b = (VENDOR / "Drivers/Graphics/DXKM/qcdxkm7150.sys").read_bytes()
        exp = {"PNP": (0, 0), "QCOM": (2, 9), "S6E3FA9": (0, 0), "AMB667": (0, 0), "AMB667UM06": (0, 0),
               "NT36672": (0, 0), "ANA6705": (0, 0), "DSI": (105, 3), "mdss": (65, 0), "MDP": (5, 0),
               "VEN_QCOM": (0, 1), "DEV_143A": (0, 0), "SEC07150": (0, 0)}
        for pat, (ea, eu) in exp.items():
            ga, gu = b.count(pat.encode()), b.count(pat.encode("utf-16-le"))
            ck(f"DXKM {pat} ascii={ea} utf16le={eu}", (ga, gu) == (ea, eu), f"got {ga}/{gu}")
        ck("DXKM .sys size 2875504", len(b) == 2875504)
        ck("qcdx7150.cat present", (VENDOR / "Drivers/Graphics/DXKM/qcdx7150.cat").exists())
    finally:
        gone = cleanup()
    ck("scratch absent post-run", gone)
    print("RESULT " + ("PASS" if not fails else f"FAIL {fails}"))
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
