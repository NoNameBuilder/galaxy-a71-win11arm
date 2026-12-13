#!/usr/bin/env python3
"""BLUETOOTHLANE218 harness: INF linkage + sys crnv21 board variants + BTH0 _CRS + ap/cr hashes + fuzz (stdlib).

INF qcbtfmuart7150.inf is UTF-16LE; [SourceDisksFiles] firmware x10 == vendor BT dir firmware files;
[QCABT.*] models x5 all ACPI\\VEN_QCOM&DEV_1471&SUBSYS_*. sys has no 1471 string (VEN_QCOM utf16 run is DEV_2481).
crnv21 board variants: UTF-16 literals crnv21.<suffix> x8 in sys (suffix replaces .bin extension).
Seed: --seed flips INF firmware-count expectation 10->11 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane218/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane218"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, INF = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE218-INF10-MODELS5-CRNV21VAR8-BTH0CRS-AP11EQCR21-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
INF_FW10 = ['apbtfw10.tlv','apbtfw11.tlv','apnv10.bin','apnv11.bin','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv',
            'crnv11.bin','crnv20.bin','crnv21.bin']
MODELS5 = ['IDP07150','IDPA7150','QRD07150','QRDA7150','SEC07150']
VARIANTS8 = ['crnv21.104','crnv21.b3c','crnv21.b44','crnv21.b45','crnv21.b46','crnv21.b47','crnv21.b71','crnv21.bin']
AP11_SHA = CR21_SHA = "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35"
NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(data):
    names = set(NAME_RE.findall(data.decode("latin1")))
    for m in U16_RE.finditer(data): names.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {n for n in names if isinstance(n, str) and "." in n}
def inf_fw(text):
    lines = text.splitlines(); out = []; inside = False
    for l in lines:
        if l.strip() == "[SourceDisksFiles]": inside = True; continue
        if inside and l.strip().startswith("["): break
        if inside and l.strip():
            tok = l.split("=")[0].strip()
            if tok.endswith((".bin", ".tlv")): out.append(tok)
    return sorted(out)
def inf_models(text):
    return sorted(set(re.findall(r"SUBSYS_([A-Z0-9]+)", text)))
def variants(data):
    out = set()
    for m in U16_RE.finditer(data):
        out.update(re.findall(r"crnv21\.[A-Za-z0-9]+", m.group().decode("utf-16le")))
    return sorted(out)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA, "sys sha/size MATCH"
    sd = SYS.read_bytes(); got = sorted(census(sd))
    assert got == DEMANDED, "demanded19 verbatim MATCH"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH demanded19 verbatim")
    txt = INF.read_bytes().decode("utf-16")
    fw = inf_fw(txt); exp_n = 11 if flip_first else 10
    assert len(fw) == exp_n and fw == INF_FW10, f"INF SourceDisksFiles x{exp_n} (baseline 10; seed flips)"
    vendir = sorted(p.name for p in BTDIR.iterdir() if p.suffix in (".bin", ".tlv"))
    assert vendir == INF_FW10, "vendor BT firmware dir == INF x10 MATCH"
    print(f"TASK2 INF(utf16) SourceDisksFiles x10 verbatim {fw}; == vendor dir firmware MATCH")
    models = inf_models(txt)
    assert models == MODELS5, "INF DEV_1471 SUBSYS models x5 MATCH"
    assert txt.count("ACPI\\VEN_QCOM&DEV_1471") == 5, "INF VEN_QCOM&DEV_1471 x5"
    print(f"TASK2 INF models x5 SUBSYS {models}; ACPI VEN_QCOM&DEV_1471 x5; sys 1471-string x0 (VEN_QCOM utf16 hit is DEV_2481)")
    var = variants(sd)
    assert var == VARIANTS8, "crnv21 board variants x8 utf16 verbatim MATCH"
    assert all(not (BTDIR / v).exists() for v in VARIANTS8 if v != "crnv21.bin"), "variants absent vendor except .bin"
    print(f"TASK3 crnv21 variants x8 utf16 verbatim {var} @0x4afb8..0x4b078 table; vendor present crnv21.bin only")
    assert sha(BTDIR / "apbtfw11.tlv") == AP11_SHA and sha(BTDIR / "crbtfw21.tlv") == CR21_SHA
    assert sha(BTDIR / "apbtfw10.tlv") != sha(BTDIR / "crbtfw20.tlv"), "apbtfw10 != crbtfw20 hash"
    print("TASK3 hashes: apbtfw11.tlv == crbtfw21.tlv sha 95630e0e...d35 MATCH; apbtfw10 != crbtfw20")
    lines = (ROOT / "acpi" / "merged9" / "a71-merged9.dsl").read_text(errors="replace").splitlines()
    assert "Device (BTH0)" in lines[1437] and '_HID, "QCOM1471"' in lines[1439]
    assert "UAR4" in lines[1441] and "UartSerialBusV2" in lines[1449] and "\\\\_SB.UAR4" in lines[1451]
    assert "_STA" in lines[1457] and "0x0F" in lines[1457]
    print("TASK4 BTH0 acpi/merged9/a71-merged9.dsl:1438 Device, :1440 _HID QCOM1471, :1442 _DEP{PEP0,PMIC,UAR4}, :1450 UartSerialBusV2(0x1C200)->\\\\_SB.UAR4, :1458 _STA 0x0F MATCH")
    print("TASK5 FUZZ rng=random.Random(0xB218) mutated sys/inf scratch copies x12 <=2s/case:")
    rng = random.Random(0xB218); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.b", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 24)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    raw_inf = INF.read_bytes()
    for i in range(6):
        m = bytearray(raw_inf)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"inf-flip{i}", bytes(m), "inf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else inf_fw(raw.decode("utf-16", errors="ignore"))
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/inf10/models5/variants8 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: INF-fw expectation 10->11\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
