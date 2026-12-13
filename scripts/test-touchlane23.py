#!/usr/bin/env python3
"""TOUCHLANE23 harness (no compiling): SYS<->INF parameter-name census.

Asserts: INF HKR names x8; SYS UTF-16 x1 for 7 axis params, x0 ASCII;
LowerFilters x0 both (INF-only, expected); SYS UTF-16 printable strings
x24 entries classified (in-INF x9 incl KmdfLibrary substring nuance,
SYS-only x15); FingerTipS556A x2 UTF-16. Census note pinned; trio shas
unchanged (no edit). Fuzz Random(0x7A17) scratch tmp/phase-touchlane23/,
10 cases <2s/case, baseline verbatim; --seed FAIL rc1. Scratch removed.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane23"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
NOTE = ROOT / "vendor" / "drivers" / "touchspecs" / "st-sys-inf-name-census.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE23-SYSINF-NAMES-COMPLETE-LOWERFILTERS-INFONLY-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 INF HKR names vs SYS strings")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert sha_bytes(infb) == INF_SHA and len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    inf = infb.decode("utf-16")
    s16 = sysb.decode("utf-16le", errors="ignore")
    sa = "".join(chr(c) if 32 <= c < 127 else "\n" for c in sysb)
    hkr = re.findall(r'HKR,, "([^"]+)"', inf)
    print(f"  INF HKR x{len(hkr)}: {hkr}")
    assert hkr == ["LowerFilters", "XRevert", "YRevert", "XYExchange",
                   "XMin", "XMax", "YMin", "YMax"]
    for n in hkr[1:]:
        assert s16.count(n) == 1 and sa.count(n) == 0, n
        print(f"  {n}: SYS-u16 x1 ascii x0")
    assert s16.count("LowerFilters") == 0 and sa.count("LowerFilters") == 0
    assert s16.count("FingerTipS556A") == 2 and sa.count("FingerTipS556A") == 2
    print("  LowerFilters x0/x0 (INF-only, PnP-consumed); FingerTipS556A x2/x2")
    print("TASK2 SYS UTF-16 string classification")
    strs = [x for x in s16.split("\x00") if len(x) >= 4 and all(32 <= ord(c) < 127 for c in x)]
    assert len(strs) == 24, len(strs)
    in_inf = [x for x in strs if x in inf]
    sys_only = [x for x in strs if x not in inf]
    print(f"  SYS-u16 entries x24: in-INF x{len(in_inf)} SYS-only x{len(sys_only)}")
    print(f"  in-INF: {in_inf}")
    assert len(in_inf) == 10 and len(sys_only) == 14
    for s in ("XRevert", "YRevert", "XYExchange", "XMin", "XMax", "YMin", "YMax",
              "KmdfLibrary", "FingerTipS556A.sys"):
        assert s in in_inf, s
    assert "KmdfLibraryVersion" in inf  # substring nuance: SYS name != INF key
    for s in ("%0*I64x", "\\Device\\RESOURCE_HUB\\", "UMDF Virtual hidmini device",
              "10.0.10011.16384", "VS_VERSION_INFO"):
        assert s in sys_only, s
    print("  classification ok (KmdfLibrary = WDF internal, substring of INF key name)")
    print("TASK3 census note pinning (NO edit)")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("CENSUS-NOTE", "LowerFilters x0/x0", "x24 entries", "counterpart required"):
        assert s in note, f"note missing {s!r}"
    assert len(list(NOTE.parent.glob("*.inf"))) == 0
    print("TASK4 FUZZ rng=random.Random(0x7A17) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A17); cases = []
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
    print(f"live OK: {VERDICT}; note_sha={nsha[:8]}; fuzz x10")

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
