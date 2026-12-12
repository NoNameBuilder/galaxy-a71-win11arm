#!/usr/bin/env python3
"""DISPLAYLANE3 harness: live re-grep asserts for DISPLAYLANE3-AUDIT.md.
Stdlib only. Scratch tmp/phase-displaylane3/ self-cleaned + verified absent.
--seed flips verdict token in a scratch copy -> FAIL rc1 (expected).
"""
import hashlib, os, re, shutil, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-displaylane3"
AUDIT = ROOT / "DISPLAYLANE3-AUDIT.md"
VERDICT = "DISPLAYLANE3-STUB-ONLY-COMPANIONS-ABSENT"
DXKM_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF_SHA = "f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b"
DISP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
DSC_SHA = "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"
GC_SHA = "9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f"
GUID = "A1AFF049-FDEB-442A-B320-13AB4CB72BBC"

failures = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)

def sha256(data): return hashlib.sha256(data).hexdigest()
def read_lines(p): return p.read_text(encoding="utf-8", errors="replace").splitlines()

def main():
    seed = "--seed" in sys.argv
    audit_path = AUDIT
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if seed:
            flipped = AUDIT.read_text(encoding="utf-8", errors="replace").replace(VERDICT, "DISPLAYLANE3-SEEDFLIP")
            audit_path = SCRATCH / "DISPLAYLANE3-AUDIT.md"
            audit_path.write_text(flipped, encoding="utf-8")
            print(f"SEED audit copy -> {audit_path}")
        audit = audit_path.read_text(encoding="utf-8", errors="replace")

        # --- audit tokens ---
        for tok in [VERDICT, "ACPI_DSL=15", "ACPI_AML=8", "DOD_OCC=20", "DOD_LINES=16", "BCM_DSL=0",
                    "QCOM_OCC=13", "DISPLAY_OCC=58", "DISPLAY_LINES=46", "GPU0_SPAN=994-1047",
                    "INF_COUNT=110", "INF_BOM_UTF16=110", "INF_PANELDRIVER=0", "INF_BRIDGEDRIVER=0",
                    "INF_QCDISPPROXY=0", "INF_QCDXSRMSTORE=0", "DXKM_SHA=" + DXKM_SHA,
                    "DAT_RUNS=2", "SURROUND96=8", "TOTAL96=13", "CAND_1080X2400=0", "CAND_4096X1080=0",
                    "PANEL_H=1080", "PANEL_V=2400", "PCD_H=4096", "PCD_V=1080", "PCD_GUID_BYTES=0",
                    GUID, "0x142fd0", "0x143030", "0x18a7c0", "0x18b270", "0x18b330",
                    "0x2a6c0", "4096x2160", "1920x1080", "1280x720", "INF-ABSENT",
                    "tmp/phase-displaylane3/"]:
            check(tok in audit, f"audit token {tok!r}")
        if seed:
            check(VERDICT in audit, "seed verdict present (must FAIL)")

        # --- 1 ACPI census ---
        acpi = ROOT / "acpi"
        all_acpi = [p for p in acpi.rglob("*") if p.is_file()]
        dsl = sorted(p.relative_to(ROOT).as_posix() for p in all_acpi if p.suffix.lower() == ".dsl")
        aml = sorted(p.relative_to(ROOT).as_posix() for p in all_acpi if p.suffix.lower() == ".aml")
        exp_dsl = ["acpi/a71.dsl","acpi/extra-audio.dsl","acpi/extra-campfix.dsl","acpi/extra-rtcflash.dsl",
                   "acpi/extra-sdslot.dsl","acpi/extra-sectouch.dsl","acpi/extra-sensors.dsl","acpi/extra-spkamp.dsl",
                   "acpi/extra-spkdep.dsl","acpi/extra-taswin.dsl","acpi/extra-touchwin.dsl",
                   "acpi/merged6/a71-merged6.dsl","acpi/merged7/a71-merged7.dsl","acpi/merged8/a71-merged8.dsl",
                   "acpi/merged9/a71-merged9.dsl"]
        exp_aml = ["acpi/merged9/a71-merged9.aml","acpi/moorea-fixed/APIC.aml","acpi/moorea-fixed/DBG2.aml",
                   "acpi/moorea-fixed/FACP.aml","acpi/moorea-fixed/FACS.aml","acpi/moorea-fixed/GTDT.aml",
                   "acpi/moorea-fixed/IORT.aml","acpi/moorea-fixed/PPTT.aml"]
        check(dsl == exp_dsl, f"DSL paths exact 15 (got {len(dsl)})")
        check(aml == exp_aml, f"AML paths exact 8 (got {len(aml)})")
        check(len(all_acpi) >= 350, f"acpi total files >=350 floor (got {len(all_acpi)})")

        tokens = ["_DOD", "_BCM", "QCOM143A", "display", "_DDN", "_BCL", "_DOS"]
        stats = {}
        per_file_lines = {}
        for tok in tokens:
            occ = lines_n = 0; files = 0
            for rel in exp_dsl:
                ls = read_lines(ROOT / rel)
                c_occ = sum(l.lower().count(tok.lower()) for l in ls)
                c_lines = [i + 1 for i, l in enumerate(ls) if tok.lower() in l.lower()]
                per_file_lines[(rel, tok)] = c_lines
                occ += c_occ; lines_n += len(c_lines); files += 1 if c_lines else 0
            stats[tok] = (occ, lines_n, files)
        check(stats["_DOD"] == (20, 16, 4), f"_DOD DSL occ/lines/files {stats['_DOD']} == (20,16,4)")
        check(stats["_BCM"] == (0, 0, 0), f"_BCM DSL {stats['_BCM']} == (0,0,0)")
        check(stats["QCOM143A"] == (13, 13, 5), f"QCOM143A DSL {stats['QCOM143A']} == (13,13,5)")
        check(stats["display"] == (58, 46, 5), f"display DSL {stats['display']} == (58,46,5)")
        check(stats["_DDN"] == (0, 0, 0), f"_DDN DSL {stats['_DDN']} == (0,0,0)")
        check(stats["_BCL"] == (0, 0, 0) and stats["_DOS"] == (0, 0, 0), f"_BCL/_DOS DSL {stats['_BCL']}/{stats['_DOS']} == 0")
        # per-file _DOD lines
        exp_dod = {"acpi/merged6/a71-merged6.dsl":[816,836,840,2234],
                   "acpi/merged7/a71-merged7.dsl":[907,927,931,2325],
                   "acpi/merged8/a71-merged8.dsl":[1022,1042,1046,2440],
                   "acpi/merged9/a71-merged9.dsl":[1022,1042,1046,2439]}
        for rel, nums in exp_dod.items():
            check(per_file_lines[(rel, "_DOD")] == nums, f"_DOD lines {rel} {per_file_lines[(rel,'_DOD')]}")
        exp_qcom = {"acpi/a71.dsl":[407],"acpi/merged6/a71-merged6.dsl":[28,807,2235],
                    "acpi/merged7/a71-merged7.dsl":[27,881,2326],"acpi/merged8/a71-merged8.dsl":[27,996,2441],
                    "acpi/merged9/a71-merged9.dsl":[27,996,2440]}
        for rel, nums in exp_qcom.items():
            check(per_file_lines[(rel, "QCOM143A")] == nums, f"QCOM lines {rel}")
        # display lines all comments + merged-set identity
        disp_by_file = {}
        for rel in exp_dsl:
            ls = read_lines(ROOT / rel)
            disp_by_file[rel] = [l.strip() for l in ls if "display" in l.lower()]
        all_disp = [x for v in disp_by_file.values() for x in v]
        check(len(all_disp) == 46 and all(x.startswith("//") for x in all_disp),
              f"display lines 46 all comments ({sum(1 for x in all_disp if x.startswith('//'))}/46)")
        m9 = disp_by_file["acpi/merged9/a71-merged9.dsl"]
        check(len(m9) == 11, f"merged9 display lines 11 (got {len(m9)})")
        for rel in ["acpi/merged6/a71-merged6.dsl","acpi/merged7/a71-merged7.dsl","acpi/merged8/a71-merged8.dsl"]:
            check(disp_by_file[rel] == m9, f"display stripped list identical {rel} == merged9")
        check(disp_by_file["acpi/a71.dsl"] == m9[:2], "a71.dsl display == merged9 first 2")
        # verbatim spot lines (merged9)
        m9lines = read_lines(ROOT / "acpi/merged9/a71-merged9.dsl")
        def ml(n): return m9lines[n - 1].strip()
        for n, exp in [(996, 'Name (_HID, "QCOM143A")'), (997, r"Alias (\_SB.PSUB, _SUB)"),
                       (999, "Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })"),
                       (1000, "Name (_HRV, 0x7C)"),
                       (1003, "Method (_ADR, 0, NotSerialized) { Return (Zero) }"),
                       (1009, "Name (_DEP, Package (0x0A)"),
                       (1033, "Method (_CRS, 0, NotSerialized)"),
                       (1046, "Name (_DOD, Package (0x01) { Zero })"),
                       (1022, "// GPU0 MDSS window + _DOD stub (proposed, GPU0CRS lane;"),
                       (1042, "// TODO _DOD stub: sister _DOD Package {0x24321} is the"),
                       (1045, "// keeps sister shape until a real display child is traced."),
                       (990, "// Display/GPU placeholder only (mirror surya GPU0 header). No GPU"),
                       (2430, "// ---- MERGED3: acpi/extra-display.dsl (verbatim; comment-only zero-scope) ----")]:
            check(ml(n) == exp, f"merged9:{n} verbatim")
        check("_DDN" not in "\n".join(m9lines[993:1047]).upper() and "_BCM" not in "\n".join(m9lines[993:1047]).upper(),
              "GPU0 block 994-1047 _DDN/_BCM NONE")
        check(m9lines[993].strip() == "Device (GPU0)" and m9lines[1046].strip() == "}",
              "GPU0 span 994-1047 boundaries")
        # AML byte counts
        aml_stats = {}
        for tok in ["_DOD", "_BCM", "QCOM143A", "display", "_DDN"]:
            aml_stats[tok] = sum((ROOT / r).read_bytes().lower().count(tok.lower().encode()) for r in exp_aml)
        check(aml_stats == {"_DOD":1, "_BCM":0, "QCOM143A":1, "display":0, "_DDN":0}, f"AML byte counts {aml_stats}")
        m9aml = (ROOT / "acpi/merged9/a71-merged9.aml").read_bytes()
        check(m9aml.lower().find(b"_dod") == 0x11da and m9aml.lower().find(b"qcom143a") == 0x1142,
              "merged9.aml _DOD@0x11da QCOM143A@0x1142")

        # --- 2 INF hunt ---
        vdrv = ROOT / "vendor" / "drivers"
        infs = sorted(p for p in vdrv.rglob("*") if p.is_file() and p.suffix.lower() == ".inf")
        check(len(infs) == 110, f"vendor/drivers INF count 110 (got {len(infs)})")
        top = {}
        for p in infs:
            rel = p.relative_to(vdrv).as_posix()
            top[rel.split("/")[0]] = top.get(rel.split("/")[0], 0) + 1
        check(top == {"Drivers":85,"Extensions":15,"Libraries":4,"Services":3,"ProvisioningPkgs":1,"Settings":1,"fingertips556a":1},
              f"INF top census {top}")
        graphics_infs = [p for p in infs if "vendor/drivers/Drivers/Graphics/" in p.as_posix()]
        check(len(graphics_infs) == 1 and graphics_infs[0].name == "qcdx7150.inf", f"Graphics INF=1 ({graphics_infs})")
        bom = 0; comp = {"paneldriver":0,"bridgedriver":0,"qcdispproxy":0,"qcdxsrmstore":0}
        raw_a = dict.fromkeys(comp, 0); raw_u = dict.fromkeys(comp, 0)
        for p in infs:
            data = p.read_bytes()
            if data[:2] == b"\xff\xfe":
                bom += 1; text = data.decode("utf-16", errors="replace")
            else:
                text = data.decode("utf-8", errors="replace")
            low = text.lower()
            for t in comp: comp[t] += low.count(t)
            dl = data.lower()
            for t in comp:
                raw_a[t] += dl.count(t.encode()); raw_u[t] += dl.count(t.encode("utf-16le"))
        check(bom == 110, f"INF UTF16LE BOM 110/110 (got {bom})")
        check(all(v == 0 for v in comp.values()), f"INF decoded companion tokens x0 {comp}")
        check(all(v == 0 for v in raw_a.values()) and all(v == 0 for v in raw_u.values()),
              f"INF raw ascii/utf16 companion x0 {raw_a}/{raw_u}")
        # positive controls qcdx7150.inf
        qinf = graphics_infs[0]; qdata = qinf.read_bytes(); qlines = qdata.decode("utf-16").splitlines()
        check(len(qdata) == 77110 and sha256(qdata) == INF_SHA, "qcdx7150.inf size/sha MATCH")
        check(len(qlines) == 369, f"qcdx7150.inf lines 369 (got {len(qlines)})")
        for n, frag in [(102, r"ACPI\QCOM143A"), (107, "SUBSYS_SEC07150"),
                        (262, r"ServiceBinary = %13%\qcdxkm7150.sys"),
                        (289, "PanelCfg1BrightnessMinLuminance"), (290, "PanelCfg1BrightnessMaxLuminance"),
                        (344, "1920x1080")]:
            check(frag in qlines[n - 1], f"qcdx7150.inf:{n} contains {frag!r}")
        qlow = "\n".join(qlines).lower()
        check(qlow.count("qcom143a") == 1 and qlow.count("2400") == 0 and qlow.count("1080") == 1,
              f"qcdx INF QCOM143A x1/2400 x0/1080 x1 ({qlow.count('qcom143a')}/{qlow.count('2400')}/{qlow.count('1080')})")
        # companion basenames absent under vendor/drivers
        names = {p.name.lower() for p in vdrv.rglob("*") if p.is_file()}
        # rglob above includes dirs? files only via is_file in set comp over vdrv.rglob("*") ok
        for fn in ["paneldriver.sys","bridgedriver.sys","qcdispproxy.sys","qcdxsrmstore.dat"]:
            check(fn not in names, f"vendor/drivers basename absent {fn}")

        # --- 3 DXKM ---
        dxkm_path = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
        data = dxkm_path.read_bytes()
        check(len(data) == 2875504 and sha256(data) == DXKM_SHA, "DXKM size/sha MATCH GPULANE1")
        wants = [(0x142fd0, r"\SystemRoot\system32\qcdxsrmstore.dat"),
                 (0x143030, r"\SystemRoot\system32\qcdxsrmstore.dat"),
                 (0x18a7c0, r"\SystemRoot\System32\drivers\qcdispproxy.sys"),
                 (0x18b270, r"\SystemRoot\System32\drivers\paneldriver.sys"),
                 (0x18b330, r"\SystemRoot\System32\drivers\bridgedriver.sys")]
        for off, s in wants:
            needle = s.encode("utf-16le")
            check(data[off:off+len(needle)] == needle, f"DXKM run @{hex(off)} {s}")
        for tok, exp_offs in [(r"\SystemRoot\system32\qcdxsrmstore.dat", [0x142fd0, 0x143030]),
                              (r"\SystemRoot\System32\drivers\qcdispproxy.sys", [0x18a7c0]),
                              (r"paneldriver.sys", [0x18b2aa]), (r"bridgedriver.sys", [0x18b36a]),
                              (r"\SystemRoot", [0x142fd0,0x143030,0x18a7c0,0x18b270,0x18b330])]:
            needle = tok.encode("utf-16le"); offs = []; st = 0
            while True:
                j = data.find(needle, st)
                if j < 0: break
                offs.append(j); st = j + 1
            check(offs == exp_offs, f"DXKM UTF16 {tok!r} offs {[hex(x) for x in offs]}")
        # +-96 merged windows
        wins = []
        for off, _s in wants:
            lo, hi = off - 96, off + 96
            if wins and lo < wins[-1][1]:
                wins[-1] = (wins[-1][0], max(wins[-1][1], hi))
            else:
                wins.append((lo, hi))
        exp_wins = [(0x142f70,0x143090),(0x18a760,0x18a820),(0x18b210,0x18b2d0),(0x18b2d0,0x18b390)]
        check(wins == exp_wins, f"DXKM +-96 merged windows {[(hex(a),hex(b)) for a,b in wins]}")
        def uruns(lo, hi):
            out = []; i = lo
            while i < hi - 1:
                if 32 <= data[i] <= 126 and data[i+1] == 0:
                    j = i; ch = []
                    while j < hi - 1 and 32 <= data[j] <= 126 and data[j+1] == 0:
                        ch.append(chr(data[j])); j += 2
                    if len(ch) >= 4: out.append((i, "".join(ch)))
                    i = j
                else:
                    i += 2
            return out
        def aruns(lo, hi):
            out = []; i = lo
            while i < hi:
                if 32 <= data[i] <= 126:
                    j = i
                    while j < hi and 32 <= data[j] <= 126: j += 1
                    if j - i >= 4: out.append((i, data[i:j].decode()))
                    i = j
                else:
                    i += 1
            return out
        all_u = {}
        ascii_n = 0
        for lo, hi in wins:
            for off, txt in uruns(lo, hi): all_u[off] = txt
            ascii_n += len(aruns(lo, hi))
        exp_u = {0x142f70:"ystemMemoryCommitLimit", 0x142fa0:"SmallSystemMemorySize",
                 0x142fd0:r"\SystemRoot\system32\qcdxsrmstore.dat", 0x143030:r"\SystemRoot\system32\qcdxsrmstore.dat",
                 0x18a760:"Type", 0x18a770:"Start", 0x18a780:"ErrorControl", 0x18a7a0:"ImagePath",
                 0x18a7c0:r"\SystemRoot\System32\drivers\qcdispproxy.sys",
                 0x18b210:"%ServiceName%;Qualcomm Display Panel Driver",
                 0x18b270:r"\SystemRoot\System32\drivers\paneldriver.sys",
                 0x18b2d0:"%ServiceName%;Qualcomm Display Bridge Driver",
                 0x18b330:r"\SystemRoot\System32\drivers\bridgedriver.sys"}
        check(all_u == exp_u, f"DXKM +-96 dedup U runs 13 exact (got {len(all_u)})")
        hit_offs = {o for o, _ in wants}
        surround = {o: t for o, t in all_u.items() if o not in hit_offs}
        check(len(surround) == 8, f"DXKM +-96 surrounding runs 8 (got {len(surround)})")
        check(ascii_n == 0, f"DXKM +-96 ASCII runs x0 (got {ascii_n})")
        # edge full run
        full = dict(uruns(0x142f60, 0x142f9c + 2))
        check(full.get(0x142f60) == "MinimumSystemMemoryCommitLimit", "edge full run MinimumSystemMemoryCommitLimit@0x142f60")

        # --- 4 mode anchors ---
        disp_path = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
        ddata = disp_path.read_bytes()
        check(len(ddata) == 323584 and sha256(ddata) == DISP_SHA, "DisplayDxe size/sha MATCH")
        words = struct.unpack_from("<12I", ddata, 0x2a6c0)
        check(words == (4096,2160,3840,2160,2560,1440,1920,1280,1920,1080,1280,720),
              f"GOP pairs @0x2a6c0 {words}")
        for a, b in [(1080,2400),(4096,1080),(640,480)]:
            check(ddata.count(struct.pack("<II", a, b)) == 0, f"u32 pair {a}x{b} x0")
        check(ddata.count(struct.pack("<I", 2400)) == 0 and ddata.count(struct.pack("<I", 640)) == 0
              and ddata.count(struct.pack("<I", 1080)) == 1, "u32 singles 2400x0/640x0/1080x1")
        seg = ddata[230033:234535].decode(errors="ignore")
        check("AMB667UM06" in seg and "(1080x2400 24bpp)" in seg, "body3 panel/desc 1080x2400")
        def tagval(tag):
            m = re.search(rf"<{tag}(?:\s[^>]*)?>([^<]+)</{tag}>", seg); return m.group(1) if m else None
        check(tagval("HorizontalActive") == "1080" and tagval("VerticalActive") == "2400"
              and tagval("DSIBitClockFrequency") == "1176500000",
              f"body3 H/V/clock {tagval('HorizontalActive')}/{tagval('VerticalActive')}/{tagval('DSIBitClockFrequency')}")
        dsc_path = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
        dsc = dsc_path.read_bytes(); dlines = dsc.decode(errors="replace").splitlines()
        check(len(dsc) == 5712 and sha256(dsc) == DSC_SHA, "a71.dsc size/sha")
        check(dlines[115].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096"
              and dlines[116].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080",
              "DSC :116-117 PCD 4096/1080")
        check("NOT the panel's native 1080x2400" in dlines[105] and "HRes=4096, VRes=width(1080), PixelFormat=height(2400)" in dlines[110]
              and "QueryMode(0) = {4096,1080}" in dlines[112], "DSC comment :106/:111/:113 shift")
        gc_path = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c")
        gc = gc_path.read_bytes(); glines = gc.decode(errors="replace").splitlines()
        check(len(gc) == 60678 and sha256(gc) == GC_SHA, "GraphicsConsole.c size/sha")
        check("PcdGet32 (PcdVideoHorizontalResolution)" in glines[416] and "PcdGet32 (PcdVideoVerticalResolution)" in glines[417],
              "GC :417-418 PcdGet32")
        # DISPLAYLANE2 GUID-absent basis is cited in audit (not re-extracted here)
        check(GUID in audit and "bytes_le ×0" in audit, "audit cites PCD GUID ABSENT per DISPLAYLANE2")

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
