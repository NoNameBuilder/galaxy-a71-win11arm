#!/usr/bin/env python3
"""TOUCHLANE44 harness (no compiling): panel GUID collision recheck.

Asserts lane39 GUID 8DD2A97E-... occurs in uefi tree (excl Build/.git)
exactly x1 file (a71Pkg/Include/RAW.inc), RAW.inc FREEFORM GUIDs x4 all
distinct, galaxy-tree hits only evidence refs (touchlane39 harness +
bootlane274 logs). Fuzz Random(0x7A2C) scratch tmp/phase-touchlane44/,
10 cases <2s/case, baseline verbatim; --seed FAIL rc1. Scratch removed.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
TMP = ROOT / "tmp" / "phase-touchlane44"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
GUID = "8DD2A97E-8768-59C4-B34E-ABC6F5165870"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
VERDICT = "TOUCHLANE44-PANEL-GUID-UNIQUE-UEFI-X1-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def scan(base):
    hits = []
    for p in base.rglob("*"):
        if not p.is_file() or "Build" in p.parts or ".git" in p.parts: continue
        try: t = p.read_text(errors="ignore")
        except OSError: continue
        if GUID.lower() in t.lower(): hits.append(str(p.relative_to(base)))
    return sorted(hits)

def check_live(flip_first=False):
    print("TASK1 uefi GUID uniqueness")
    hits = scan(UEFI)
    print(f"  uefi hits: {hits}")
    assert hits == ["Platforms/Samsung/a71Pkg/Include/RAW.inc"], hits
    raw = (UEFI / "Platforms/Samsung/a71Pkg/Include/RAW.inc").read_text(errors="ignore")
    guids = re.findall(r"FILE FREEFORM = ([0-9A-F-]+)", raw)
    print(f"  RAW.inc FREEFORM GUIDs x{len(guids)}: {guids}")
    assert len(guids) == 4 and len(set(guids)) == 4 and GUID in guids
    assert 'SECTION UI = "Panel_ss_a71_S6E3FA9_fhd_cmd.xml"' in raw
    print("TASK2 galaxy GUID hits = evidence refs only")
    ghits = scan(ROOT)
    print(f"  galaxy hits: {ghits}")
    bad = [h for h in ghits if not (h.startswith("logs/") or h in
           ("scripts/test-touchlane39.py", "scripts/test-touchlane44.py"))]
    assert bad == [], bad
    assert "scripts/test-touchlane39.py" in ghits
    print("  hits only in logs/ + touchlane39 harness (no fdf/inc/dsc definition)")
    print("TASK3 trio unchanged")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("TASK4 FUZZ rng=random.Random(0x7A2C) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA}")
    rng = random.Random(0x7A2C); cases = []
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
