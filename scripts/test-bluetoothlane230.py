#!/usr/bin/env python3
"""BLUETOOTHLANE230 harness: vendor BT firmware header census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane230-live.log); harness re-reads
vendor files live (repo files) and asserts header triples.
Seed: --seed flips crnv21 A pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane230/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane230"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE230-BTFW-HDR10-ROME3-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
# name: (size, type, A, B)  header = u8 type + u24le len(=size-4) + u32 A + u32 B
HDR = {'apbtfw10.tlv': (56052, 1, 55792, 55768), 'apbtfw11.tlv': (230260, 1, 230000, 229976),
       'apnv10.bin': (1243, 4, 73730, 393218), 'apnv11.bin': (4875, 4, 910082, 393218),
       'crbtfw11.tlv': (29368, 1, 29108, 29084), 'crbtfw20.tlv': (56180, 1, 55920, 55896),
       'crbtfw21.tlv': (230260, 1, 230000, 229976), 'crnv11.bin': (2798, 4, 599810, 393218),
       'crnv20.bin': (3936, 4, 763138, 393218), 'crnv21.bin': (4710, 4, 928514, 393218)}
ROME1 = ['apbtfw10.tlv', 'crbtfw11.tlv', 'crbtfw20.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def hdr_of(d):
    if len(d) < 12: raise ValueError("short")
    return d[0], int.from_bytes(d[1:4], "little"), *struct.unpack_from("<II", d, 4)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_a = 928515 if flip_first else 928514
    assert HDR['crnv21.bin'][2] == exp_a, f"crnv21 A {exp_a} (baseline 928514; seed flips)"
    for nm, (sz, ty, A, B) in HDR.items():
        d = (BTDIR / nm).read_bytes()
        t, ln, a, b = hdr_of(d)
        assert len(d) == sz and t == ty and ln == sz - 4 and a == A and b == B, f"{nm} hdr verbatim"
        if ty == 1: assert A == ln - 256 and B == A - 24, f"{nm} TLV A/B relation"
        else: assert B == 393218, f"{nm} NVM B const"
    print(f"TASK2 header10 verbatim {sorted(HDR.items())}; all type/len24=size-4 live")
    print("TASK2 TLV(x5) A=len24-256 B=A-24; NVM(x5) B=393218 const (0x60002)")
    rome = [nm for nm in HDR if (BTDIR / nm).read_bytes().count(b"Rome Patch") == 1]
    assert sorted(rome) == ROME1, "Rome Patch x1 files"
    assert (BTDIR / "apbtfw11.tlv").read_bytes() == (BTDIR / "crbtfw21.tlv").read_bytes(), "ap11==cr21 bytes"
    a10, b20 = (BTDIR / "apbtfw10.tlv").read_bytes(), (BTDIR / "crbtfw20.tlv").read_bytes()
    eq = sum(1 for i in range(min(len(a10), len(b20))) if a10[i] == b20[i])
    print(f"TASK3 'Rome Patch' count==1 files {ROME1}; ap11==cr21 byte-identical; ap10-vs-cr20 eq={eq}/56052 sizes 56052/56180")
    print("TASK4 FUZZ rng=random.Random(0xB230) mutated sys + TLV-header fixtures x12 <=2s/case:")
    rng = random.Random(0xB230); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(4096); fx[0] = 1; fx[1:4] = (4710 - 4).to_bytes(3, "little"); struct.pack_into("<II", fx, 4, 928514, 393218)
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"hdr-flip{i}", bytes(m), "hdr"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = hdr_of(raw)
            except ValueError: c = ("bad",)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/hdr10 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: crnv21 A pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
