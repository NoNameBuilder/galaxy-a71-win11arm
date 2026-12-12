#!/usr/bin/env python3
"""DISPLAYLANE5 harness: assert surya GPU0/AVS0 + AML vs merged9 directly from trees/binaries. Stdlib only. Reads no audit draft."""
import hashlib, json, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "tmp/phase-displaylane5"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
SURYA_DIR = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya")
SURYA_AML = SURYA_DIR / "DSDT.aml"
M9_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
M9_AML = ROOT / "acpi/merged9/a71-merged9.aml"
VERDICT = "DISPLAYLANE5-SURYA-SUPERSET-AVS0-PRESENT-AML-DOD-PRESENT"
SEED = "--seed" in sys.argv
EXPECTED = {"aml_qcom_off": 0x1a74e, "aml_le_offs": [0x22527, 0x22539, 0x2259c]}
DUMP_HEX = "085f554944005b8229494d4d31085f4849440d51434f4d3134394200065c2e5f53425f505355425f535542085f554944015b828e400847505530085f4849440d51434f4d3134334100065c2e5f53425f505355425f535542085f55494400085f434c530e0000000000000300085f4852560a7c5b820e4d4f4e3014085f414452"
fails = []

def ck(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
    return cond

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p): return p.read_text(errors="replace").splitlines()
def find_offs(data, needle):
    out, pos = [], 0
    while True:
        j = data.find(needle, pos)
        if j < 0: return out
        out.append(j); pos = j + 1

def span(L, start):
    depth, seen = 0, False
    for i in range(start - 1, len(L)):
        depth += L[i].count("{") - L[i].count("}")
        if "{" in L[i]: seen = True
        if seen and depth == 0: return i + 1
    return None

def main():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    exp = dict(EXPECTED)
    try:
        if SEED:
            exp = json.loads(json.dumps(EXPECTED)); exp["aml_qcom_off"] += 1
            (SCRATCH / "expected-seed.json").write_text(json.dumps(exp))
            ck(exp["aml_qcom_off"] != EXPECTED["aml_qcom_off"], "seed: scratch expected copy flipped aml_qcom_off 0x1a74e->0x1a74f")
        ck(SURYA_DSL.stat().st_size == 1736519 and sha(SURYA_DSL) == "7334b604955cc4de4a73b29b31c5bb37d427f14bfd134e5560899e0b036b58ab", "surya DSL size/sha 1736519 7334b604")
        ck(SURYA_AML.stat().st_size == 163935 and sha(SURYA_AML) == "e81b213470197ec2fe38d59db1a9a985c76e423e45758d6cd8d6f77d7e958930", "surya AML size/sha 163935 e81b2134")
        ck(M9_DSL.stat().st_size == 161533 and sha(M9_DSL) == "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b", "merged9 DSL size/sha")
        ck(M9_AML.stat().st_size == 16327 and sha(M9_AML) == "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc", "merged9 AML size/sha")
        inv = sorted(str(p.relative_to(SURYA_DIR)) for p in SURYA_DIR.rglob("*") if p.is_file())
        ck(inv == ["AcpiTables.inf", "DSDT.aml", "Decompiled/DSDT.dsl"], f"surya dir inventory {inv}")
        S, M = lines(SURYA_DSL), lines(M9_DSL)
        ck(len(S) == 45806 and len(M) == 3676, f"line counts surya={len(S)} merged9={len(M)}")
        ck([i+1 for i, l in enumerate(S) if "Device (GPU0)" in l] == [30018] and span(S, 30018) == 39016, "surya GPU0 span 30018-39016 (8999 lines)")
        ck([i+1 for i, l in enumerate(S) if "Device (AVS0)" in l] == [38613] and span(S, 38613) == 38631, "surya AVS0 span 38613-38631 (19 lines)")
        ck([i+1 for i, l in enumerate(M) if "Device (GPU0)" in l] == [994] and span(M, 994) == 1047, "merged9 GPU0 span 994-1047 (54 lines)")
        ck(sum("AVS0" in l for l in S) == 3, "surya whole-file AVS0 lines=3")
        ck(sum("Device (AVS0)" in l for l in M) == 0 and sum("AVS0" in l for l in M) == 4, "merged9 Device(AVS0)=0 AVS0lines=4")
        def eq(L, n, txt, label): ck(L[n-1].strip() == txt, f"{label} :{n} == {txt[:70]!r}")
        eq(S, 30020, 'Name (_HID, "QCOM143A")  // _HID: Hardware ID', "surya _HID")
        eq(S, 30023, "Name (_CLS, 0x0003000000000000)  // _CLS: Class Code", "surya _CLS")
        eq(S, 30033, "Name (_DEP, Package (0x0A)  // _DEP: Dependencies", "surya _DEP hdr")
        eq(S, 30046, "Method (_CRS, 0, NotSerialized)  // _CRS: Current Resource Settings", "surya _CRS hdr")
        eq(S, 38606, "Return (0x0F)", "surya _STA ret")
        eq(S, 38611, "0x00024321", "surya _DOD entry")
        eq(S, 38615, "Name (_ADR, 0x00024321)  // _ADR: Address", "AVS0 _ADR")
        eq(S, 38620, "0x79, 0x00                                       // y.", "AVS0 _CRS bytes")
        eq(M, 996, 'Name (_HID, "QCOM143A")', "merged9 _HID")
        eq(M, 999, "Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })", "merged9 _CLS")
        eq(M, 1037, "Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)", "merged9 CRS win")
        eq(M, 1046, "Name (_DOD, Package (0x01) { Zero })", "merged9 _DOD")
        # evidence echo (verbatim, stripped) so logs carry the quotes
        print("-- evidence surya GPU0/AVS0 --")
        for n in (30018, 30020, 30023, 30033, 30046, 38604, 38609, 38611, 38613, 38615, 38616, 39016):
            print(f"S{n}: {S[n-1].strip()}")
        print("-- evidence merged9 GPU0 --")
        for n in (994, 996, 999, 1009, 1033, 1037, 1038, 1046, 1047):
            print(f"M{n}: {M[n-1].strip()}")
        dep_s = [S[i].strip().rstrip(",") for i in range(30034, 30044)]
        dep_m = [M[i].strip().rstrip(",") for i in range(1010, 1020)]
        exp_dep = [r"\_SB.MMU0", r"\_SB.MMU1", r"\_SB.IMM0", r"\_SB.IMM1", r"\_SB.PEP0", r"\_SB.PMIC", r"\_SB.PILC", r"\_SB.RPEN", r"\_SB.TREE", r"\_SB.SCM0"]
        ck(dep_s == exp_dep and dep_m == exp_dep, "_DEP GPU0-direct 10 targets identical both")
        ck([S[i].strip().rstrip(",") for i in range(38626, 38629)] == [r"\_SB.MMU0", r"\_SB.IMM0", r"\_SB.VFE0"], "AVS0 _DEP 3 targets")
        def crs(L, a, b):
            seg = "\n".join(L[a-1:b])
            mem = re.findall(r"Memory32Fixed \(ReadWrite,\s*(0x[0-9A-Fa-f]+),\s*// Address Base\s*(0x[0-9A-Fa-f]+),", seg) or re.findall(r"Memory32Fixed \(ReadWrite, (0x[0-9A-Fa-f]+), (0x[0-9A-Fa-f]+)\)", seg)
            irqs = [int(x, 16) for x in re.findall(r"Interrupt \(ResourceConsumer[^\n]*\n?\s*(?:\{\s*)?(0x[0-9A-Fa-f]+)", seg)] or [int(x, 16) for x in re.findall(r"Interrupt \(ResourceConsumer[^\n]*\{ (0x[0-9A-Fa-f]+) \}", seg)]
            return mem, irqs, seg.count("GpioIo")
        smem, sirq, sgpio = crs(S, 30046, 30110); mmem, mirq, mgpio = crs(M, 1033, 1041)
        expmem = [("0x0AE00000","0x00151000"),("0x088E0000","0x000F4000"),("0x05000000","0x0003F010"),("0x05060000","0x0003F000"),("0x0B290000","0x0000FFFF"),("0x0B490000","0x00010000"),("0x05090000","0x00009000"),("0x0508D000","0x00001C00"),("0x0C200000","0x0000FFFF"),("0x0AA00000","0x00200000")]
        ck(smem == expmem, f"surya _CRS windows x10 verbatim {smem}")
        ck(sirq == [0x73, 0x14C, 0xCE] and sgpio == 1 and S[30105].strip() == "0x0021", f"surya _CRS IRQs 0x73/0x14C/0xCE GpioIo=1 pin0x0021")
        ck(mmem == [("0x0AE00000","0x00151000")] and mirq == [0x73] and mgpio == 0, "merged9 _CRS 1win/1IRQ/0Gpio overlap W1+0x73 only")
        def span_toks(L, a, b):
            seg = L[a-1:b]
            ps = sum(any(t in l for t in ("_PS0","_PS1","_PS2","_PS3","_PSC","_PR0","_PR1","_PR2","_PR3")) for l in seg)
            methods = sorted({m.group(1) for l in seg for m in re.finditer(r"Method\s*\(\s*(_[A-Z0-9]+)", l)})
            return sum("_DDN" in l for l in seg), ps, methods
        ck(span_toks(S, 30018, 39016) == (0, 0, ["_ADR", "_CRS", "_ROM", "_STA"]), "surya span _DDN=0 _PS0type=0 methods=_ADR/_CRS/_ROM/_STA")
        ck(span_toks(M, 994, 1047) == (0, 0, ["_ADR", "_CRS"]), "merged9 span _DDN=0 _PS0type=0 methods=_ADR/_CRS")
        ck(sum("_HID" in l for l in S[38612:38631]) == 0, "AVS0 span _HID=0")
        data = SURYA_AML.read_bytes()
        ck(find_offs(data, b"QCOM143A") == [exp["aml_qcom_off"]], f"AML QCOM143A x1 @{hex(exp['aml_qcom_off'])}")
        ck(data[0x1a74e-64:0x1a74e+64].hex() == DUMP_HEX, "AML +-64B window @0x1a74e hex128 exact")
        print("-- evidence AML +-64B @0x1a74e --")
        for r in range(0x1a74e-64, 0x1a74e+64, 16):
            c = data[r:r+16]
            print(f"{r:08x}  {' '.join(f'{b:02x}' for b in c):<48}  |{''.join(chr(b) if 32 <= b < 127 else '.' for b in c)}|")
        ck(find_offs(data, bytes.fromhex("21430200")) == exp["aml_le_offs"], "AML LE 21-43-02-00 (0x00024321) x3 @0x22527,0x22539,0x2259c")
        ck(find_offs(data, b"_DOD") == [0x2251f] and data[0x2251f:0x2251f+12].hex(" ") == "5f 44 4f 44 12 07 01 0c 21 43 02 00", "AML _DOD encoding present @0x2251f 12-07-01-0c-21-43-02-00")
        md = M9_AML.read_bytes()
        ck(find_offs(md, b"QCOM143A") == [0x1142] and md.count(bytes.fromhex("21430200")) == 0, "merged9 AML QCOM x1 @0x1142 LE x0")
        ck(find_offs(md, b"_DOD") == [0x11da] and md[0x11da:0x11da+8].hex(" ") == "5f 44 4f 44 12 03 01 00", "merged9 AML _DOD @0x11da 12-03-01-00")
        print(f"VERDICT={VERDICT}")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        absent = not SCRATCH.exists()
        print(f"scratch {SCRATCH} absent={absent}")
        if not absent: fails.append("scratch not absent")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
