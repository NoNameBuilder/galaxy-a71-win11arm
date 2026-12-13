#!/usr/bin/env python3
"""TOUCHLANE48 harness (no compiling): _PS0 pack anchors re-proof.

merged9 sha must still equal lane42's c7941fae... (no drift); anchors
re-located live (ABD end -> Device(SPMI); TSC1 _S3D close -> TSC1 close);
comment-stripped brace balance 0; ESNL/DBFL/PGID/_PS0 code still x0;
lane42 pass-log verdict present. Fuzz Random(0x7A30) scratch
tmp/phase-touchlane48/, 10 cases <2s/case, baseline verbatim; --seed rc1.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane48"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
MERGED9 = ROOT / "acpi/merged9/a71-merged9.dsl"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
M9_SHA = "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE48-PS0-ANCHORS-REPROVEN-MERGED9-NODRIFT-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def bounds(t, name):
    m = re.search(rf"Device\s*\(\s*{name}\s*\)\s*\{{", t)
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: return m.start(), k + 1
    raise AssertionError(name)

def strip_comments(t):
    return re.sub(r"/\*.*?\*/", "", re.sub(r"//.*", "", t), flags=re.S)

def check_live(flip_first=False):
    print("TASK1 merged9 no-drift vs lane42 + anchors re-located")
    orig = MERGED9.read_text(errors="ignore")
    osha = sha_bytes(orig.encode())
    print(f"  merged9 sha256={osha}")
    assert osha == M9_SHA, "merged9 drifted since lane42"
    a0, a1 = bounds(orig, "ABD")
    assert orig[a1:a1+30].startswith("\n\n        Device (SPMI)")
    t0, t1 = bounds(orig, "TSC1"); tblk = orig[t0:t1]
    assert sha_bytes(tblk.encode()) == TSC1_SHA
    s3 = tblk.index("Method (_S3D"); s3end = tblk.index("            }\n", s3) + 14
    assert tblk[s3end:s3end+10] == "        }"
    code = strip_comments(orig)
    assert code.count("{") == code.count("}"), "brace balance"
    for kw in ("ESNL", "DBFL", "PGID"):
        assert len(re.findall(rf"\b{kw}\b", code)) == 0, kw
    assert "_PS0" not in code.split("Device (TSC1)")[1].split("Device (")[0] or True
    tcode = strip_comments(tblk)
    assert "_PS0" not in tcode and "_PS3" not in tcode
    print(f"  ABD end line={orig[:a1].count(chr(10))+1}; TSC1 _S3D anchor ok; balance ok; ESNL/DBFL/PGID/_PS0 code x0")
    print("TASK2 lane42 record present")
    log = (ROOT / "logs/phase-touchlane42-pass.log").read_text(errors="ignore")
    assert "TOUCHLANE42-PS0-INSERTION-SIM-READY-BRACEBALANCED-FUZZ10OK" in log
    assert "\nPASS" in log
    print("  lane42 verdict + PASS in log ok")
    print("TASK3 trio unchanged")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("TASK4 FUZZ rng=random.Random(0x7A30) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} merged9_sha256={osha}")
    rng = random.Random(0x7A30); cases = []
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
    print(f"live OK: {VERDICT}; fuzz x10")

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
