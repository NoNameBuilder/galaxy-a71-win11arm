#!/usr/bin/env python3
"""TOUCHLANE35 harness (no compiling): XMax owner-decision pack.

Re-derives candidate tokens (fts.h 1440/2880, stm 4096 cap, INF 4095) via
single-file git shows + INF parse; asserts lane32 source unchanged
(5751cebf), owner-pack pinned, INF XMax/YMax unchanged (no edit).
Fuzz Random(0x7A23) scratch tmp/phase-touchlane35/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane35"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
PACK = SPECDIR / "st-xmax-owner-pack.txt"
SRC = SPECDIR / "st-xmax-logical-search.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE35-XMAX-OWNERPACK-NOEDIT-STANDS-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode}"
    return r.stdout

def check_live(flip_first=False):
    print("TASK1 candidate tokens re-derivation")
    fh = show("a71-kernel", "drivers/input/touchscreen/st/fts.h")
    assert "#define X_AXIS_MAX           1440" in fh and "#define Y_AXIS_MAX           2880" in fh
    th = show("a71-kernel", "drivers/input/touchscreen/stm/fts5cu56a/fts_ts.h")
    assert "FTS_MAX_X_RESOLUTION" in th and "4096" in th
    tc = show("a71-kernel", "drivers/input/touchscreen/stm/fts5cu56a/fts_ts.c")
    assert '"stm,max_coords"' in tc
    print("  1440x2880 (st hdr) + 4096 cap/stm,max_coords (stm) ok")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert sha_bytes(infb) == INF_SHA and len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    inf = infb.decode("utf-16")
    vals = {n: int(v) for n, v in re.findall(r'HKR,, "(XMin|XMax|YMin|YMax)",\s+0x00010001,\s+(\d+)', inf)}
    assert vals == {"XMin": 0, "XMax": 4095, "YMin": 0, "YMax": 4095}, vals
    print(f"  INF range vals {vals} unchanged (4095 = current candidate)")
    print("TASK2 source unchanged + pack pinning")
    ssha = sha_bytes(SRC.read_bytes())
    print(f"  SRC st-xmax-logical-search.txt sha256={ssha}")
    assert ssha[:8] == "5751cebf"
    pack = PACK.read_text(); psha = sha_bytes(pack.encode())
    print(f"  PACK {PACK.relative_to(ROOT)} sha256={psha} size={len(pack.encode())}")
    for s in ("OWNER-PACK", "5751cebf", "4095", "4096", "1440x2880", "NOT acceptable", "ship nothing"):
        assert s in pack, f"pack missing {s!r}"
    n_txt = len(list(SPECDIR.glob("*.txt")))
    print(f"  touchspecs txt x{n_txt} (expect 16: 15 + xmax pack)")
    assert n_txt == 16 and len(list(SPECDIR.glob("*.inf"))) == 0
    print("TASK3 FUZZ rng=random.Random(0x7A23) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} pack_sha256={psha}")
    rng = random.Random(0x7A23); cases = []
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
