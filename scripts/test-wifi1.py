#!/usr/bin/env python3
"""WIFI1 harness: merged9 checker rc0 + wifi-token asserts (ACPI/INF/FW/dtsi/Mu-tree/audit).
Stdlib only, nice -n 10, <=60s/run. Scratch tmp/phase-wifi1/ self-cleaned (all paths).
Seed: --seed flips QCOM141E->QCOM9999 in a tmp copy of the DSL -> FAIL rc1 (expected)."""
import hashlib, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WIFI1-AUDIT.md"
M9D = ROOT / "acpi" / "merged9" / "a71-merged9.dsl"
M9A = ROOT / "acpi" / "merged9" / "a71-merged9.aml"
CHECKER = ROOT / "scripts" / "check-acpi.py"
SCRATCH = ROOT / "tmp" / "phase-wifi1"
WLAN_DIR = ROOT / "vendor" / "drivers" / "Drivers" / "WLAN"
QCSUBSYS_INF = ROOT / "vendor" / "drivers" / "Drivers" / "Subsystems" / "CombinedSubsystem" / "qcsubsys7150.inf"
QCPIL_EXT = ROOT / "vendor" / "drivers" / "Extensions" / "HexagonLoader" / "qcpilEXT7150.inf"
STOCK_DTS = pathlib.Path("/home/signalss/a71-mainline/stock-a71.dts")
MAINLINE_DTSI = pathlib.Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
BOARD_DTS = pathlib.Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
MU_TREE = pathlib.Path("/home/signalss/a71/uefi")
A71PKG = MU_TREE / "Platforms" / "Samsung" / "a71Pkg"
M9D_SHA = "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"
M9A_SHA = "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc"
FAILURES = []

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def cleanup(): shutil.rmtree(SCRATCH, ignore_errors=True)
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def decode(raw):
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff") or b"\x00" in raw[:64]:
        return raw.decode("utf-16le", errors="ignore")
    return raw.decode("utf-8", errors="ignore")
def read_inf(p): return decode(p.read_bytes()) if p.is_file() else ""

DSL_NEED = ['Name (PSUB, "SEC07150")', "Device (AMSS)", 'Name (_HID, "QCOM141E")',
            "Device (QWLN)", "Memory32Fixed (ReadWrite, 0x18800000, 0x00800000)",
            "Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)",
            "Device (PILC)", '"QCOM14DF"']
DSL_ABSENT = ['Name (_HID, "QCOM142B")', "Device (WLAN)", "Device (WIFI)"]

def dsl_missing(text):
    miss = [t for t in DSL_NEED if t not in text]
    bad = [t for t in DSL_ABSENT if t in text]
    return miss, bad

def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            seed_dir = SCRATCH / "seed"
            seed_dir.mkdir(parents=True, exist_ok=True)
            flipped = seed_dir / "a71-merged9-seedbad.dsl"
            text = M9D.read_text(errors="ignore").replace("QCOM141E", "QCOM9999")
            flipped.write_text(text)
            miss, bad = dsl_missing(flipped.read_text(errors="ignore"))
            detected = bool(miss or bad)
            print(f"SEED FLIP QCOM141E->QCOM9999 in tmp copy: missing={miss} forbidden={bad}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if detected else "PASS (UNEXPECTED, flip missed)"))
            return 1 if detected else 0

        # --- pins ---
        check(M9D.is_file() and sha(M9D) == M9D_SHA, f"merged9 DSL sha pin {M9D_SHA[:12]}")
        check(M9A.is_file() and sha(M9A) == M9A_SHA, f"merged9 AML sha pin {M9A_SHA[:12]}")

        # --- checker merged9 rc0 ---
        r = subprocess.run(["nice", "-n", "10", sys.executable, str(CHECKER), str(M9D)],
                           cwd=ROOT, capture_output=True, text=True, timeout=50)
        out = (r.stdout or "") + (r.stderr or "")
        summ = [l for l in out.splitlines() if l.startswith("SUMMARY")]
        print(f"checker rc={r.returncode} {summ[:1]}")
        check(r.returncode == 0 and "SUMMARY pass=74 fail=0 warn=38" in out, "checker merged9 rc0 SUMMARY pass=74 fail=0 warn=38")

        # --- DSL wifi tokens ---
        text = M9D.read_text(errors="ignore")
        miss, bad = dsl_missing(text)
        check(not miss, f"merged9 DSL wifi tokens present (missing={miss})")
        check(not bad, f"merged9 DSL no ACPI WLAN scope by design (forbidden={bad})")

        # --- INF binds (UTF-16 vendor INFs) ---
        wlan_inf = read_inf(WLAN_DIR / "qcwlan7150.inf")
        plain = any(l.rstrip().endswith("QCMS\\VEN_QCOM&DEV_142B") for l in wlan_inf.splitlines())
        sec_n = wlan_inf.count("QCMS\\VEN_QCOM&DEV_142B&SUBSYS_SEC07150")
        check(plain, "qcwlan7150.inf plain QCMS\\VEN_QCOM&DEV_142B line")
        check(sec_n >= 2, f"qcwlan7150.inf SUBSYS_SEC07150 lines >=2 (n={sec_n})")
        check("WLANMDSP.MBN" in wlan_inf and "bdwlan.bin" in wlan_inf, "qcwlan7150.inf FW tokens WLANMDSP.MBN+bdwlan.bin")

        sub_inf = read_inf(QCSUBSYS_INF)
        child_n = sub_inf.count('"QCOM142B"')
        check(child_n >= 2, f"qcsubsys7150.inf registry _HID QCOM142B child (n={child_n})")
        check("WlanPathMapping" in sub_inf and "wlanmdsp.mbn" in sub_inf.lower(), "qcsubsys7150.inf WlanPathMapping remote wlanmdsp.mbn")

        pil_ext = read_inf(QCPIL_EXT)
        check("SubsystemLoad\\WCNSS" in pil_ext and "0x00180000" in pil_ext, "qcpilEXT7150.inf SubsystemLoad\\WCNSS 0x00180000")

        # --- staged firmware ---
        for nm, sz in (("WLANMDSP.MBN", 3983056), ("bdwlan.bin", 26328)):
            p = WLAN_DIR / nm
            check(p.is_file() and p.stat().st_size == sz, f"staged {nm} size={sz}")
        check(not (WLAN_DIR / "regdb.bin").is_file(), "regdb.bin NOT staged in Drivers/WLAN (named gap)")

        # --- stock/mainline dtsi evidence ---
        stock = STOCK_DTS.read_text(errors="ignore") if STOCK_DTS.is_file() else ""
        check("qcom,icnss@18800000" in stock and "wlan_msa_region@97500000" in stock and "qca,wcn3990" in stock,
              "stock DTS icnss@18800000 + wlan_msa_region@97500000 + qca,wcn3990")
        dtsi = MAINLINE_DTSI.read_text(errors="ignore") if MAINLINE_DTSI.is_file() else ""
        check("qcom,wcn3990-wifi" in dtsi and "wifi@18800000" in dtsi, "mainline sm7150.dtsi qcom,wcn3990-wifi wifi@18800000")
        board = BOARD_DTS.read_text(errors="ignore") if BOARD_DTS.is_file() else ""
        check("&wifi {" in board, "board DTS &wifi enable block")

        # --- Mu-Silicium pre-OS: no wifi DXE in a71Pkg (reservation is build-patch only) ---
        check(A71PKG.is_dir(), "a71Pkg tree present")
        wifi_names = []
        if A71PKG.is_dir():
            for p in A71PKG.rglob("*"):
                if any(k in p.name.lower() for k in ("wifi", "wlan", "wcn")):
                    wifi_names.append(str(p))
        check(not wifi_names, f"a71Pkg no wifi/wlan/wcn filenames (found={wifi_names[:3]})")
        memmap = A71PKG / "Library" / "MemoryMapLib" / "MemoryMapLib.c"
        mm = memmap.read_text(errors="ignore") if memmap.is_file() else ""
        check('"DXE Heap", 0x97700000' in mm, "a71Pkg MemoryMapLib.c live DXE Heap token (MSA carve is build-patch)")

        # --- audit tokens ---
        audit = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
        for tok in ("WIFI-BLOCKED-PIL", "QCOM142B", "QCOM141E", "WLANMDSP.MBN", "0x9A700000",
                    "0x18800000", "SEC07150", "qcom,wcn3990-wifi", "ath10k_snoc", "bdwlan"):
            check(tok in audit, f"audit token {tok}")

        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)")
            return 1
        print("HARNESS_PASS")
        return 0
    finally:
        cleanup()

if __name__ == "__main__":
    sys.exit(main())
