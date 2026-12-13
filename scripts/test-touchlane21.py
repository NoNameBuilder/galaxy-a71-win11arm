#!/usr/bin/env python3
"""TOUCHLANE21 harness (no compiling): renewal-2 rollup lanes18-20.

Verifies: ST trio shas (INF 72d703f6 unchanged by lanes18-20, SYS 6cabb780),
TSC1 block 24e5a022 x4, touchspecs x6 texts (4 spec-not-driver + INF-params
proposal + pin-conflict proposal + PS0 census = 7 files), touchspecs .inf x0,
merged9 pin9 sole TSC1 / pin8 mixed census spot-check, all-DSL _PS0 defs x0,
scratch lanes18-20 absent. Fuzz Random(0x7A15) x10 <2s/case, baseline
verbatim; --seed FAIL rc1. Scratch removed all modes. Reads only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane21"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE21-ROLLUP-INF72D703F6-SYS6CABB780-TSC124E5A022-TOUCHSPECS7-FUZZ10OK-FRONTIER-EXHAUSTED"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 trio + TSC1 x4")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA, "INF unchanged lanes18-20 (no flip ship)"
    print(f"  SYS {SYS_SHA[:8]} ok; INF {INF_SHA[:8]} ok")
    for rel in ("acpi/extra-touchwin.dsl", "acpi/merged7/a71-merged7.dsl",
                "acpi/merged8/a71-merged8.dsl", "acpi/merged9/a71-merged9.dsl"):
        t = (ROOT / rel).read_text(errors="ignore")
        m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", t)
        j = t.index("{", m.start()); d = 0
        for k in range(j, len(t)):
            if t[k] == "{": d += 1
            elif t[k] == "}":
                d -= 1
                if d == 0: blk = t[m.start():k + 1]; break
        assert sha_bytes(blk.encode()) == TSC1_SHA, rel
    print("  TSC1 sha 24e5a022 x4 identical ok")
    print("TASK2 touchspecs x7 pinning")
    expect = {
        "sec-y771-spec.txt": ("SPEC-NOT-DRIVER", "TBD-UNTRACED"),
        "synaptics-dsx-spec.txt": ("SPEC-NOT-DRIVER", "TBD-UNTRACED"),
        "imagis-ist40xx-spec.txt": ("SPEC-NOT-DRIVER", "TBD-UNTRACED"),
        "melfas-mms-spec.txt": ("SPEC-NOT-DRIVER", "TBD-UNTRACED"),
        "st-inf-params-proposal.txt": ("PROPOSAL-NOT-SHIPPED", "DISCREPANCY candidate"),
        "tsc1-pin-conflict-proposal.txt": ("PROPOSAL-NOT-APPLIED", "SOLE claim"),
        "tsc1-ps0-writer-census.txt": ("CENSUS-NOTE", "x0 in all 15 files"),
    }
    files = sorted(p.name for p in SPECDIR.glob("*.txt"))
    print(f"  touchspecs txt x{len(files)}: {files}")
    assert files == sorted(expect), files
    for name, toks in expect.items():
        t = (SPECDIR / name).read_text()
        for tok in toks: assert tok in t, f"{name} missing {tok!r}"
        print(f"  {name} sha={sha_bytes(t.encode())[:8]} size={len(t.encode())} ok")
    assert len(list(SPECDIR.glob("*.inf"))) == 0
    n_inf = len(list((ROOT / "vendor" / "drivers").rglob("*.inf")))
    print(f"  touchspecs .inf x0; vendor .inf total={n_inf} (>=111)")
    assert n_inf >= 111
    print("TASK3 spot census: pin9 sole, PS0 defs x0 all DSL")
    m9 = (ROOT / "acpi" / "merged9" / "a71-merged9.dsl").read_text(errors="ignore")
    code = "\n".join(l.split("//")[0] for l in m9.splitlines())
    assert "GpioInt (Level, ActiveLow, Exclusive" in code
    for p in (ROOT / "acpi").rglob("*.dsl"):
        c = "\n".join(l.split("//")[0] for l in p.read_text(errors="ignore").splitlines())
        assert not re.search(r"Method\s*\(\s*_PS[03]", c), p
    print("  _PS0/_PS3 Method defs x0 across all DSL ok")
    for n in (18, 19, 20):
        d = ROOT / "tmp" / f"phase-touchlane{n}"
        assert not d.exists(), f"scratch lane{n} leftover"
    print("  scratch lanes18-20 absent ok")
    print("TASK4 FUZZ rng=random.Random(0x7A15) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA}")
    rng = random.Random(0x7A15); cases = []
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
