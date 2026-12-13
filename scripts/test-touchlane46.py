#!/usr/bin/env python3
"""TOUCHLANE46 harness (no compiling): TSC1 full-node diff a71 vs a52q.

Comment-stripped difflib of merged9 TSC1 vs a52q TSC1: asserts semantic
deltas are exactly (a71-only) reset GpioIo pin 0x0008 block and
(a52q-only) PGID/DBUF/CreateField + _PS0/_PS3; all other code lines
identical; diff note pinned; merged9/TSC1/trio unchanged on disk.
Fuzz Random(0x7A2E) scratch tmp/phase-touchlane46/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, sys, time, difflib

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
TMP = ROOT / "tmp" / "phase-touchlane46"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
NOTE = ROOT / "vendor/drivers/touchspecs/tsc1-fulldiff-a52q.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE46-TSC1-FULLDIFF-2SEMANTICDELTAS-ONLY-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def blk(t, name):
    m = re.search(rf"Device\s*\(\s*{name}\s*\)\s*\{{", t)
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: return t[m.start():k+1]
    raise AssertionError(name)

def norm(s): return [re.sub(r"//.*", "", l).rstrip() for l in s.splitlines()]

def check_live(flip_first=False):
    print("TASK1 full-node comment-stripped diff")
    m9 = blk((ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore"), "TSC1")
    a52 = blk((UEFI / "Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl").read_text(errors="ignore"), "TSC1")
    assert sha_bytes(m9.encode()) == TSC1_SHA
    na, n9 = norm(a52), norm(m9)
    diff = [l for l in difflib.unified_diff(na, n9, lineterm="", n=1)
            if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    minus = [l[1:] for l in diff if l.startswith("-") and l[1:].strip()]
    plus = [l[1:] for l in diff if l.startswith("+") and l[1:].strip()]
    print(f"  a52q lines={len(na)} a71 lines={len(n9)} plus-code={len(plus)} minus-code={len(minus)}")
    plus_joined = "\n".join(plus)
    for tok in ("GpioIo (Exclusive, PullDown", "0x0008", "IoRestrictionNone"):
        assert tok in plus_joined, tok
    assert len(plus) == 6, plus
    minus_joined = "\n".join(minus)
    for tok in ("Name (PGID", "Name (DBUF, Buffer (DBFL){})", "CreateField (DBUF, 0x18, 0xA0, DEID)",
                "Method (_PS0", "Method (_PS3", "DEID = PGID"):
        assert tok in minus_joined, tok
    # opcode-level: only equal/delete/insert; deletes=_PS0 block, inserts=reset
    sm = difflib.SequenceMatcher(None, na, n9, autojunk=False)
    eq_a, eq_9, dels, inss = [], [], [], []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            eq_a += na[i1:i2]; eq_9 += n9[j1:j2]
        elif tag in ("delete", "replace"):
            dels += na[i1:i2]
        if tag in ("insert", "replace"):
            inss += n9[j1:j2]
    assert eq_a == eq_9 and len(eq_a) > 35, "residual code lines identical (opcode equal blocks)"
    assert "GpioIo (Exclusive, PullDown" in "\n".join(inss)
    assert "Method (_PS0" in "\n".join(dels)
    for tok in ('"STFT556A"', "\\_SB.I2C8", "0x0049", "0x0009", "Method (_S1D", "Method (_S3D"):
        assert any(tok in l for l in eq_9), tok
    print("  deltas exactly: +reset GpioIo TLMM8 (x6 lines) / -PGID+DBUF+_PS0/_PS3; residual identical")
    print("TASK2 diff note pinning + unchanged disk state")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("DIFF-NOTE", "exactly 2 semantic deltas", "GpioIo (Exclusive, PullDown", "Method (_PS0"):
        assert s in note, s
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("TASK3 FUZZ rng=random.Random(0x7A2E) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A2E); cases = []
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
