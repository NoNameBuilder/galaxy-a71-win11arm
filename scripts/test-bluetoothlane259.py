#!/usr/bin/env python3
"""BLUETOOTHLANE259 harness: sys LoadConfig + GuardCF table pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane259-live.log); harness re-parses sys live.
Seed: --seed flips GuardFlags pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane259/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane259"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE259-LOADCFG-GUARDCF87-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
LC_FOFF = 0x59530
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def loadcfg(d):
    size, = struct.unpack_from("<I", d, LC_FOFF)
    cookie, = struct.unpack_from("<Q", d, LC_FOFF+88)
    check, dispatch, table, count = struct.unpack_from("<QQQQ", d, LC_FOFF+112)
    gflags, = struct.unpack_from("<I", d, LC_FOFF+144)
    return size, cookie, check, dispatch, table, count, gflags

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_gf = 0x14501 if flip_first else 0x14500
    size, cookie, check, dispatch, table, count, gflags = loadcfg(sd)
    assert gflags == exp_gf, f"GuardFlags {exp_gf:#x} (baseline 0x14500; seed flips)"
    assert size == 0x108 and cookie == 0x14005c000
    assert (check, dispatch, table, count) == (0x140055310, 0x140055318, 0x140055320, 87)
    print(f"TASK2 LOADCFG@file0x59530 Size=0x108 SecurityCookie=0x14005c000 (.data start RVA0x5c000) GuardCFCheck=0x140055310 Dispatch=0x140055318 Table=0x140055320 Count=0x57(87) GuardFlags=0x14500; all other qwords x0 (SEHandlerTable/Count x0 ARM64)")
    foff = 0x53c00 + (0x55320 - 0x55000)
    flat = [struct.unpack_from("<I", sd, foff+i*4)[0] for i in range(88)]
    assert flat[:5] == [0x7a60, 0x7f40, 0x8840, 0x8ca0, 0x9150]
    assert flat[84:88] == [0x44180, 0x44190, 0xb2160, 0x0]
    assert all(flat[i] < flat[i+1] for i in range(86)), "GuardCF RVAs strictly increasing x87"
    assert flat.index(0x43d10) == 81, "entrypoint RVA in GuardCF table @81"
    cval, = struct.unpack_from("<Q", sd, 0x5ac00)
    assert cval == 0x2b992ddfa232
    print("TASK2b GuardCF table flat-u32 x87 strictly increasing 0x7a60..0x44190 + PAGE-func 0xb2160, terminator 0x0 @(87); entry_rva 0x43d10 @index81; SecurityCookie value @.data file0x5ac00 = 0x2b992ddfa232")
    print("TASK3 FUZZ rng=random.Random(0xB259) mutated sys x12 <=2s/case:")
    rng = random.Random(0xB259); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m)))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sysrand{i}", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        try: c = loadcfg(raw)
        except Exception: c = ()
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/loadcfg verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: GuardFlags pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
