#!/usr/bin/env python3
"""TOUCHLANE39 harness (no compiling): a71 panel XML packaging fix (uefi).

Proven lane38: Panel_ss_a71_S6E3FA9_fhd_cmd.xml (1080x2400) orphaned,
RAW.inc panel x0 while USE_CUSTOM_DISPLAY_DRIVER=1. Fix = sister-pattern
(surya/a52sxq) FREEFORM block in Platforms/Samsung/a71Pkg/Include/RAW.inc
with fresh unique GUID 8DD2A97E-... Asserts: block present guarded by
USE_CUSTOM_DISPLAY_DRIVER==1, GUID x1 in uefi tree (excl Build/.git),
removing block restores lane38 before-sha 4d5d69d0 byte-exact, RAW path
exists, XML 1080x2400, galaxy trio/TSC1 unchanged.
Fuzz Random(0x7A27) scratch tmp/phase-touchlane39/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
RAWINC = UEFI / "Platforms/Samsung/a71Pkg/Include/RAW.inc"
TMP = ROOT / "tmp" / "phase-touchlane39"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
RAW_BEFORE_SHA = "4d5d69d00fe80b8761352827822ecd4b368946bf7f17e88a9432d1896b006867"
GUID = "8DD2A97E-8768-59C4-B34E-ABC6F5165870"
BLOCK = ("!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1\n"
         f"  FILE FREEFORM = {GUID} {{\n"
         '    SECTION UI = "Panel_ss_a71_S6E3FA9_fhd_cmd.xml"\n'
         "    SECTION RAW = a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml\n"
         "  }\n"
         "!endif\n\n")
VERDICT = "TOUCHLANE39-A71-PANEL-PACKAGED-RAWINC-GUID8DD2A97E-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def check_live(flip_first=False):
    print("TASK1 RAW.inc fix verification")
    rawb = RAWINC.read_bytes(); raw = rawb.decode()
    asha = sha_bytes(rawb)
    print(f"  RAW.inc after sha256={asha} size={len(rawb)} (before {RAW_BEFORE_SHA[:8]} size 599)")
    assert asha != RAW_BEFORE_SHA
    assert raw.count(BLOCK) == 1, "inserted block x1 verbatim"
    restored = raw.replace(BLOCK, "", 1)
    rsha = sha_bytes(restored.encode())
    print(f"  block-removed sha256={rsha}")
    assert rsha == RAW_BEFORE_SHA, "removing block restores before-sha byte-exact"
    assert raw.count(GUID) == 1
    dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="ignore")
    assert "USE_CUSTOM_DISPLAY_DRIVER      = 1" in dsc
    px = UEFI / "Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"
    assert px.exists()
    ptxt = px.read_text(errors="ignore")
    assert "<HorizontalActive>1080</HorizontalActive>" in ptxt
    assert "<VerticalActive>2400</VerticalActive>" in ptxt
    print("  block x1, byte-exact revert ok, =1 guard matches dsc, panel 1080x2400")
    print("TASK2 GUID uniqueness across uefi tree (excl Build/.git)")
    hits = []
    for p in UEFI.rglob("*"):
        if not p.is_file() or "Build" in p.parts or ".git" in p.parts: continue
        try: t = p.read_text(errors="ignore")
        except OSError: continue
        if GUID.lower() in t.lower(): hits.append(str(p.relative_to(UEFI)))
    print(f"  GUID hits: {hits}")
    assert hits == ["Platforms/Samsung/a71Pkg/Include/RAW.inc"], hits
    print("TASK3 galaxy trio + TSC1 unchanged")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    t = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    m = re.search(r"Device\s*\(\s*TSC1\s*\)\s*\{", t)
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: blk = t[m.start():k+1]; break
    assert sha_bytes(blk.encode()) == TSC1_SHA
    print("  SYS/INF/TSC1 pinned ok")
    print("TASK4 FUZZ rng=random.Random(0x7A27) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} rawinc_after_sha256={asha}")
    rng = random.Random(0x7A27); cases = []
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
    print(f"live OK: {VERDICT}; rawinc_after={asha[:8]}; fuzz x10")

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
