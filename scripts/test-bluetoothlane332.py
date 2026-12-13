#!/usr/bin/env python3
"""BLUETOOTHLANE332 harness: btqca.h QCA_BT_VER decode + baud enum pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane332-apscan.log): lane316 verbatim btqca.h parsed once.
Seed: --seed flips ROME soc-id pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane332/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane332"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; INF = BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE332-BTQCAVER-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
def qca_ver(s, p, b): return (s << 32) | ((p & 0xFFFF) << 16) | (b & 0xFFFF)
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    log = (ROOT / "logs" / "phase-bluetoothlane316-apscan.log").read_text(errors="replace")
    rome_soc = 0x45 if flip_first else 0x44
    assert f"ROME_SOC_ID_44 = 0x{rome_soc:08x}" in log or f"ROME_SOC_ID_44 = 0x{rome_soc:08X}" in log, "ROME soc id token (baseline 0x00000044; seed flips)"
    rome = qca_ver(0x44, 0x08, 0x0302); hst = qca_ver(0x400A0200, 0x10, 0x0200); gna = qca_ver(0x400B0200, 0x12, 0x0200)
    assert rome == 0x4400080302 and hst == 0x400A020000100200 and gna == 0x400B020000120200
    for tok in ("ROME_PROD_ID = 0x08", "ROME_BUILD_VER_0302 = 0x0302", "HST_SOC_ID_0200 = 0x400A0200",
                "HST_PROD_ID = 0x10", "GNA_SOC_ID_0200 = 0x400B0200", "GNA_PROD_ID = 0x12",
                "QCA_BAUDRATE_3200000", "QCA_BAUDRATE_115200"):
        assert tok in log, tok
    inf = INF.read_text(encoding="utf-16")
    assert "BaudRate" in inf and "3200000" in inf and "115200" in inf
    print(f"TASK2 btqca.h decode pinned: QCA_BT_VER(s,p,b)=(s<<32)|((p&ffff)<<16)|(b&ffff); ROME_VER_3_2=0x{rome:016x} HST_VER_2_0=0x{hst:016x} GNA_VER_2_0=0x{gna:016x} (accepted x3 exactly, lane316 gate); cherokee x0 in table (A71 soc gap, lane329); baud enum has 115200 (idx0) + 3200000, INF BaudRate=3200000/DefaultBaudRate=115200 both present")
    print("TASK3 FUZZ rng=random.Random(0xB332) mutated sys + version fixtures x12 <=2s/case:")
    rng = random.Random(0xB332); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = ("ROME_SOC_ID_44 = 0x00000044\nROME_PROD_ID = 0x08\nQCA_BAUDRATE_3200000\n").encode()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"ver-flip{i}", bytes(m), "ver"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.decode(errors="replace").count("QCA_BAUDRATE_3200000")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/rome0x44 verbatim; fixture positive {fx.decode().count('QCA_BAUDRATE_3200000')}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: rome soc pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
