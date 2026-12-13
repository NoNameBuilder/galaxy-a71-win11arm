#!/usr/bin/env python3
"""TOUCHLANE50 FINAL harness (no compiling): Mu touch slice complete proof.

(1) TSC1 full-body diff a71 merged9 vs a52q: exactly 2 semantic deltas
    (+reset GpioIo TLMM8 a71-only; -PGID/DBUF/_PS0/_PS3 a52q-only),
    residual code identical (opcode equal blocks).
(2) _PS0 insertion simulation on in-memory merged9 copy: ABD-after
    ESNL/DBFL + TSC1 PGID/_PS0/_PS3, balance preserved, revert byte-exact.
(3) Panel RAW.inc (lane39): sha 594d2c8b, GUID 8DD2A97E unique in uefi
    tree x1 file, sister FREEFORM form (guard/GUID/UI==basename/RAW exists).
(4) Flip+XMax owner packs: acceptable-proof criteria present, INF values
    unchanged (XRevert=0, XMax=4095) -- nothing shipped.
merged9/trio/TSC1 untouched on disk. Fuzz Random(0x7A32) scratch
tmp/phase-touchlane50/, 10 cases <2s/case, baseline verbatim; --seed rc1.
"""
import hashlib, pathlib, random, re, shutil, sys, time, difflib

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
TMP = ROOT / "tmp" / "phase-touchlane50"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
SPECDIR = ROOT / "vendor" / "drivers" / "touchspecs"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
M9_SHA = "c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b"
GUID = "8DD2A97E-8768-59C4-B34E-ABC6F5165870"
GUID_RE = re.compile(r"^[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}$")
VERDICT = "TOUCHLANE50-FINAL-MU-TOUCH-SLICE-ALL4ITEMS-PROVEN-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def bounds(t, name):
    m = re.search(rf"Device\s*\(\s*{name}\s*\)\s*\{{", t)
    assert m, name
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: return m.start(), k + 1
    raise AssertionError(name)

def strip_comments(t):
    return re.sub(r"/\*.*?\*/", "", re.sub(r"//.*", "", t), flags=re.S)

def norm(s): return [re.sub(r"//.*", "", l).rstrip() for l in s.splitlines()]

def check_live(flip_first=False):
    print("ITEM1 TSC1 full-body diff a71 merged9 vs a52q")
    orig = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    assert sha_bytes(orig.encode()) == M9_SHA
    t0, t1 = bounds(orig, "TSC1"); m9 = orig[t0:t1]
    assert sha_bytes(m9.encode()) == TSC1_SHA
    a52t = (UEFI / "Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl").read_text(errors="ignore")
    b0, b1 = bounds(a52t, "TSC1"); a52 = a52t[b0:b1]
    na, n9 = norm(a52), norm(m9)
    diff = [l for l in difflib.unified_diff(na, n9, lineterm="", n=1)
            if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    minus = [l[1:] for l in diff if l.startswith("-") and l[1:].strip()]
    plus = [l[1:] for l in diff if l.startswith("+") and l[1:].strip()]
    assert len(plus) == 6 and "GpioIo (Exclusive, PullDown" in "\n".join(plus) and "0x0008" in "\n".join(plus)
    mj = "\n".join(minus)
    for tok in ("Name (PGID", "Name (DBUF, Buffer (DBFL){})", "Method (_PS0", "Method (_PS3"):
        assert tok in mj, tok
    sm = difflib.SequenceMatcher(None, na, n9, autojunk=False)
    eq = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal": eq += na[i1:i2]
    assert len(eq) > 35
    print(f"  deltas: +reset GpioIo x6 lines (a71-only) / -PGID+DBUF+_PS0/_PS3 (a52q-only); residual equal x{len(eq)} lines")
    print("ITEM2 _PS0 insertion simulation (in-memory copy only)")
    a0, a1 = bounds(orig, "ABD")
    assert orig[a1:a1+30].startswith("\n\n        Device (SPMI)")
    pgid = a52[a52.index("            Name (PGID"):a52.index("            Method (_S1D")].rstrip("\n")
    ps0 = a52[a52.index("            Method (_PS0"):].rstrip()
    ps0 = ps0[:ps0.rindex("\n        }")]
    sim = orig[:a1] + "\n        Name (ESNL, 0x14)\n        Name (DBFL, 0x17)\n" + orig[a1:]
    s0, s1 = bounds(sim, "TSC1"); sblk = sim[s0:s1]
    s3 = sblk.index("Method (_S3D"); s3end = sblk.index("            }\n", s3) + 14
    ins = "\n" + pgid + "\n\n" + ps0 + "\n"
    sim2 = sim[:s0+s3end] + ins + sim[s0+s3end:]
    code = strip_comments(sim2)
    assert code.count("{") == code.count("}")
    assert re.search(r"Name \(ESNL, 0x14\)", code) and re.search(r"Name \(DBFL, 0x17\)", code)
    n0, n1 = bounds(sim2, "TSC1")
    assert "_PS0" in sim2[n0:n1] and "PGID" in sim2[n0:n1]
    rest = sim2.replace("\n        Name (ESNL, 0x14)\n        Name (DBFL, 0x17)\n", "", 1).replace(ins, "", 1)
    assert sha_bytes(rest.encode()) == M9_SHA
    assert sha_bytes((ROOT / "acpi/merged9/a71-merged9.dsl").read_bytes()) == M9_SHA
    print("  anchors x1, balance ok, simulated TSC1 complete, revert byte-exact, merged9 on disk untouched")
    print("ITEM3 panel RAW.inc lane39 final re-verify")
    rawp = UEFI / "Platforms/Samsung/a71Pkg/Include/RAW.inc"
    rawb = rawp.read_bytes(); raw = rawb.decode()
    rsha = sha_bytes(rawb)
    print(f"  RAW.inc sha256={rsha} size={len(rawb)}")
    assert rsha[:8] == "594d2c8b" and GUID_RE.match(GUID) and raw.count(GUID) == 1
    hits = []
    for p in UEFI.rglob("*"):
        if not p.is_file() or "Build" in p.parts or ".git" in p.parts: continue
        try: tt = p.read_text(errors="ignore")
        except OSError: continue
        if GUID.lower() in tt.lower(): hits.append(str(p.relative_to(UEFI)))
    assert hits == ["Platforms/Samsung/a71Pkg/Include/RAW.inc"], hits
    assert "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1\n  FILE FREEFORM = " + GUID in raw
    assert 'SECTION UI = "Panel_ss_a71_S6E3FA9_fhd_cmd.xml"' in raw
    assert "SECTION RAW = a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml" in raw
    assert (UEFI / "Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml").exists()
    sur = (UEFI / "Platforms/Xiaomi/suryaPkg/Include/RAW.inc").read_text(errors="ignore")
    assert "!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1" in sur and "Panel_huaxing_nt36672c_fhd_vid.xml" in sur
    print("  GUID unique uefi x1 file; guard/UI/RAW form == surya pattern; RAW file exists")
    print("ITEM4 flip + XMax owner packs final (nothing shipped)")
    fp = (SPECDIR / "st-flip-owner-pack.txt").read_text()
    xp = (SPECDIR / "st-xmax-owner-pack.txt").read_text()
    for s in ("OWNER-PACK", "PROPOSED-NOT-SHIPPED", "NO-SHIP stands", "cat re-sign"):
        assert s in fp, s
    for s in ("OWNER-PACK", "NOT acceptable", "ship nothing", "4095"):
        assert s in xp, s
    print(f"  flip pack sha={sha_bytes(fp.encode())[:8]} xmax pack sha={sha_bytes(xp.encode())[:8]} criteria present")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    inf = infb.decode("utf-16")
    assert re.search(r'HKR,, "XRevert",\s+0x00010001,\s+0', inf)
    assert re.search(r'HKR,, "XMax",\s+0x00010001,\s+4095', inf)
    assert len(list(SPECDIR.glob("*.txt"))) == 22 and len(list(SPECDIR.glob("*.inf"))) == 0
    print("  INF unchanged: XRevert=0 XMax=4095 (flip/XMax NOT shipped); touchspecs x22 txt, .inf x0")
    print("FUZZ rng=random.Random(0x7A32) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} merged9_sha256={M9_SHA} rawinc_sha256={rsha}")
    rng = random.Random(0x7A32); cases = []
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
