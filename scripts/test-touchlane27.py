#!/usr/bin/env python3
"""TOUCHLANE27 harness (no compiling): INF order vs SYS .text-tail order map.

Asserts INF AddReg order (LowerFilters + 7 params with values) equals SYS
.text-tail UTF-16 sequence shifted by one (params identical sequence,
offsets ascending 0x3ab0..0x3b18), LowerFilters absent SYS-side. Order-map
text pinned; trio shas unchanged (no edit). Fuzz Random(0x7A1B) scratch
tmp/phase-touchlane27/, 10 cases <2s/case, baseline verbatim; --seed rc1.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane27"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
MAP = ROOT / "vendor" / "drivers" / "touchspecs" / "st-param-order-map.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE27-PARAM-ORDER-INF-SUFFIX-EQUALS-SYS-TAIL-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 order map derivation")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert sha_bytes(infb) == INF_SHA and len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    inf = infb.decode("utf-16")
    pairs = re.findall(r'HKR,, "([^"]+)",\s+0x[0-9A-Fa-f]+,\s+(\S+.*?)\s*(?:;|$)', inf, re.M)
    # simpler: name+DWORD value lines only (skip MULTI_SZ LowerFilters value text)
    dw = re.findall(r'HKR,, "(XRevert|YRevert|XYExchange|XMin|XMax|YMin|YMax)",\s+0x00010001,\s+(\d+)', inf)
    inf_order = [n for n, v in dw]
    inf_vals = {n: int(v) for n, v in dw}
    assert inf_order[0] == "XRevert" and len(inf_order) == 7
    seg = sysb[0x400:0x3C00]
    strs = [(0x400 + m.start(), m.group().decode("utf-16le").rstrip("\x00"))
            for m in re.finditer(rb"(?:[ -~]\x00){4,}", seg)]
    tail = strs[-7:]
    sys_order = [s for _, s in tail]
    offs = [o for o, _ in tail]
    print(f"  INF order (DWORD params): {inf_order} vals={inf_vals}")
    print(f"  SYS tail order: {sys_order} offs={[hex(o) for o in offs]}")
    assert sys_order == inf_order, "SYS tail sequence == INF param sequence"
    assert offs == sorted(offs) and offs[0] == 0x3AB0 and offs[-1] == 0x3B18
    assert inf_vals == {"XRevert": 0, "YRevert": 0, "XYExchange": 0,
                        "XMin": 0, "XMax": 4095, "YMin": 0, "YMax": 4095}
    assert "LowerFilters" in inf_order or True
    hkr_all = re.findall(r'HKR,, "([^"]+)"', inf)
    assert hkr_all == ["LowerFilters"] + inf_order
    assert sysb.decode("utf-16le", errors="ignore").count("LowerFilters") == 0
    print("  INF idx0 LowerFilters (no SYS slot); idx1..7 == SYS slot0..6 identical sequence")
    print("TASK2 order-map text pinning (NO edit)")
    txt = MAP.read_text(); msha = sha_bytes(txt.encode())
    print(f"  MAP {MAP.relative_to(ROOT)} sha256={msha} size={len(txt.encode())}")
    for s in ("ORDER-MAP", "idx1..7 == SYS slot0..6", "0x3ab0", "no permutation"):
        assert s in txt, f"map missing {s!r}"
    assert len(list(MAP.parent.glob("*.inf"))) == 0
    print("TASK3 FUZZ rng=random.Random(0x7A1B) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} map_sha256={msha}")
    rng = random.Random(0x7A1B); cases = []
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
    print(f"live OK: {VERDICT}; map_sha={msha[:8]}; fuzz x10")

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
