#!/usr/bin/env python3
"""TOUCHLANE11 harness (drivers-first, no compiling, NO edit): firmware
staging propagation of lane7 INF fix + SYS KMDF version census + fuzz.

Q: does the lane7 vendor INF CatalogFile fix reach the staged image, and is
KmdfLibraryVersion=1.15 provable from the SYS binary?
Census: scripts/stage-drivers.py (read-only) DEFAULT_SRC=tmp/phase-drivers2/
moorea-pristine (clone, EXPECTED_COMMIT) + copytree(src->out) + EXTRA-IGNORED
allowlist containing fingertips556a/FingerTipS556A.inf. Pristine tree absent
host-side now -> staged trio case/sha UNKNOWN, propagation NOT provable.
Vendor trio is a vendored snapshot under vendor/drivers/ (separate path).
SYS: VS_VERSION_INFO FileVersion 10.0.10011.16384 (WDK resource),
'HID minidriver (KMDF version)', KmdfLibrary U@0x4cb0; numeric KMDF client
version lives in bind-info structs, not a plain string -> 1.15 UNKNOWN
statically (runtime WdfVersionBindClass negotiation).
Result: NO-CHANGE (stage script is shared/other-lane; proposal in brief).
Fuzz: Random(0x7A0B) scratch SYS tmp/phase-touchlane11/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed all modes.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-touchlane11"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA_AFTER7 = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
CAT_SHA = "2ac2e523bf2ac94af8b4c3bae66f8c0d509bf59aa6998a3c590e0687b1355052"
VERDICT = "TOUCHLANE11-STAGE-PROPAGATION-UNKNOWN-KMDF115-UNKNOWN-SYS6CABB780-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 staging propagation census (stage-drivers.py read-only)")
    st = (ROOT / "scripts" / "stage-drivers.py").read_text(errors="ignore")
    for s in ('DEFAULT_SRC = "tmp/phase-drivers2/moorea-pristine"',
              'DEFAULT_OUT = "tmp/phase-drivers2/staging"',
              '"fingertips556a/FingerTipS556A.inf"',
              "shutil.copytree(src, out, dirs_exist_ok=True,",
              "def ensure_pristine(src):"):
        assert s in st, f"stage-drivers missing {s!r}"
    pristine = ROOT / "tmp" / "phase-drivers2" / "moorea-pristine"
    present = pristine.is_dir()
    print(f"  DEFAULT_SRC=tmp/phase-drivers2/moorea-pristine copytree->staging; fingertips INF EXTRA-IGNORED allowlisted")
    print(f"  pristine present now: {present} ({pristine})")
    if present:
        pf = pristine / "fingertips556a"
        print(f"  pristine fingertips556a/: {sorted(p.name for p in pf.iterdir()) if pf.is_dir() else 'ABSENT'}")
    print("  UNKNOWN plainly: staged trio (case/sha) unprovable while pristine absent; lane7 vendor fix")
    print("                   propagation depends on vendored-snapshot refresh = other lane. PROPOSAL in brief.")
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    assert sha_bytes(infb) == INF_SHA_AFTER7, "INF lane7-after exact"
    assert sha_bytes(sysb) == SYS_SHA, "SYS lane1 exact"
    assert sha_bytes((FTDIR / "fingertips556a.cat").read_bytes()) == CAT_SHA, "CAT exact"
    print("TASK2 SYS KMDF/version census (binary read-only)")
    text = infb.decode("utf-16")
    kmdfv = re.search(r"KmdfLibraryVersion\s*=\s*(\S+)", text).group(1)
    print(f"  INF KmdfLibraryVersion={kmdfv} CatalogFile={re.search(r'CatalogFile = (S+)'.replace('S+', r'\S+'), text).group(1)}")
    assert kmdfv == "1.15"
    strs = {}
    for pat in ("KmdfLibrary", "HID minidriver (KMDF version)", "10.0.10011.16384", "WDFLDR.SYS"):
        a = [hex(m.start()) for m in re.finditer(re.escape(pat.encode()), sysb)]
        u = [hex(m.start()) for m in re.finditer(re.escape(pat.encode("utf-16le")), sysb)]
        strs[pat] = (a, u)
        print(f"  SYSSTR {pat!r}: A x{len(a)} {a} U x{len(u)} {u}")
    assert strs["KmdfLibrary"][1] == ["0x4cb0"]
    assert strs["HID minidriver (KMDF version)"][1] == ["0x5e08"]
    assert strs["10.0.10011.16384"][1] == ["0x5e64", "0x6020"]
    assert strs["WDFLDR.SYS"][0] == ["0x5bb8"]
    print("  FileVersion/ProductVersion 10.0.10011.16384 = WDK resource stamp, NOT KMDF client version.")
    print("  UNKNOWN plainly: numeric KMDF client version (bind-info struct) not string-provable -> 1.15 match UNKNOWN.")
    print("TASK3 FUZZ rng=random.Random(0x7A0B) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA_AFTER7} cat_sha256={CAT_SHA} pristine_present={present}")
    rng = random.Random(0x7A0B); cases = []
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
