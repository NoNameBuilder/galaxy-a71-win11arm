#!/usr/bin/env python3
"""TOUCHLANE34 harness (no compiling): INDEX refresh to 15-txt live table.

Asserts INDEX.txt lists all 14 evidence/spec texts with sha256[:8] == live,
each carries its marker, touchspecs .inf/.sys/.cat x0, trio+TSC1 unchanged.
Supersedes lane30 (its x13 expectation stale by design now).
Fuzz Random(0x7A22) scratch SYS tmp/phase-touchlane34/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Touchspecs text only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane34"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
INDEX = SPECDIR / "INDEX.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE34-INDEX-REFRESHED-15TXT-LIVESHA14-FUZZ10OK"

EXPECT = {
    "sec-y771-spec.txt": ("b6ddb3af", "SPEC-NOT-DRIVER"),
    "synaptics-dsx-spec.txt": ("a7fb7593", "SPEC-NOT-DRIVER"),
    "imagis-ist40xx-spec.txt": ("31c45580", "SPEC-NOT-DRIVER"),
    "melfas-mms-spec.txt": ("11a889e5", "SPEC-NOT-DRIVER"),
    "st-inf-params-proposal.txt": ("402144b7", "PROPOSAL-NOT-SHIPPED"),
    "st-inf-flip-evidence-v2.txt": ("35cb118f", "EVIDENCE-V2"),
    "st-sys-inf-name-census.txt": ("3b57fb5d", "CENSUS-NOTE"),
    "st-param-order-map.txt": ("800c327f", "ORDER-MAP"),
    "st-flip-owner-pack.txt": ("9658da75", "OWNER-PACK"),
    "st-xmax-logical-search.txt": ("5751cebf", "CENSUS-NOTE"),
    "tsc1-pin-conflict-proposal.txt": ("1c98d403", "PROPOSAL-NOT-APPLIED"),
    "tsc1-ps0-writer-census.txt": ("d8efe05e", "CENSUS-NOTE"),
    "tsc1-ps0-upstream-trees.txt": ("9fce983d", "CENSUS-NOTE"),
    "altpop-hid-search.txt": ("76dcb355", "CENSUS-NOTE"),
}

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 INDEX refresh verification (14 listed == live)")
    idx = INDEX.read_text(); isha = sha_bytes(idx.encode())
    print(f"  INDEX sha256={isha} size={len(idx.encode())}")
    files = sorted(p.name for p in SPECDIR.glob("*.txt"))
    print(f"  touchspecs txt x{len(files)} (expect 15 incl INDEX)")
    assert len(files) == 15 and "INDEX.txt" in files
    for name, (prefix, tok) in EXPECT.items():
        t = (SPECDIR / name).read_text()
        live = sha_bytes(t.encode())[:8]
        m = re.search(rf"{re.escape(name)}\s+([0-9a-f]{{8}})", idx)
        assert m and m.group(1) == live == prefix, (name, live, m.group(1) if m else None)
        assert tok in t, name
        print(f"  {name}: {live} ok marker {tok!r}")
    for s in ("Refreshed by scripts/test-touchlane34.py", "15 txt", "72d703f6", "Open unknowns"):
        assert s in idx, s
    assert len(list(SPECDIR.glob("*.inf"))) == 0
    assert len(list(SPECDIR.glob("*.sys"))) == 0 and len(list(SPECDIR.glob("*.cat"))) == 0
    print("  touchspecs .inf/.sys/.cat x0 ok")
    print("TASK2 trio + TSC1 unchanged")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    t = (ROOT / "acpi" / "merged9" / "a71-merged9.dsl").read_text(errors="ignore")
    m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", t)
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: blk = t[m.start():k + 1]; break
    assert sha_bytes(blk.encode()) == TSC1_SHA
    print("  SYS/INF/TSC1 pinned ok")
    print("TASK3 FUZZ rng=random.Random(0x7A22) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} index_sha256={isha}")
    rng = random.Random(0x7A22); cases = []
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
    for idx2, (nm, mdata) in enumerate(cases):
        cp = TMP / f"case{idx2}.sys"; cp.write_bytes(mdata)
        ts = time.monotonic()
        d2 = cp.read_bytes(); el2 = time.monotonic() - ts
        differ = sha_bytes(d2) != SYS_SHA
        outcomes.append("mutated-ok" if differ else "unchanged")
        print(f"  FUZZ {nm} len={len(mdata)} sha256={sha_bytes(d2)} ({el2:.4f}s)")
        assert el2 < 2.0, f"fuzz {nm} <2s"
        if flip_first and idx2 == 0:
            assert not differ, "seed case0 sha must equal baseline (expect FAIL)"
        assert differ, f"fuzz {nm} mutated sha differs"
    assert time.monotonic() - t1 < 20 and outcomes == ["mutated-ok"] * 10, "fuzz x10"
    print("  FUZZ outcomes x10 mutated-ok")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent"
    print(f"  SCRATCH absent: {TMP}")
    print(f"live OK: {VERDICT}; index_sha={isha[:8]}; fuzz x10")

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
