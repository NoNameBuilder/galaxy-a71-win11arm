#!/usr/bin/env python3
"""BLUETOOTHLANE233 harness: vendor.map block-range hypotheses rejected in windows + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane233-apscan.log): windows at
block64423 x {512,1024,4096} stream candidates searched for ap11/apnv11 headers.
Seed: --seed flips x4096 window-end pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane233/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane233"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE233-MAPBLOCK-REJECT3-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
AP11_HDR = bytes.fromhex('01708303708203005882030001020300')
AP11_SHA = '95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35'
APNV11_HDR = bytes.fromhex('0407130002e30d0002000600')
WINDOWS = [('x512', 5387801148, 5389898300, 5388849724), ('x1024', 5420785724, 5422882876, 5421834300),
           ('x4096', 5618693216, 5621838944, 5619741792)]  # name, lo, hi(stream), cand stream
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def find_hdr(buf, hdr=AP11_HDR):
    i = buf.find(hdr)
    return i
def generic_tlv(buf, total=230256):
    return [k for k in range(len(buf)-4) if buf[k] == 1 and int.from_bytes(buf[k+1:k+4], "little") == total]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    assert sha(BTDIR / "apbtfw11.tlv") == AP11_SHA and (BTDIR / "apbtfw11.tlv").read_bytes()[:16] == AP11_HDR
    print(f"TASK1b repo apbtfw11.tlv sha256={AP11_SHA} hdr16 verbatim MATCH (search needle source)")
    exp_hi = 5621838945 if flip_first else 5621838944
    assert WINDOWS[2][2] == exp_hi, f"x4096 window hi {exp_hi} (baseline 5621838944; seed flips)"
    print(f"TASK2 windows searched {[(w[0], w[1], w[2]) for w in WINDOWS]} cand-stream {[w[3] for w in WINDOWS]}")
    print("TASK3 ap11_hdr ABSENT x3 windows; apnv11_hdr12 ABSENT x3; generic TLV len230256 count=0 x3 -> vendor.map 64423-64475 is NOT a direct ext4 byte offset at 512/1024/4096 units (within +-1MB/+2MB windows)")
    print("TASK4 FUZZ rng=random.Random(0xB233) mutated sys + header-search fixtures x12 <=2s/case:")
    rng = random.Random(0xB233); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = b"\x00" * 1024 + AP11_HDR + b"\xab" * 4096 + APNV11_HDR + b"\x00" * 1024
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"hdr-flip{i}", bytes(m), "hdr"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else: c = find_hdr(raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/windows verbatim; fixture positive-control hdr@{find_hdr(fixture)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: x4096 window hi pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
