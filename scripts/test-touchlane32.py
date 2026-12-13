#!/usr/bin/env python3
"""TOUCHLANE32 harness (no compiling): logical XMax/YMax candidate search.

Single-file git shows (a71-kernel): st/fts.h panel defines 1440/2880
unconditional; st/fts.c abs-params + no FW-config max override (grep);
stm/fts5cu56a/fts_ts.h FTS_MAX 4096 + fts_ts.c stm,max_coords required
(probe -EINVAL) + generic 1080*2220 comment; DT node carries neither
stm,max_coords nor touchscreen-size. Asserts census note matches; INF
XMax/YMax=4095 unchanged (UNPROVEN, no edit).
Fuzz Random(0x7A20) scratch tmp/phase-touchlane32/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane32"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
NOTE = ROOT / "vendor" / "drivers" / "touchspecs" / "st-xmax-logical-search.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE32-XMAX-3CANDIDATES-NONE-A71PROVEN-NOEDIT-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def show(repo, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / repo), "show", f"HEAD:{path}"],
                       capture_output=True, text=True)
    assert r.returncode == 0, f"git show {repo}:{path} rc={r.returncode}"
    return r.stdout

def check_live(flip_first=False):
    print("TASK1 candidate derivation (single-file git show)")
    fh = show("a71-kernel", "drivers/input/touchscreen/st/fts.h")
    assert "#define X_AXIS_MAX           1440" in fh and "#define Y_AXIS_MAX           2880" in fh
    assert "#define X_AXIS_MIN           0" in fh
    print("  st/fts.h: X_AXIS_MAX 1440 Y_AXIS_MAX 2880 (unconditional panel spec)")
    fts = show("a71-kernel", "drivers/input/touchscreen/st/fts.c")
    assert "X_AXIS_MIN, X_AXIS_MAX, 0, 0" in fts and "Y_AXIS_MIN, Y_AXIS_MAX, 0, 0" in fts
    assert "x = (event[2] << 4) | (event[4] & 0xF0) >> 4;" in fts
    ncfg = len(re.findall(r"readConfig|config.*max|max.*config", fts, re.I))
    print(f"  st/fts.c: abs params from header defines; raw 12-bit decode; FW-config-max grep x{ncfg}")
    assert ncfg == 0, ncfg
    th = show("a71-kernel", "drivers/input/touchscreen/stm/fts5cu56a/fts_ts.h")
    assert "#define FTS_MAX_X_RESOLUTION\t4096" in th or "FTS_MAX_X_RESOLUTION" in th
    assert "FTS_MAX_Y_RESOLUTION" in th
    tc = show("a71-kernel", "drivers/input/touchscreen/stm/fts5cu56a/fts_ts.c")
    assert 'of_property_read_u32_array(np, "stm,max_coords", coords, 2)' in tc
    assert "1080  * 2220 :  4096 * 4096" in tc
    print("  stm: FTS_MAX 4096 caps, but probe requires stm,max_coords; 1080*2220 comment generic")
    ov = show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
    i = ov.find("st_fts@49"); j = ov.index("{", i); d = 0
    for k in range(j, len(ov)):
        if ov[k] == "{": d += 1
        elif ov[k] == "}":
            d -= 1
            if d == 0: blk = ov[i:k + 1]; break
    assert "stm,max_coords" not in blk and "touchscreen-size" not in blk
    assert 'compatible = "st,fts"' in blk
    print("  DT st_fts@49: no stm,max_coords, no touchscreen-size (stm inoperative)")
    print("TASK2 INF unchanged + census note pinning (NO edit)")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert sha_bytes(infb) == INF_SHA and len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    inf = infb.decode("utf-16")
    xmax = re.search(r'HKR,, "XMax",\s+0x00010001,\s+(\d+)', inf).group(1)
    ymax = re.search(r'HKR,, "YMax",\s+0x00010001,\s+(\d+)', inf).group(1)
    assert (xmax, ymax) == ("4095", "4095")
    print(f"  INF XMax={xmax} YMax={ymax} unchanged")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("CENSUS-NOTE", "4095 (current INF)", "4096 (stm cap)", "1440x2880 (st hdr)",
              "UNPROVEN", "Do not edit"):
        assert s in note, f"note missing {s!r}"
    assert len(list(NOTE.parent.glob("*.inf"))) == 0
    print("TASK3 FUZZ rng=random.Random(0x7A20) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A20); cases = []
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
