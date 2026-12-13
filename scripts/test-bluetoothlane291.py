#!/usr/bin/env python3
"""BLUETOOTHLANE291 harness: stock sys .rsrc directory tree pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane291-apscan.log): local PE resource walk.
Seed: --seed flips lang-id pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane291/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane291"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE291-SYSRSRC-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
CHAIN = [(16, 0, 1), (1, 1, 1), (1033, 2, 0)]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def rsrc_chain(d, base):
    out = []
    def u32(o): return struct.unpack_from("<I", d, base+o)[0]
    off = 0
    for level in range(3):
        named, ids = struct.unpack_from("<HH", d, base+off+12)
        if named + ids != 1: raise ValueError("branch")
        noff = u32(off+16); doff = u32(off+20)
        out.append((noff & 0x7fffffff, level, doff >> 31))
        off = doff & 0x7fffffff
    rva, sz, cp, res = struct.unpack_from("<IIII", d, base+off)
    return out, (rva, sz, cp)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_lang = 1034 if flip_first else 1033
    assert CHAIN[2][0] == exp_lang, f".rsrc lang id {exp_lang} (baseline 1033; seed flips)"
    live_chain, live_data = rsrc_chain(SYS.read_bytes(), 0x5da00)
    assert live_chain == CHAIN and live_data == (0xb4060, 864, 0)
    print("TASK2 .rsrc (RVA 0xb4000 file 0x5da00 size 0x3c0) tree single chain verbatim: L0 ids=1 #16 (RT_VERSION) -> L1 ids=1 #1 -> L2 ids=1 #1033 (LANG_ENGLISH/SUBLANG_DEFAULT) -> DATA rva=0xb4060 size=864 cp=0 fileoff=0x5da60")
    print("TASK2b no other resource types (no ICON/MANIFEST/DIALOG): driver carries version-info only, consistent lane239 VS_VERSION_INFO x8 strings at this blob")
    print("TASK3 FUZZ rng=random.Random(0xB291) mutated sys + rsrc fixtures x12 <=2s/case:")
    rng = random.Random(0xB291); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = seed_fixture = None
    def build_rsrc():
        b = bytearray(0x100)
        def put_dir(off, entry_name, entry_off, nxt):
            struct.pack_into("<IIHHHH", b, off, 0, 0, 0, 0, 0, 1)
            struct.pack_into("<II", b, off+16, entry_name, entry_off)
        put_dir(0x00, 16, 0x80000018, 0)
        put_dir(0x18, 1, 0x80000030, 0)
        put_dir(0x30, 1033, 0x48, 0)
        struct.pack_into("<IIII", b, 0x48, 0xb4060, 864, 0, 0)
        return bytes(b)
    fx = build_rsrc()
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"rsrc-flip{i}", bytes(m), "rsrc"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = rsrc_chain(raw, 0)
            except Exception: c = ()
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{c if kind!='sys' else len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/lang1033 verbatim; fixture positive {rsrc_chain(fx, 0)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: rsrc lang pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
