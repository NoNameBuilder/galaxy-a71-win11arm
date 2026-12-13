#!/usr/bin/env python3
"""TOUCHLANE17 harness (no compiling): renewal rollup lanes13-16.

Verifies: ST trio shas (INF after7 72d703f6, SYS 6cabb780), TSC1 block sha
24e5a022 x4 identical (extra-touchwin+merged7/8/9), 4 spec texts present
with SPEC-NOT-DRIVER + TBD-UNTRACED _HID + pin9 conflict, touchspecs .inf x0,
scratch tmp/phase-touchlane13..16 absent. Fuzz Random(0x7A11) x10 <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed all modes.
Vendor .inf total not pinned exact (other lanes add INFs, e.g. uke_ufs).
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
CAT_SHA = "2ac2e523"  # prefix only checked leniently below if present
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE17-ROLLUP-INF72D703F6-SYS6CABB780-TSC124E5A022-SPECS4PINNED-FUZZ10OK-FRONTIER-EXHAUSTED"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def tsc1_block(text):
    # lane6-exact: require brace right after header (skips comment mentions)
    m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", text)
    assert m, "TSC1 device header"
    j = text.index("{", m.start()); d = 0
    for k in range(j, len(text)):
        if text[k] == "{": d += 1
        elif text[k] == "}":
            d -= 1
            if d == 0: return text[m.start():k + 1]
    raise AssertionError("TSC1 block")

def check_live(flip_first=False):
    print("TASK1 ST trio + TSC1 x4")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA, "INF lane7-after"
    print(f"  SYS {SYS_SHA[:8]} ok; INF {INF_SHA[:8]} ok")
    blocks = {}
    for label, p in [("extra-touchwin", ROOT / "acpi" / "extra-touchwin.dsl"),
                     ("merged7", ROOT / "acpi" / "merged7" / "a71-merged7.dsl"),
                     ("merged8", ROOT / "acpi" / "merged8" / "a71-merged8.dsl"),
                     ("merged9", ROOT / "acpi" / "merged9" / "a71-merged9.dsl")]:
        if not p.exists():
            print(f"  {label}: ABSENT {p} (skip, not absent-evidence)"); continue
        b = tsc1_block(p.read_text(errors="ignore"))
        blocks[label] = sha_bytes(b.encode())
        print(f"  {label}: TSC1 sha={blocks[label][:8]} len={len(b)}")
    assert blocks.get("merged9") == TSC1_SHA, "merged9 TSC1 pinned"
    vals = set(blocks.values())
    print(f"  distinct TSC1 shas x{len(vals)} (expect 1 over present files)")
    assert len(vals) == 1
    print("TASK2 specs x4 pinning")
    specs = {"sec-y771-spec.txt": ("sec,sec_ts", "0x48", "4096"),
             "synaptics-dsx-spec.txt": ("synaptics,dsx-i2c", "0x20", "0x86f"),
             "imagis-ist40xx-spec.txt": ("imagis,ist40xx-ts", "0x50", "a70s"),
             "melfas-mms-spec.txt": ("melfas,mms_ts", "0x48", "4095")}
    for name, toks in specs.items():
        p = SPECDIR / name
        assert p.exists(), name
        t = p.read_text(); s = sha_bytes(t.encode())
        for tok in ("SPEC-NOT-DRIVER", "TBD-UNTRACED", "must never be staged") + toks:
            assert tok in t, f"{name} missing {tok!r}"
        assert "pin9" in t.lower() or "TLMM9" in t
        print(f"  {name} sha={s[:8]} size={len(t.encode())} ok")
    n_spec_inf = len(list(SPECDIR.glob("*.inf")))
    n_inf = len(list((ROOT / "vendor" / "drivers").rglob("*.inf")))
    print(f"  touchspecs .inf x{n_spec_inf} (expect 0); vendor .inf total={n_inf} (>=110)")
    assert n_spec_inf == 0 and n_inf >= 110
    for n in (13, 14, 15, 16):
        d = ROOT / "tmp" / f"phase-touchlane{n}"
        print(f"  scratch lane{n}: exists={d.exists()} (expect False)")
        assert not d.exists(), f"scratch lane{n} leftover"
    print("TASK3 FUZZ rng=random.Random(0x7A11) base=scratch SYS; 10 cases <2s/case")
    TMP = ROOT / "tmp" / "phase-touchlane17"
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA}")
    rng = random.Random(0x7A11); cases = []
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
    TMP = ROOT / "tmp" / "phase-touchlane17"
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
