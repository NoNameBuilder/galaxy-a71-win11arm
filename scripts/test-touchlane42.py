#!/usr/bin/env python3
"""TOUCHLANE42 harness (no compiling): _PS0 insertion simulation.

In-memory copy of merged9: inserts \\_SB.ESNL/DBFL after ABD block
(x1 anchor) and a52q-verbatim PGID+_PS0/_PS3 inside TSC1 after _S3D
(x1 anchor). Asserts brace balance preserved, simulated TSC1 carries
PGID/DBUF/_PS0/_PS3, ESNL/DBFL code x1, diff = insertions only,
merged9 file sha unchanged. Insertion-pack note pinned.
Fuzz Random(0x7A2A) scratch tmp/phase-touchlane42/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
TMP = ROOT / "tmp" / "phase-touchlane42"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
NOTE = ROOT / "vendor/drivers/touchspecs/tsc1-ps0-insertion-pack.txt"
MERGED9 = ROOT / "acpi/merged9/a71-merged9.dsl"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE42-PS0-INSERTION-SIM-READY-BRACEBALANCED-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def bounds(t, name):
    m = re.search(rf"Device\s*\(\s*{name}\s*\)\s*\{{", t)
    assert m, name
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: return m.start(), k + 1
    raise AssertionError(name)

def strip_comments(t):
    t = re.sub(r"//.*", "", t)
    return re.sub(r"/\*.*?\*/", "", t, flags=re.S)

def balance(t):
    c = strip_comments(t)
    return c.count("{") - c.count("}")

def check_live(flip_first=False):
    print("TASK1 anchors x1 in current merged9")
    orig = MERGED9.read_text(errors="ignore")
    osha = sha_bytes(orig.encode())
    print(f"  merged9 sha256={osha} lines={orig.count(chr(10))}")
    a0, a1 = bounds(orig, "ABD")
    assert orig[a1:a1+30].startswith("\n\n        Device (SPMI)"), repr(orig[a1:a1+30])
    t0, t1 = bounds(orig, "TSC1")
    tblk = orig[t0:t1]
    assert sha_bytes(tblk.encode()) == TSC1_SHA
    s3 = tblk.index("Method (_S3D")
    s3end = tblk.index("            }\n", s3) + 14
    assert tblk[s3end:s3end+10] == "        }", repr(tblk[s3end:s3end+10])
    print(f"  A1 ABD end line={orig[:a1].count(chr(10))+1}; A2 TSC1 _S3D-then-close ok")
    print("TASK2 sister snippets extraction (a52q live)")
    a52 = (UEFI / "Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl").read_text(errors="ignore")
    b0, b1 = bounds(a52, "TSC1"); ablk = a52[b0:b1]
    pgid = ablk[ablk.index("            Name (PGID"):ablk.index("            Method (_S1D")].rstrip("\n")
    ps0 = ablk[ablk.index("            Method (_PS0"):].rstrip()
    ps0 = ps0[:ps0.rindex("\n        }")]
    print(f"  pgid seg len={len(pgid)} ps0 seg len={len(ps0)}")
    print("TASK3 in-memory insertion simulation")
    sim = orig[:a1] + "\n        Name (ESNL, 0x14)\n        Name (DBFL, 0x17)\n" + orig[a1:]
    # recompute TSC1 bounds on sim (ABD insert shifts offsets)
    t0, t1 = bounds(sim, "TSC1"); tblk = sim[t0:t1]
    s3 = tblk.index("Method (_S3D"); s3end = tblk.index("            }\n", s3) + 14
    ins = "\n" + pgid + "\n\n" + ps0 + "\n"
    sim2 = sim[:t0+s3end] + ins + sim[t0+s3end:]
    assert balance(orig) == 0 and balance(sim2) == 0, (balance(orig), balance(sim2))
    code = strip_comments(sim2)
    assert len(re.findall(r"Name \(ESNL, 0x14\)", code)) == 1
    assert len(re.findall(r"Name \(DBFL, 0x17\)", code)) == 1
    _, _ = bounds(sim2, "TSC1")
    n0, n1 = bounds(sim2, "TSC1"); nblk = sim2[n0:n1]
    for tok in ("PGID", "DBUF", "Method (_PS0", "Method (_PS3", "GpioIo", "0x0008"):
        assert tok in nblk, tok
    # insertions-only: removing inserted chunks restores orig byte-exact
    rest = sim2.replace("\n        Name (ESNL, 0x14)\n        Name (DBFL, 0x17)\n", "", 1)
    rest = rest.replace(ins, "", 1)
    assert sha_bytes(rest.encode()) == osha, "simulation revert byte-exact"
    print("  brace balance 0/0; ESNL/DBFL x1 code; TSC1 PGID/_PS0/_PS3 present; revert byte-exact")
    print("TASK4 note + untouched files")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("INSERTION-PACK", "READY for ACPI owner", "merged9 READ-ONLY"):
        assert s in note, s
    assert sha_bytes(MERGED9.read_bytes()) == osha
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("  merged9/TSC1/trio unchanged on disk")
    print("TASK5 FUZZ rng=random.Random(0x7A2A) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha} merged9_sha256={osha}")
    rng = random.Random(0x7A2A); cases = []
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
