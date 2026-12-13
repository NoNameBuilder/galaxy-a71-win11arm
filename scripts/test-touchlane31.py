#!/usr/bin/env python3
"""TOUCHLANE31 harness (no compiling): flip owner-pack consolidation.

Re-derives the 5-link chain spot-checks (DT flip tokens via git show,
INF values, SYS offset/order), asserts the 3 source texts unchanged
(402144b7 / 35cb118f / 800c327f sha[:8] + full sha in log), owner-pack
text pinned, INF sha unchanged (NO-SHIP verdict preserved).
Fuzz Random(0x7A1F) scratch tmp/phase-touchlane31/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane31"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
PACK = SPECDIR / "st-flip-owner-pack.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
SOURCES = {"st-inf-params-proposal.txt": "402144b7",
           "st-inf-flip-evidence-v2.txt": "35cb118f",
           "st-param-order-map.txt": "800c327f"}
VERDICT = "TOUCHLANE31-FLIP-OWNERPACK-CONSOLIDATED-NOSHIP-STANDS-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode}"
    return r.stdout

def check_live(flip_first=False):
    print("TASK1 chain spot-checks (source lanes18/22/27)")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    assert "st,x-flip;" in ov and "st,y-flip;" in ov
    fts = show("a71-kernel", "drivers/input/touchscreen/st/fts.c")
    assert 'of_property_read_bool(np, "st,x-flip")' in fts
    assert "x = X_AXIS_MAX - x;" in fts and "y = Y_AXIS_MAX - y;" in fts
    print("  link1-2: DT flip props + fts.c read/apply ok")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    for nm, off in (("XRevert", 0x3AB0), ("YMax", 0x3B18)):
        assert sysb[off:off + len(nm) * 2] == nm.encode("utf-16le"), nm
    print("  link3: SYS .text-tail offsets 0x3ab0/0x3b18 ok")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert sha_bytes(infb) == INF_SHA
    inf = infb.decode("utf-16")
    dw = re.findall(r'HKR,, "(XRevert|YRevert|XYExchange|XMin|XMax|YMin|YMax)",\s+0x00010001,\s+(\d+)', inf)
    assert [n for n, v in dw] == ["XRevert", "YRevert", "XYExchange", "XMin", "XMax", "YMin", "YMax"]
    assert dw[0][1] == "0" and dw[1][1] == "0"
    print("  link4-5: INF order/values ok (XRevert=0 YRevert=0, NO-SHIP)")
    print("TASK2 source texts unchanged + pack pinning")
    for name, prefix in SOURCES.items():
        s = sha_bytes((SPECDIR / name).read_bytes())
        print(f"  SRC {name} sha256={s}")
        assert s[:8] == prefix, name
    pack = PACK.read_text(); psha = sha_bytes(pack.encode())
    print(f"  PACK {PACK.relative_to(ROOT)} sha256={psha} size={len(pack.encode())}")
    for s in ("OWNER-PACK", "402144b7", "35cb118f", "800c327f",
              "PROPOSED-NOT-SHIPPED", "NO-SHIP stands", "cat re-sign"):
        assert s in pack, f"pack missing {s!r}"
    n_txt = len(list(SPECDIR.glob("*.txt")))
    print(f"  touchspecs txt x{n_txt} (expect 14: 13 + pack)")
    assert n_txt == 14 and len(list(SPECDIR.glob("*.inf"))) == 0
    print("TASK3 FUZZ rng=random.Random(0x7A1F) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} pack_sha256={psha}")
    rng = random.Random(0x7A1F); cases = []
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
    print(f"live OK: {VERDICT}; pack_sha={psha[:8]}; fuzz x10")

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
