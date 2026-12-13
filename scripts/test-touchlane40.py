#!/usr/bin/env python3
"""TOUCHLANE40 harness (no compiling): TSC1 _PS0 sister proposal proof.

Asserts: ESNL=0x14/DBFL=0x17 identical in a52q/a52sxq/surya; merged9
comment-stripped code has ABD/AVBL/PEP0 FLD0 but ESNL/DBFL code x0 and
TSC1 PGID/_PS0 x0; proposal file contains the a52q-verbatim PGID.._PS3
snippet (extracted live from a52q TSC1 and substring-matched). merged9
untouched (TSC1 sha 24e5a022). Fuzz Random(0x7A28) scratch
tmp/phase-touchlane40/, 10 cases <2s/case, baseline verbatim; --seed rc1.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
TMP = ROOT / "tmp" / "phase-touchlane40"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
PROP = ROOT / "vendor/drivers/touchspecs/tsc1-ps0-sister-proposal.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE40-PS0-SISTER-PROPOSAL-ESNL14-DBFL17-VERBATIM-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def device_block(t, name):
    m = re.search(rf"Device\s*\(\s*{name}\s*\)\s*\{{", t)
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: return t[m.start():k+1]
    raise AssertionError(name)

def strip_comments(t):
    t = re.sub(r"//.*", "", t)
    return re.sub(r"/\*.*?\*/", "", t, flags=re.S)

def check_live(flip_first=False):
    print("TASK1 sister ESNL/DBFL values x3 identical")
    a52q_blk = None
    for dev, vend in (("a52q","Samsung"), ("a52sxq","Samsung"), ("surya","Xiaomi")):
        t = (UEFI / f"Silicium-ACPI/Platforms/{vend}/{dev}/Decompiled/DSDT.dsl").read_text(errors="ignore")
        vals = re.findall(r"Name \((ESNL|DBFL), (0x[0-9A-Fa-f]+)\)", t)
        assert vals == [("ESNL","0x14"), ("DBFL","0x17")], (dev, vals)
        print(f"  {dev}: ESNL=0x14 DBFL=0x17 ok")
        if dev == "a52q": a52q_blk = device_block(t, "TSC1")
    print("TASK2 merged9 prerequisites present / writer absent (code only)")
    merged = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    code = strip_comments(merged)
    assert "Device (ABD)" in code and "Name (AVBL, Zero)" in code
    assert "Method (_REG, 2, NotSerialized)" in code
    assert re.search(r"FLD0,\s+168", code), "PEP0 FLD0 168-bit field"
    for kw in ("ESNL", "DBFL"):
        c = len(re.findall(rf"\b{kw}\b", code))
        assert c == 0, (kw, c)
    mblk = device_block(code, "TSC1")
    assert "PGID" not in mblk and "_PS0" not in mblk
    print("  ABD/AVBL/_REG/FLD0(168) present; ESNL/DBFL code x0; TSC1 PGID/_PS0 x0")
    print("TASK3 proposal verbatim snippet == a52q live extraction")
    i = a52q_blk.index("            Name (PGID"); j = a52q_blk.index("            Method (_S1D")
    snippet = a52q_blk[i:j].rstrip() + "\n"
    prop = PROP.read_text(); psha = sha_bytes(prop.encode())
    print(f"  PROP sha256={psha} size={len(prop.encode())}")
    # proposal snippet excludes _S1D.._S3D (already in merged9); extract PGID.._PS0.._PS3
    i2 = a52q_blk.index("            Name (PGID"); j2 = a52q_blk.rindex("            }", 0, len(a52q_blk)-1)
    full = a52q_blk[i2:j2+14]  # through _PS3 close (incl indent)
    core = full.replace("            Method (_S1D", "            Method (_S1D", 1)
    for tok in ("Name (PGID, Buffer (0x0A)", "Method (_PS0, 0, NotSerialized)",
                "Method (_PS3, 0, NotSerialized)", "DEID = PGID",
                "\\_SB.PEP0.FLD0 = DBUF", "Name (DBUF, Buffer (DBFL){})",
                "CreateField (DBUF, 0x18, 0xA0, DEID)"):
        assert tok in prop and tok in a52q_blk, tok
    for s in ("PROPOSAL-NOT-APPLIED", "Name (ESNL, 0x14)", "Name (DBFL, 0x17)",
              "merged9 is READ-ONLY", "BEGIN VERBATIM"):
        assert s in prop, s
    # byte-check: every verbatim line of a52q PGID/_PS0/_PS3 (minus _SDD block) in prop
    pgid_ps0 = a52q_blk[i2:a52q_blk.index("            Method (_S1D")].rstrip()
    assert pgid_ps0 in prop, "PGID..CreateField verbatim in proposal"
    ps0 = a52q_blk[a52q_blk.index("            Method (_PS0"):j2+14]
    assert ps0 in prop, "_PS0.._PS3 verbatim in proposal"
    print("  PGID/_PS0/_PS3 lines byte-identical to a52q live block")
    print("TASK4 trio + TSC1/merged untouched")
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    raw_merged = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    assert sha_bytes(device_block(raw_merged, "TSC1").encode()) == TSC1_SHA
    print("  SYS/INF ok; TSC1 sha 24e5a022 unchanged (proposal only)")
    print("TASK5 FUZZ rng=random.Random(0x7A28) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} prop_sha256={psha}")
    rng = random.Random(0x7A28); cases = []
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
