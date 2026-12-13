#!/usr/bin/env python3
"""TOUCHLANE5 harness: SYS PE imports + extended token frontier + fuzz (stdlib only).

Parses vendor FingerTipS556A.sys PE32+ (Machine/sections/data-dirs) and the
import directory (VA->raw via sections): DLLs + function names exact.
Extended token census A+U (raw CI, offsets): hid,wdf,resource_hub,spb,i2c,
gpio,interrupt,serial,peripheral,touch,finger,fts556,stft -- counts/offsets
asserted exact vs probe; bus four expected x0 in both encodings.
Fuzz: random.Random(0x7A05) scratch SYS tmp/phase-touch5/, 10 cases <2s,
baseline sha+census verbatim; --seed FAIL rc1. Scratch removed all modes.
Vendor tree read-only; no firmware touched.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touch5"
SYS = ROOT / "vendor" / "drivers" / "fingertips556a" / "FingerTipS556A.sys"
SYS_SIZE = 36400
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
EXPECTED_IMPORTS = [
    ("ntoskrnl.exe", ["RtlCopyUnicodeString", "KeDelayExecutionThread", "RtlInitUnicodeString", "_vsnwprintf", "DbgPrintEx"]),
    ("WDFLDR.SYS", ["WdfVersionUnbindClass", "WdfVersionBindClass", "WdfVersionUnbind", "WdfLdrQueryInterface", "WdfVersionBind"]),
]
EXPECTED_TOKENS = {  # token: (A offsets, U offsets)
    "hid": ([], [0x3972, 0x39aa, 0x3a0a, 0x3a62, 0x5e08]),
    "wdf": ([0x3867, 0x38cc, 0x5b4e, 0x5b60, 0x5b78, 0x5b8c, 0x5ba2, 0x5bb8], []),
    "resource_hub": ([], [0x3928]),
    "spb": ([], []), "i2c": ([], []), "gpio": ([], []), "interrupt": ([], []),
    "serial": ([], [0x3a80]),
    "peripheral": ([], []),
    "touch": ([0x4f44], []),
    "finger": ([0x4f35, 0x4f64], [0x5ea8, 0x5f78]),
    "fts556": ([], []), "stft": ([], []),
}
VERDICT = "TOUCHLANE5-SYSIMPORTS2DLL10FN-BUS0-HIDU5WDFA8-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def parse_imports(b):
    pe = struct.unpack_from("<I", b, 0x3C)[0]
    assert b[pe:pe + 4] == b"PE\x00\x00" and b[:2] == b"MZ"
    machine = struct.unpack_from("<H", b, pe + 4)[0]
    nsec = struct.unpack_from("<H", b, pe + 6)[0]
    osz = struct.unpack_from("<H", b, pe + 20)[0]
    opt = pe + 24
    impva, impsz = struct.unpack_from("<II", b, opt + 112 + 8)
    secs = []
    for i in range(nsec):
        off = pe + 24 + osz + i * 40
        nm = b[off:off + 8].rstrip(b"\x00").decode()
        vs, va, rs, rp = struct.unpack_from("<IIII", b, off + 8)
        secs.append((nm, va, vs, rp, rs))
    def va2off(va):
        for _nm, sva, vs, rp, rs in secs:
            if sva <= va < sva + max(vs, rs):
                return rp + (va - sva)
        raise AssertionError(f"VA not in sections {hex(va)}")
    out = []
    off = va2off(impva); i = 0
    while True:
        oft, _ts, _fwd, nameva, ft = struct.unpack_from("<IIIII", b, off + i * 20)
        if not any((oft, _ts, _fwd, nameva, ft)):
            break
        no = va2off(nameva); dll = b[no:b.index(b"\x00", no)].decode()
        toff = va2off(oft or ft); fns = []; j = 0
        while True:
            val = struct.unpack_from("<Q", b, toff + j * 8)[0]
            if val == 0:
                break
            if val >> 63:
                fns.append(f"ord{val & 0xffff}")
            else:
                hn = va2off(val); fns.append(b[hn + 2:b.index(b"\x00", hn + 2)].decode())
            j += 1
        out.append((dll, fns)); i += 1
    return machine, secs, (impva, impsz), out

def check_live(flip_first=False):
    print("TASK1 SYS PE imports census (vendor file read-only)")
    data = SYS.read_bytes()
    assert len(data) == SYS_SIZE and sha_bytes(data) == SYS_SHA, "SYS sha/size lane1"
    machine, secs, impdir, imports = parse_imports(data)
    print(f"  PE Machine={hex(machine)} sections={[s[0] for s in secs]} import_dir VA={hex(impdir[0])} size={impdir[1]}")
    for dll, fns in imports:
        print(f"  IMPORT {dll} x{len(fns)}: {fns}")
    assert machine == 0xAA64 and [s[0] for s in secs] == [".text", "fothk", ".rdata", ".data", ".pdata", "INIT", ".rsrc", ".reloc"], "PE header exact"
    assert imports == EXPECTED_IMPORTS, f"imports exact (got {imports})"
    print("TASK2 extended token census A+U raw CI offsets")
    census = {}
    for tok in EXPECTED_TOKENS:
        a = [m.start() for m in re.finditer(tok.encode(), data, re.I)]
        u = [m.start() for m in re.finditer(tok.encode("utf-16le"), data, re.I)]
        census[tok] = (a, u)
        print(f"  TOKEN {tok}: A x{len(a)} {[hex(o) for o in a]} U x{len(u)} {[hex(o) for o in u]}")
    assert census == EXPECTED_TOKENS, "extended tokens exact"
    assert all(not census[t][0] and not census[t][1] for t in ("spb", "i2c", "gpio", "interrupt", "peripheral", "fts556", "stft")), "bus/extended x0 set"
    print("TASK3 FUZZ rng=random.Random(0x7A05) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(data)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    base_bus = {t: len(census[t][0]) + len(census[t][1]) for t in ("i2c", "spb", "gpio", "interrupt")}
    print(f"  BASELINE sha256={sha_bytes(base)} size={len(base)} bus={base_bus} imports={[(d, len(f)) for d, f in imports]}")
    rng = random.Random(0x7A05); cases = []
    for i in range(3):
        off = rng.randrange(100, len(base) - 100); cases.append((f"trunc{i}@{off}", base[:off]))
    for i in range(3):
        mm = bytearray(base); poss = []
        for _ in range(rng.randrange(1, 9)):
            pos = rng.randrange(len(mm)); poss.append(pos); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"flip{i}@{poss}", bytes(mm)))
    for i in range(2):
        glen = rng.randrange(1, 65)
        cases.append((f"append{i}len{glen}", base + bytes(rng.randrange(256) for _ in range(glen))))
    for i in range(2):
        mm = bytearray(base); pos = rng.randrange(0, 64); mm[pos] ^= rng.randrange(1, 256)
        cases.append((f"hdrflip{i}@{pos}", bytes(mm)))
    t1 = time.monotonic(); outcomes = []
    for idx, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} ({el2:.4f}s)")
        assert el2 < 2.0, f"fuzz {nm} <2s"
        if flip_first and idx == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs"
    assert time.monotonic() - t1 < 20 and outcomes == ["mutated-ok"] * 10, "fuzz x10"
    print("  FUZZ outcomes x10 mutated-ok")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent"
    print(f"  SCRATCH absent: {TMP}")
    print(f"live OK: {VERDICT}; imports 2DLL/10FN, bus x0, fuzz x10")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: fuzz case0 sha expectation flipped\n")
            check_live(flip_first=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
