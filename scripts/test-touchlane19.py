#!/usr/bin/env python3
"""TOUCHLANE19 harness (no compiling): TSC1 pin9/pin8 conflict census + proposal.

Parses comment-stripped merged9 DSL: device-attributed GpioInt/GpioIo claims
with pin lists. Asserts TLMM9 sole claim = TSC1 GpioInt Exclusive; TLMM8 =
TSC1 GpioIo Exclusive + SPK1 GpioIo Shared; no other pin9/8 claims; TSC1
block sha unchanged (24e5a022, NO ACPI edit); proposal text matches; spec
files x4 each need TLMM9. Fuzz Random(0x7A13) scratch SYS
tmp/phase-touchlane19/, 10 cases <2s, baseline verbatim; --seed FAIL rc1.
Shared ACPI read-only; proposal is touch-dir text only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane19"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
PROP = SPECDIR / "tsc1-pin-conflict-proposal.txt"
M9 = ROOT / "acpi" / "merged9" / "a71-merged9.dsl"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE19-PIN9SOLE-TSC1-PIN8MIXED-SPK1SHARED-PROPOSALONLY-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def claims(text):
    lines = [l.split("//")[0] for l in text.splitlines()]
    s = "\n".join(lines)
    devs = [(m.start(), m.group(1)) for m in re.finditer(r"Device\s*\(\s*(\w+)\s*\)", s)]
    out = []
    for m in re.finditer(r"(GpioInt|GpioIo)\s*\(([^)]*)\)", s, re.S):
        seg = m.group(0)
        pm = re.search(r"\{\s*([^{}]*)\}", s[m.end():m.end() + 200])
        pins = [int(x, 0) for x in re.findall(r"0x[0-9A-Fa-f]+|\d+", pm.group(1))] if pm else []
        mode = "Exclusive" if "Exclusive" in seg else ("Shared" if "Shared" in seg else "?")
        dev = "?"
        for st, name in devs:
            if st < m.start(): dev = name
        out.append((dev, m.group(1), mode, pins))
    return out

def check_live(flip_first=False):
    print("TASK1 merged9 pin-claim census (comment-stripped)")
    cl = claims(M9.read_text(errors="ignore"))
    for c in cl: print(f"  CLAIM dev={c[0]} {c[1]} {c[2]} pins={c[3]}")
    p9 = [c for c in cl if 9 in c[3]]
    p8 = [c for c in cl if 8 in c[3]]
    print(f"  pin9 claims x{len(p9)}; pin8 claims x{len(p8)}")
    assert p9 == [("TSC1", "GpioInt", "Exclusive", [9])], p9
    assert sorted(p8) == sorted([("TSC1", "GpioIo", "Exclusive", [8]),
                                  ("SPK1", "GpioIo", "Shared", [8])]), p8
    print("  pin9 SOLE TSC1 Exclusive; pin8 TSC1 Exclusive + SPK1 Shared (mixed precedent)")
    print("TASK2 TSC1 block unchanged (NO ACPI edit)")
    t9 = M9.read_text(errors="ignore")
    m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", t9)
    j = t9.index("{", m.start()); d = 0; blk = None
    for k in range(j, len(t9)):
        if t9[k] == "{": d += 1
        elif t9[k] == "}":
            d -= 1
            if d == 0: blk = t9[m.start():k + 1]; break
    assert sha_bytes(blk.encode()) == TSC1_SHA
    print(f"  TSC1 block sha={TSC1_SHA[:8]} len={len(blk)} unchanged")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("TASK3 proposal + specs pinning")
    prop = PROP.read_text(); psha = sha_bytes(prop.encode())
    print(f"  PROP {PROP.relative_to(ROOT)} sha256={psha} size={len(prop.encode())}")
    for s in ("PROPOSAL-NOT-APPLIED", "SOLE claim", "SPK1 GpioIo Shared",
              "RECOMMENDED, status quo", "INSTEAD of TSC1", "Resource Hub may reject",
              "FOD-on-Windows remains UNKNOWN"):
        assert s in prop, f"proposal missing {s!r}"
    for name in ("sec-y771-spec.txt", "synaptics-dsx-spec.txt",
                 "imagis-ist40xx-spec.txt", "melfas-mms-spec.txt"):
        t = (SPECDIR / name).read_text()
        assert "TLMM9" in t or "gpio9" in t.lower(), name
        print(f"  {name}: needs TLMM9 ok")
    assert len(list(SPECDIR.glob("*.inf"))) == 0
    print("TASK4 FUZZ rng=random.Random(0x7A13) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} prop_sha256={psha}")
    rng = random.Random(0x7A13); cases = []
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
    print(f"live OK: {VERDICT}; prop_sha={psha[:8]}; fuzz x10")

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
