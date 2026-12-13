#!/usr/bin/env python3
"""BLUETOOTHLANE333 harness: BT satellite INFs (ext/AddVSC) census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane333-apscan.log): satellite INFs+cats parsed once.
Seed: --seed flips ext SUBSYS-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane333/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane333"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"; BASE = BTDIR / "qcbtfmuart7150.inf"
EXT = ROOT / "vendor" / "drivers" / "Extensions" / "Bluetooth" / "qcbtfmuart_ext7150.inf"
EXTCAT = EXT.with_suffix(".cat")
ADD = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "AddVSCRegistry" / "qcbtaddvscregistry7150.inf"
ADDCAT = ADD.with_suffix(".cat")
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE333-SATINFS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SUB5 = ['IDP07150', 'IDPA7150', 'QRD07150', 'QRDA7150', 'SEC07150']
TAGS6 = ['6', '36', '64', '83', '192', '200']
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
    base = BASE.read_text(encoding="utf-16"); ext = EXT.read_text(encoding="utf-16"); add = ADD.read_text(encoding="utf-16")
    exp_n = 6 if flip_first else 5
    esub = sorted(re.findall(r"SUBSYS_([A-Z0-9]+)", ext))
    assert len(esub) == exp_n and esub == SUB5, f"ext SUBSYS x{exp_n} (baseline 5 verbatim; seed flips)"
    assert sorted(re.findall(r"SUBSYS_([A-Z0-9]+)", base)) == SUB5
    etags = sorted(set(re.findall(r"NVMTAG(\d+)", ext)), key=int)
    assert etags == sorted(TAGS6, key=int)
    sysd = SYS.read_bytes()
    for t in TAGS6: assert sysd.count(("NVMTAG" + t).encode("utf-16le")) >= 1, t
    assert "QCA_SHB\\UART_H4_CHE" in add and "SystemBusQc\\SMD_BT" in add and "0xFD70" in add
    assert "include = bth.inf" in add and "BthMini" in add
    assert EXTCAT.read_bytes().count("qcbtfmuart_ext7180.inf".encode("utf-16le")) == 2
    assert ADDCAT.read_bytes().count("qcbtaddvscregistry8150.inf".encode("utf-16le")) == 2
    for infp, catp in ((EXT, EXTCAT), (ADD, ADDCAT)):
        assert catp.read_bytes().count(hashlib.sha256(infp.read_bytes()).digest()) == 0
    print("TASK2 satellite census pinned: base SUBSYSx5 == ext SUBSYSx5 verbatim; ext NVMTAGx6 all utf16-present in sys, values 0x00 OEM placeholders per comments (intentional, unfixed); AddVSC HWIDs QCA_SHB\\UART_H4_CHE+SystemBusQc\\SMD_BT, VsMsftOpCode 0xFD70, bth.inf/BthMini needs; both satellite cats wrong-chip members (ext7180/addvsc8150 x2) + current inf hashes x0 -- lane319 proposal extends to all 3 cats")
    print("TASK3 FUZZ rng=random.Random(0xB333) mutated sys + ext-INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB333); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = EXT.read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"ext-flip{i}", bytes(m), "ext"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else len(re.findall(r"SUBSYS_([A-Z0-9]+)", raw.decode("utf-16", errors="replace")))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/sub5 verbatim; fixture positive {len(re.findall(r'SUBSYS_([A-Z0-9]+)', ext))}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: ext subsys count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
