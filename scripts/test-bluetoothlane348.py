#!/usr/bin/env python3
"""BLUETOOTHLANE348 harness: NVM reserve1=393218 vs btqca struct defs pinned + fuzz (stdlib).

Live parse in logs/phase-bluetoothlane348-apscan.log (btqca.c/h single-file fetched once outside fuzz).
Seed: --seed flips reserve1 pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane348/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane348"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE348-NVMRESERVE-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def ensure():
    TMP.mkdir(parents=True, exist_ok=True)
    for f in ("btqca.c", "btqca.h"):
        dst = TMP / f
        if not dst.exists():
            out = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / "a71-kernel"), "show",
                                  f"HEAD:drivers/bluetooth/{f}"], capture_output=True)
            assert out.returncode == 0, f
            dst.write_bytes(out.stdout)

def check_live(flip_first=False):
    ensure()
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    c = (TMP / "btqca.c").read_text(errors="replace"); h = (TMP / "btqca.h").read_text(errors="replace")
    assert "length = (type_len >> 8) & 0x00ffffff" in c and "fw->size - 4 != length" in c
    assert "struct tlv_type_nvm" in h and "reserve1" in h and "393218" not in c + h
    exp_r1 = 0x60003 if flip_first else 0x60002
    for p in sorted(BTDIR.iterdir()):
        if p.suffix == ".bin":
            w = struct.unpack_from("<IIII", p.read_bytes(), 0)
            assert w[2] == exp_r1, f"{p.name} reserve1 {exp_r1:#x} (baseline 0x60002; seed flips)"
            assert ((w[0] >> 8) & 0xFFFFFF) == p.stat().st_size - 4
        elif p.suffix == ".tlv":
            w = struct.unpack_from("<III", p.read_bytes(), 0)
            assert ((w[0] >> 8) & 0xFFFFFF) == p.stat().st_size - 4 and w[2] == w[1] - 24
    print("TASK2 parse pinned: upstream validates only type_len (len=size-4); .tlv w1/w2=patch total_size/data_length; .bin w2=nvm reserve1=0x60002 const x5, upstream RESERVED semantics (value undefined upstream, 393218 x0 in btqca.c/h verbatim grep)")
    print("TASK3 FUZZ rng=random.Random(0xB348) mutated sys + fw fixtures x12 <=2s/case:")
    rng = random.Random(0xB348); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = (BTDIR / "crnv21.bin").read_bytes()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"fw-flip{i}", bytes(m), "fw"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        cc = census(raw) if kind == "sys" else struct.unpack_from("<I", raw, 8)[0]
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{cc} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/reserve0x60002 verbatim; fixture positive {struct.unpack_from('<I', fx, 8)[0]:#x}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: reserve1 pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
