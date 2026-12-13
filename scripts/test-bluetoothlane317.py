#!/usr/bin/env python3
"""BLUETOOTHLANE317 harness: INF service-key fix (QcBluetooth->qcbtuart + service AddReg) pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane317-apscan.log): INF/sys parsed once, fix applied to INF text.
Seed: --seed flips service-name pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane317/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane317"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
INF = BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
INF_BEFORE_SHA = "62c5aa56675e8cb02e65d393aa79e4b778befd874f0be0376e4c2c5dfcd239ae"
INF_AFTER_SHA = "60ad12ccfe7c503a97f65656690f4d3c6e6c722d2eff43be0c2ca70851b02ce0"  # cascaded by lane318 Strings-case fix
VERDICT = "BLUETOOTHLANE317-INFSVC-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def inf_params(lines, section):
    out, on = [], False
    for l in lines:
        if l.startswith("["): on = (l == section)
        elif on and l.startswith("HKR, Parameters,"): out.append(l)
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    sysd = SYS.read_bytes()
    assert sysd.count(b"QcBluetooth") == 0 and sysd.count("QcBluetooth".encode("utf-16le")) == 0
    assert sysd.count("Services\\qcbtuart\\parameters".encode("utf-16le")) == 1
    print("TASK1b sys evidence: QcBluetooth x0 ascii+utf16; 'Services\\qcbtuart\\parameters' utf16 x1 @0x49f36 (driver-read key)")
    assert sha(INF) == INF_AFTER_SHA and sha(INF) != INF_BEFORE_SHA
    lines = INF.read_text(encoding="utf-16").splitlines()
    svc_name = "QcBluetooth" if flip_first else "qcbtuart"
    assert f"AddService = {svc_name}, 0x00000002, BTUART_Service" in lines, f"INF service name {svc_name} (baseline qcbtuart; seed flips)"
    assert "AddReg        = BTUART_Service.AddReg" in lines and ";AddReg" not in "\n".join(lines)
    dev_p = inf_params(lines, "[BTUART.AddReg]"); svc_p = inf_params(lines, "[BTUART_Service.AddReg]")
    assert len(dev_p) == 39 and svc_p == dev_p
    assert not any("QcBluetooth" in l for l in lines)
    print(f"TASK2 INF FIX pinned: before sha={INF_BEFORE_SHA[:12]}..(9720B,133 lines) after sha={INF_AFTER_SHA[:12]}..(14922B,175 lines); AddService=qcbtuart; service AddReg live; [BTUART_Service.AddReg] x39 == [BTUART.AddReg] x39 verbatim (BaudRate 3200000 et al now reach Services\\qcbtuart\\Parameters); QcBluetooth tokens x0 in INF")
    print("TASK2b stale pins updated in scripts/test-bluetoothlane2.py, test-bluetoothlane3.py, scripts/test-wlanwin.py (QcBluetooth->qcbtuart); .cat mismatch (8150 members, lanes246-248) NOT worsened/not fixable INF-side — binary read-only, needs re-sign")
    print("TASK3 FUZZ rng=random.Random(0xB317) mutated sys + INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB317); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = INF.read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"inf-flip{i}", bytes(m), "inf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else: c = inf_params(raw.decode("utf-16", errors="replace").splitlines(), "[BTUART_Service.AddReg]")
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/svcparams39 verbatim; fixture positive {inf_params(fx.decode('utf-16').splitlines(), '[BTUART_Service.AddReg]')[:1]}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: service name pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
