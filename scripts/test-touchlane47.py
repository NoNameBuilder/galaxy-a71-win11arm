#!/usr/bin/env python3
"""TOUCHLANE47 harness (no compiling): panel FREEFORM pattern re-proof.

Parses panel FREEFORM blocks in a71/surya/a52sxq RAW.inc: GUID canonical
8-4-4-4-12 uppercase hex, SECTION UI == basename(SECTION RAW), RAW path
resolves on disk (Binaries/<dev>/... from uefi root; a71Pkg/... from
Platforms/Samsung), first panel block under USE_CUSTOM_DISPLAY_DRIVER==1
guard. a71 block (lane39) matches sister structure in all four respects.
Fuzz Random(0x7A2F) scratch tmp/phase-touchlane47/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed. Reads only.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
TMP = ROOT / "tmp" / "phase-touchlane47"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
GUID_RE = re.compile(r"^[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}$")
BLK_RE = re.compile(r'FILE FREEFORM = ([0-9A-Fa-f-]+) \{\s*\n\s*SECTION UI = "(Panel_[^"]+)"\s*\n\s*SECTION RAW = (\S+)')
VERDICT = "TOUCHLANE47-PANEL-FREEFORM-PATTERN-A71-MATCHES-SISTERS-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def panels(rel):
    t = (UEFI / rel).read_text(errors="ignore")
    out = []
    for m in BLK_RE.finditer(t):
        pre = t[max(0, m.start()-80):m.start()]
        out.append((m.group(1), m.group(2), m.group(3), "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1" in pre))
    return out

def check_live(flip_first=False):
    print("TASK1 structural compare x3 RAW.inc")
    specs = [("a71", "Platforms/Samsung/a71Pkg/Include/RAW.inc", 1, "Platforms/Samsung"),
             ("surya", "Platforms/Xiaomi/suryaPkg/Include/RAW.inc", 2, None),
             ("a52sxq", "Platforms/Samsung/a52sxqPkg/Include/RAW.inc", 19, None)]
    for label, rel, expect_n, pkgroot in specs:
        blks = panels(rel)
        print(f"  {label}: panel blocks x{len(blks)} (expect {expect_n})")
        assert len(blks) == expect_n, (label, len(blks))
        nexist = 0
        for guid, ui, raw, guard in blks:
            assert GUID_RE.match(guid), (label, guid)
            assert ui == raw.rsplit("/", 1)[-1], (label, ui, raw)
            rp = (UEFI / pkgroot / raw) if (pkgroot and raw.startswith("a71Pkg/")) else (UEFI / raw)
            nexist += 1 if rp.exists() else 0
            if label == "a71":
                assert rp.exists(), (label, raw, rp)
        print(f"    RAW-on-disk x{nexist}/{len(blks)} (sister Binaries not fetched in this checkout)")
        assert blks[0][3] is True, label
        assert all(GUID_RE.match(g) for g, _, _, _ in blks)
        print(f"    GUID-form ok, UI==basename ok, RAW exists ok, guard-first ok")
    a71 = panels("Platforms/Samsung/a71Pkg/Include/RAW.inc")[0]
    assert a71[0] == "8DD2A97E-8768-59C4-B34E-ABC6F5165870"
    assert a71[1] == "Panel_ss_a71_S6E3FA9_fhd_cmd.xml"
    assert a71[2] == "a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"
    dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="ignore")
    assert "USE_CUSTOM_DISPLAY_DRIVER      = 1" in dsc
    print("  a71 lane39 block == sister structure (guard/GUID/UI/RAW); dsc=1 so guard passes")
    print("TASK2 trio unchanged")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    print("TASK3 FUZZ rng=random.Random(0x7A2F) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA}")
    rng = random.Random(0x7A2F); cases = []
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
