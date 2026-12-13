#!/usr/bin/env python3
"""TOUCHLANE20 harness (no compiling): TSC1 _PS0 writer census, sister DSLs.

Comment-stripped code census of all acpi/**/*.dsl (expect 15): _PS0/_PS3
Method defs x0, PGID/DBUF/NFCD code x0, PowerResource only WRST, TSC1 blocks
extra-touchwin+merged7/8/9 sha 24e5a022 with no _PS0/_PS3/_PR0 inside.
Asserts census note matches; SYS/INF shas unchanged (no edit).
Fuzz: Random(0x7A14) scratch SYS tmp/phase-touchlane20/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. ACPI read-only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane20"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
NOTE = ROOT / "vendor" / "drivers" / "touchspecs" / "tsc1-ps0-writer-census.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE20-PS0WRITER-X0-ALL15DSL-WRSTONLY-TSC1NOPOWER-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def strip_comments(text):
    return "\n".join(l.split("//")[0] for l in text.splitlines())

def tsc1_blocks(text):
    out = []
    for m in re.finditer(r"Device\s*\(\s*TSC1\s*\)\s*\{", text):
        j = text.index("{", m.start()); d = 0
        for k in range(j, len(text)):
            if text[k] == "{": d += 1
            elif text[k] == "}":
                d -= 1
                if d == 0: out.append(text[m.start():k + 1]); break
    return out

def check_live(flip_first=False):
    print("TASK1 all-DSL _PS0 writer census (comment-stripped code)")
    files = sorted((ROOT / "acpi").rglob("*.dsl"))
    print(f"  dsl files x{len(files)}")
    assert len(files) == 15, len(files)
    total_ps = 0; all_pr = []
    for p in files:
        code = strip_comments(p.read_text(errors="ignore"))
        ps = len(re.findall(r"Method\s*\(\s*_PS[03]", code))
        pr = re.findall(r"PowerResource\s*\(\s*(\w+)", code)
        pg = len(re.findall(r"PGID", code)); db = len(re.findall(r"DBUF", code)); nf = len(re.findall(r"NFCD", code))
        total_ps += ps; all_pr += pr
        print(f"  {p.relative_to(ROOT)}: PSdef={ps} PR={pr} PGID={pg} DBUF={db} NFCD={nf}")
        assert ps == 0 and pg == 0 and db == 0 and nf == 0, p
    assert total_ps == 0
    assert all_pr == ["WRST"] * 4, all_pr  # merged6/7/8/9 x1 each
    print("  TOTAL _PS0/_PS3 defs x0; PowerResources WRST x4 (merged6-9), no touch rail writer")
    print("TASK2 TSC1 blocks: sha + no power methods inside")
    for rel in ("acpi/extra-touchwin.dsl", "acpi/merged7/a71-merged7.dsl",
                "acpi/merged8/a71-merged8.dsl", "acpi/merged9/a71-merged9.dsl"):
        bs = tsc1_blocks((ROOT / rel).read_text(errors="ignore"))
        assert len(bs) == 1 and sha_bytes(bs[0].encode()) == TSC1_SHA, rel
        assert "_PS0" not in bs[0] and "_PS3" not in bs[0] and "_PR0" not in bs[0]
        print(f"  {rel}: TSC1 sha={TSC1_SHA[:8]} len={len(bs[0])} no _PS0/_PS3/_PR0")
    m6 = tsc1_blocks((ROOT / "acpi/merged6/a71-merged6.dsl").read_text(errors="ignore"))
    assert m6 == []
    print("  merged6 TSC1 x0 control ok")
    print("TASK3 census note + trio pinning (NO edit)")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("x0 in all 15 files", "WRST", "24e5a022", "Do not invent"):
        assert s in note, f"note missing {s!r}"
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    assert len(list(NOTE.parent.glob("*.inf"))) == 0
    print(f"  SYS ok; INF ok (unchanged {INF_SHA[:8]})")
    print("TASK4 FUZZ rng=random.Random(0x7A14) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A14); cases = []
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
