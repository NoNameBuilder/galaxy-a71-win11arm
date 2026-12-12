#!/usr/bin/env python3
"""DISPLAYLANE4 harness: live re-grep asserts for DISPLAYLANE4-AUDIT.md.
Stdlib only. Scratch tmp/phase-displaylane4/ self-cleaned + verified absent.
--seed flips verdict token in a scratch copy -> FAIL rc1 (expected).
"""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-displaylane4"
AUDIT = ROOT / "DISPLAYLANE4-AUDIT.md"
VERDICT = "DISPLAYLANE4-SURYA-DRIFT-DOD1ELEM-DXKM3SVC-DATNOSVC"
DXKM_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
HAKIOS = "/home/signalss/a71/hakios"
UEFI = "/home/signalss/a71/uefi"
SILICIUM = "/home/signalss/a71/uefi/Silicium-ACPI"
SURYA_DSL = Path(SILICIUM) / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
SURYA_AML = Path(SILICIUM) / "Platforms/Xiaomi/surya/DSDT.aml"
BIN_QCOMP = "/home/signalss/a71/uefi/Binaries/a71/QcomPkg"
SIL_QCOMP = "/home/signalss/a71/uefi/Silicon/Qualcomm/QcomPkg"
MOOREA = "/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg"
EXC = {".git", "Build"}
ACPI_EXT = {".asl", ".dsl", ".aml", ".asi"}

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)

def sha256(data): return hashlib.sha256(data).hexdigest()
def read_lines(p): return Path(p).read_text(encoding="utf-8", errors="replace").splitlines()

def walk_files(root):
    out = []
    for dp, ds, fs in os.walk(root):
        ds[:] = [d for d in ds if d not in EXC]
        for f in fs:
            out.append(Path(dp, f))
    return out

def acpi_split(files):
    ac = [p for p in files if p.suffix.lower() in ACPI_EXT]
    text = [p for p in ac if p.suffix.lower() in (".asl", ".dsl")]
    aml = [p for p in ac if p.suffix.lower() == ".aml"]
    return ac, text, aml

def qcom_text_hits(text_files):
    hits = []
    for p in text_files:
        for i, l in enumerate(read_lines(p), 1):
            if "QCOM143A" in l:
                hits.append((str(p), i, l.strip()))
    return hits

def qcom_byte_files(files, cap=10_000_000):
    hits = []
    for p in files:
        try:
            if p.stat().st_size < cap and b"QCOM143A" in p.read_bytes():
                hits.append(str(p))
        except OSError:
            pass
    return hits

def dod_text_blocks(text_files):
    blocks = []
    for p in text_files:
        L = read_lines(p)
        for i, l in enumerate(L):
            m = re.search(r"Name \(_DOD, Package \((0x01|One)\)", l)
            if m and i + 2 < len(L):
                blocks.append((str(p), i + 1, m.group(1), L[i + 1].strip(), L[i + 2].strip()))
    return blocks

def dod_aml_scan(aml_files):
    occ = []  # (path, offset, tail bytes)
    for p in aml_files:
        b = p.read_bytes()
        i = 0
        while True:
            k = b.find(b"_DOD", i)
            if k < 0:
                break
            occ.append((str(p), k, b[k + 4:k + 12]))
            i = k + 4
    return occ

def find_all(b, needle):
    out, i = [], 0
    while True:
        j = b.find(needle, i)
        if j < 0:
            break
        out.append(j)
        i = j + 1
    return out

def utf16_run_at(b, off):
    j = off
    while j + 1 < len(b) and 32 <= b[j] <= 126 and b[j + 1] == 0:
        j += 2
    return b[off:j].decode("utf-16le")

def window_runs(b, lo, hi):
    out = []
    i = lo if lo % 2 == 0 else lo + 1
    while i < hi - 1:
        if 32 <= b[i] <= 126 and b[i + 1] == 0:
            j = i
            while j < hi - 1 and 32 <= b[j] <= 126 and b[j + 1] == 0:
                j += 2
            if (j - i) // 2 >= 4:
                out.append((i, "U", b[i:j].decode("utf-16le")))
            i = j
        else:
            i += 2
    i = lo
    while i < hi:
        if 32 <= b[i] <= 126:
            j = i
            while j < hi and 32 <= b[j] <= 126:
                j += 1
            if j - i >= 4:
                out.append((i, "A", b[i:j].decode()))
            i = j
        else:
            i += 1
    return sorted(out)

def main():
    seed = "--seed" in sys.argv
    audit_path = AUDIT
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = AUDIT.read_text(encoding="utf-8", errors="replace").replace(VERDICT, "DISPLAYLANE4-SEEDFLIP")
            audit_path = SCRATCH / "DISPLAYLANE4-AUDIT.md"
            audit_path.write_text(flipped, encoding="utf-8")
            print(f"SEED audit copy -> {audit_path}")
        audit = audit_path.read_text(encoding="utf-8", errors="replace")

        for tok in [VERDICT, "HAKIOS_TOTAL=1819", "HAKIOS_ACPIEXT=0", "HAKIOS_QCOM_BYTES=0", "HAKIOS_DOD_TEXT=0",
                    "SILICIUM_TOTAL=461", "SILICIUM_ACPIEXT=373", "SILICIUM_TEXT=185", "SILICIUM_AML=188",
                    "SILICIUM_QCOM_TEXT=1", "SILICIUM_QCOM_AML=1", "UEFI_TOTAL=19064", "UEFI_ACPIEXT=384",
                    "UEFI_TEXT=195", "UEFI_AML=188", "BIN_QCOMP_TOTAL=126", "SILICON_QCOMP_TOTAL=83",
                    "MOOREAPKG_TOTAL=7", "QCOMP_ACPIEXT=0", "QCOMP_QCOM_BYTES=0",
                    "SURYA_SPAN=30018-39016", "SURYA_HID_LINE=30020", "SURYA_DEP_LINE=30033", "SURYA_CRS_LINE=30046",
                    "SURYA_DOD_LINE=38609", "SURYA_CRS_MEM=10", "SURYA_CRS_IRQ=3", "SURYA_CRS_GPIO=1", "SURYA_DEP_COUNT=10",
                    "MERGED9_SPAN=994-1047", "MERGED9_DOD_LINE=1046",
                    "SIL_DOD_TEXTBLOCKS=18", "SIL_DOD_AMLOCC=19", "SIL_DOD_GT1=0", "PROJ_DOD_TEXTBLOCKS=4",
                    "PROJ_DOD_AMLOCC=1", "DOD_GT1_TOTAL=0",
                    "DXKM_SIZE=2875504", "DXKM_SHA=" + DXKM_SHA, "DAT_HITS=2", "PROXY_HIT=0x18a7c0",
                    "PANEL_HIT=0x18b270", "BRIDGE_HIT=0x18b330", "WIN_DAT_TOTAL=10", "WIN_PROXY_TOTAL=12",
                    "WIN_PANEL_TOTAL=31", "WIN_BRIDGE_TOTAL=23", "WIN_PANEL_QUOTED=25",
                    "REG_PANEL_OFF=0x18b3c0", "REG_BRIDGE_OFF=0x18b480", "REG_PROXY_OFF=0x12c0d8", "SERVICES_PREFIX_U=4",
                    "\\Registry\\Machine\\System\\CurrentControlSet\\Services\\paneldriver",
                    "\\Registry\\Machine\\System\\CurrentControlSet\\Services\\bridgedriver",
                    "\\Registry\\Machine\\System\\CurrentControlSet\\Services\\qcdispproxy",
                    "%ServiceName%;Qualcomm Display Proxy", "%ServiceName%;Qualcomm Display Panel Driver",
                    "%ServiceName%;Qualcomm Display Bridge Driver", "0x00024321", "MISSING SERVICE",
                    "tmp/phase-displaylane4/"]:
            check(tok in audit, f"audit token {tok!r}")
        if seed:
            check(VERDICT in audit, "seed verdict present (must FAIL)")

        # --- 1 tree scopes ---
        scopes = {}
        for name, root in [("hakios", HAKIOS), ("silicium", SILICIUM), ("uefi", UEFI),
                           ("bin_qcomp", BIN_QCOMP), ("sil_qcomp", SIL_QCOMP), ("moorea", MOOREA),
                           ("project", str(ROOT / "acpi"))]:
            files = walk_files(root)
            ac, text, aml = acpi_split(files)
            scopes[name] = (files, ac, text, aml)
        check(len(scopes["hakios"][0]) == 1819 and len(scopes["hakios"][1]) == 0, f"hakios total1819/acpi0 (got {len(scopes['hakios'][0])}/{len(scopes['hakios'][1])})")
        check(len(scopes["silicium"][0]) == 461 and len(scopes["silicium"][1]) == 373 and len(scopes["silicium"][2]) == 185 and len(scopes["silicium"][3]) == 188,
              f"silicium 461/373/185/188 (got {len(scopes['silicium'][0])}/{len(scopes['silicium'][1])}/{len(scopes['silicium'][2])}/{len(scopes['silicium'][3])})")
        check(len(scopes["uefi"][0]) == 19064 and len(scopes["uefi"][1]) == 384 and len(scopes["uefi"][2]) == 195 and len(scopes["uefi"][3]) == 188,
              f"uefi-root 19064/384/195/188 (got {len(scopes['uefi'][0])}/{len(scopes['uefi'][1])}/{len(scopes['uefi'][2])}/{len(scopes['uefi'][3])})")
        check(len(scopes["bin_qcomp"][0]) == 126 and len(scopes["sil_qcomp"][0]) == 83 and len(scopes["moorea"][0]) == 7,
              "qcomp subscopes 126/83/7")
        check(all(len(scopes[n][1]) == 0 for n in ("bin_qcomp", "sil_qcomp", "moorea")), "qcomp subscopes acpi-ext 0")
        check(len(scopes["project"][0]) == 350 and len(scopes["project"][1]) == 23, "project acpi 350/23")

        q_sil = qcom_text_hits(scopes["silicium"][2])
        check(len(q_sil) == 1 and q_sil[0][1] == 30020 and 'Name (_HID, "QCOM143A")' in q_sil[0][2], f"silicium QCOM text 1 @surya:30020 (got {q_sil[:2]})")
        check(len(qcom_text_hits(scopes["hakios"][2])) == 0, "hakios QCOM text 0")
        check(len(qcom_text_hits(scopes["uefi"][2])) == 1, "uefi-root QCOM text 1 (same surya line)")
        qbyte_sil = qcom_byte_files(scopes["silicium"][0])
        check(len(qbyte_sil) == 2 and str(SURYA_AML) in qbyte_sil and str(SURYA_DSL) in qbyte_sil, f"silicium QCOM byte files 2 (got {qbyte_sil})")
        check(SURYA_AML.read_bytes().find(b"QCOM143A") == 0x1a74e, "surya AML QCOM @0x1a74e")
        check(qcom_byte_files(scopes["hakios"][0]) == [], "hakios QCOM bytes x0 all files")
        for n in ("bin_qcomp", "sil_qcomp", "moorea"):
            check(qcom_byte_files(scopes[n][0]) == [], f"{n} QCOM bytes x0 all files")

        # --- surya GPU0 block + merged9 baseline ---
        S = read_lines(SURYA_DSL)
        depth, close_idx = 0, None
        for i in range(30017, len(S)):
            depth += S[i].count("{") - S[i].count("}")
            if i > 30017 and depth == 0:
                close_idx = i
                break
        check(S[30017].strip() == "Device (GPU0)" and close_idx == 39015 and S[39015].strip() == "}",
              f"surya GPU0 span 30018-39016 (close_idx={close_idx})")
        check(S[30019].strip() == 'Name (_HID, "QCOM143A")  // _HID: Hardware ID', "surya _HID :30020")
        check(S[30022].strip() == "Name (_CLS, 0x0003000000000000)  // _CLS: Class Code", "surya _CLS scalar :30023")
        check(S[30026].strip().startswith("Method (_ADR, 0, NotSerialized)"), "surya MON0 _ADR :30027")
        dep_s = [S[i].strip() for i in range(30034, 30044)]
        check(S[30032].strip() == "Name (_DEP, Package (0x0A)  // _DEP: Dependencies" and len(dep_s) == 10, "surya _DEP header/count :30033")
        seg = S[30045:30110]
        check(S[30045].strip().startswith("Method (_CRS, 0, NotSerialized)"), "surya _CRS header :30046")
        check(sum(1 for l in seg if l.strip().startswith("Memory32Fixed")) == 10, "surya _CRS Memory32Fixed x10")
        check(sum(1 for l in seg if l.strip().startswith("Interrupt (")) == 3, "surya _CRS Interrupt x3")
        check(sum(1 for l in seg if l.strip().startswith("GpioIo")) == 1, "surya _CRS GpioIo x1")
        seg_text = "\n".join(seg)
        for frag in ["0x0AE00000", "0x00151000", "0x088E0000", "0x000F4000", "0x05000000", "0x0003F010",
                     "0x05060000", "0x0003F000", "0x0B290000", "0x0000FFFF", "0x0B490000", "0x00010000",
                     "0x05090000", "0x00009000", "0x0508D000", "0x00001C00", "0x0C200000", "0x0AA00000",
                     "0x00200000", "0x00000073", "0x0000014C", "0x000000CE", '"\\\\_SB.GIO0"', "0x0021"]:
            check(frag in seg_text, f"surya _CRS fragment {frag}")
        check(S[38608].strip() == "Name (_DOD, Package (0x01)  // _DOD: Display Output Devices", "surya _DOD :38609")
        check(S[38610].strip() == "0x00024321" and S[38611].strip() == "})", "surya _DOD entry :38611")
        check(S[38612].strip() == "Device (AVS0)" and S[38614].strip() == "Name (_ADR, 0x00024321)  // _ADR: Address", "surya AVS0 _ADR :38613-38615")
        check(S[38605].strip() == "Return (0x0F)", "surya GPU0 _STA return :38606")
        block = "\n".join(S[30017:39016])
        for tok in ("_BCM", "_DDN", "_BCL", "_DOS"):
            check(tok not in block, f"surya GPU0 block {tok} x0")

        M = read_lines(ROOT / "acpi/merged9/a71-merged9.dsl")
        check(M[993].strip() == "Device (GPU0)" and M[995].strip() == 'Name (_HID, "QCOM143A")', "merged9 GPU0/_HID :994/:996")
        check(M[998].strip() == "Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })", "merged9 _CLS :999")
        check(M[1008].strip() == "Name (_DEP, Package (0x0A)", "merged9 _DEP :1009")
        dep_m = [M[i].strip() for i in range(1010, 1020)]
        check(dep_m == dep_s, "_DEP 10-target lists identical surya==merged9")
        check(M[1032].strip() == "Method (_CRS, 0, NotSerialized)", "merged9 _CRS :1033")
        check(M[1036].strip() == "Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)", "merged9 _CRS window :1037")
        check(M[1037].strip() == "Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }", "merged9 _CRS irq :1038")
        check(M[1045].strip() == "Name (_DOD, Package (0x01) { Zero })" and M[1046].strip() == "}", "merged9 _DOD stub :1046 close :1047")

        # --- 2 _DOD hunt ---
        sil_blocks = dod_text_blocks(scopes["silicium"][2])
        check(len(sil_blocks) == 18, f"silicium _DOD text blocks 18 (got {len(sil_blocks)})")
        check(all(b[4] == "0x00024321" and b[3] == "{" for b in sil_blocks), "silicium _DOD entries all 0x00024321 single-entry")
        check(sum(1 for b in sil_blocks if b[2] == "0x01") == 16 and sum(1 for b in sil_blocks if b[2] == "One") == 2, "silicium _DOD headers 0x01x16/Onex2")
        check(any(b[0].endswith("Xiaomi/surya/Decompiled/DSDT.dsl") and b[1] == 38609 for b in sil_blocks), "surya _DOD block listed")
        sil_aml = dod_aml_scan(scopes["silicium"][3])
        check(len(sil_aml) == 19 and len({o[0] for o in sil_aml}) == 19, f"silicium _DOD AML occ 19 files19 (got {len(sil_aml)})")
        check(all(o[2][1] == 7 and o[2][2] == 1 and o[2][3:8] == bytes.fromhex("0c21430200") for o in sil_aml), "silicium AML _DOD numelem01 entry 0x24321 all")
        check(sum(1 for o in sil_aml if o[2][0] == 0x12) == 17 and sum(1 for o in sil_aml if o[2][0] == 0x13) == 2, "silicium AML _DOD opcodes 12x17/13x2")
        proj_blocks = [l for p in scopes["project"][2] for l in read_lines(p) if l.strip() == "Name (_DOD, Package (0x01) { Zero })"]
        check(len(proj_blocks) == 4, f"project _DOD Zero text blocks 4 (got {len(proj_blocks)})")
        proj_aml = dod_aml_scan(scopes["project"][3])
        check(len(proj_aml) == 1 and proj_aml[0][2][:4] == bytes.fromhex("12030100") and proj_aml[0][1] == 0x11da, "project AML _DOD 1 @0x11da 12 03 01 00")
        check(len(dod_text_blocks(scopes["hakios"][2])) == 0 and len(dod_aml_scan(scopes["hakios"][3])) == 0, "hakios _DOD x0")
        for n in ("bin_qcomp", "sil_qcomp", "moorea"):
            check(len(dod_text_blocks(scopes[n][2])) == 0 and len(dod_aml_scan(scopes[n][3])) == 0, f"{n} _DOD x0")

        # --- 3 DXKM windows ---
        dx = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
        b = dx.read_bytes()
        check(len(b) == 2875504 and sha256(b) == DXKM_SHA, "DXKM size/sha MATCH 02b3e5ab")
        anchors = {"dat": "\\SystemRoot\\system32\\qcdxsrmstore.dat", "proxy": "\\SystemRoot\\System32\\drivers\\qcdispproxy.sys",
                   "panel": "\\SystemRoot\\System32\\drivers\\paneldriver.sys", "bridge": "\\SystemRoot\\System32\\drivers\\bridgedriver.sys"}
        offs = {k: find_all(b, v.encode("utf-16le")) for k, v in anchors.items()}
        check(offs["dat"] == [0x142fd0, 0x143030] and offs["proxy"] == [0x18a7c0] and offs["panel"] == [0x18b270] and offs["bridge"] == [0x18b330],
              f"DXKM anchors (got {offs})")
        dat_runs = window_runs(b, 0x142fd0 - 512, 0x143030 + 512)
        exp_dat = [(0x142ddc, "U", "Video Encode/Decode"), (0x142e20, "U", "Reserved"), (0x142e64, "U", "Decryption"),
                   (0x142ea8, "U", "Video Encode"), (0x142eec, "U", "Reserved"), (0x142f30, "U", "SystemMemoryCommitLimit"),
                   (0x142f60, "U", "MinimumSystemMemoryCommitLimit"), (0x142fa0, "U", "SmallSystemMemorySize"),
                   (0x142fd0, "U", "\\SystemRoot\\system32\\qcdxsrmstore.dat"), (0x143030, "U", "\\SystemRoot\\system32\\qcdxsrmstore.dat")]
        check(dat_runs == exp_dat, f"dat window runs exact 10 (got {len(dat_runs)})")
        check(not any("Service" in s or "Registry" in s or "ImagePath" in s for _, _, s in dat_runs), "dat window service tokens x0")
        proxy_runs = window_runs(b, 0x18a7c0 - 512, 0x18a7c0 + 512)
        exp_proxy = [(0x18a647, "A", "qXo."), (0x18a6f8, "U", "DisplayName"),
                     (0x18a710, "U", "%ServiceName%;Qualcomm Display Proxy"), (0x18a760, "U", "Type"),
                     (0x18a770, "U", "Start"), (0x18a780, "U", "ErrorControl"), (0x18a7a0, "U", "ImagePath"),
                     (0x18a7c0, "U", "\\SystemRoot\\System32\\drivers\\qcdispproxy.sys"),
                     (0x18a937, "A", "?Qk:>&"), (0x18a93f, "A", "?6<}="), (0x18a9af, "A", "?Qk:>&"), (0x18a9b7, "A", "?6<}=")]
        check(proxy_runs == exp_proxy, f"proxy window runs exact 12 (got {len(proxy_runs)})")
        panel_runs = window_runs(b, 0x18b270 - 512, 0x18b270 + 512)
        check(len(panel_runs) == 31 and sum(1 for r in panel_runs if r[1] == "U") == 11 and sum(1 for r in panel_runs if r[1] == "A") == 20,
              f"panel window total31 U11 A20 (got {len(panel_runs)})")
        quoted = panel_runs[6:]
        check(len(quoted) == 25 and quoted[0] == (0x18b0f0, "A", "bufferData") and quoted[-1] == (0x18b460, "U", "bridgedr"),
              "panel quoted25 first bufferData last bridgedr-truncated")
        for exp in [(0x18b210, "U", "%ServiceName%;Qualcomm Display Panel Driver"),
                    (0x18b270, "U", "\\SystemRoot\\System32\\drivers\\paneldriver.sys"),
                    (0x18b390, "U", "PanelDriver"), (0x18b3a8, "U", "paneldriver"),
                    (0x18b3c0, "U", "\\Registry\\Machine\\System\\CurrentControlSet\\Services\\paneldriver"),
                    (0x18b440, "U", "BridgeDriver")]:
            check(exp in panel_runs, f"panel window run {exp[2]!r} @{hex(exp[0])}")
        bridge_runs = window_runs(b, 0x18b330 - 512, 0x18b330 + 512)
        exp_bridge_tail = [(0x18b390, "U", "PanelDriver"), (0x18b3a8, "U", "paneldriver"),
                           (0x18b3c0, "U", "\\Registry\\Machine\\System\\CurrentControlSet\\Services\\paneldriver"),
                           (0x18b440, "U", "BridgeDriver"), (0x18b460, "U", "bridgedriver"),
                           (0x18b480, "U", "\\Registry\\Machine\\System\\CurrentControlSet\\Services\\bridgedriver"),
                           (0x18b518, "A", "EnableOEMDriverDependenc")]
        check(len(bridge_runs) == 23 and bridge_runs[-7:] == exp_bridge_tail, f"bridge window 23 tail exact (got {len(bridge_runs)})")
        check(utf16_run_at(b, 0x18b460) == "bridgedriver", "bridge full run bridgedriver @0x18b460")
        prefix = "\\Registry\\Machine\\System\\CurrentControlSet\\Services\\"
        poffs = find_all(b, prefix.encode("utf-16le"))
        check(poffs == [0x12bd38, 0x12c0d8, 0x18b3c0, 0x18b480], f"Services prefix U x4 (got {[hex(x) for x in poffs]})")
        check(utf16_run_at(b, 0x12c0d8) == prefix + "qcdispproxy", "proxy registry run @0x12c0d8 file-wide")
        check(utf16_run_at(b, 0x12bd38) == prefix + "DXGKrnl", "Services prefix @0x12bd38 DXGKrnl")
        check(find_all(b, "qcdxsrmstore".encode("utf-16le")) == [0x142ffa, 0x14305a], "qcdxsrmstore U x2 only inside dat paths")

    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        absent = not SCRATCH.exists()
        print(f"SCRATCH {'ABSENT' if absent else 'PRESENT'} {SCRATCH}")
        if not absent:
            failures.append("scratch not absent")
    if failures:
        print(f"RESULT FAIL ({len(failures)} failures)")
        return 1
    print("RESULT PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
