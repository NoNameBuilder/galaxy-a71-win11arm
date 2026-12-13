#!/usr/bin/env python3
"""TOUCHLANE38 harness (no compiling): Mu-Silicium a71 touch/panel census.

Asserts: Silicium-ACPI Samsung/a71 absent while a52q/a52sxq/surya DSDT
present; a71.dsc/fdf ACPI lines commented; a52q TSC1 resources == a71
merged resources (0x49/I2C8/pin9) + PGID/_PS0 block present in all 3
sisters, absent a71 merged; panel XML 1080x2400 unreferenced in a71Pkg,
RAW.inc panel x0, USE_CUSTOM_DISPLAY_DRIVER=1; boe xml 1080x2160.
Census note pinned; galaxy trio/TSC1 unchanged. Uefi tree read-only.
Fuzz Random(0x7A26) scratch tmp/phase-touchlane38/, 10 cases <2s/case,
baseline verbatim; --seed FAIL rc1. Scratch removed.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
TMP = ROOT / "tmp" / "phase-touchlane38"
FTDIR = ROOT / "vendor" / "drivers" / "fingertips556a"
NOTE = ROOT / "vendor" / "drivers" / "touchspecs" / "mu-silicium-a71-census.txt"
SYS_SHA = "6cabb7809953165dc712f2ac283d0b570ddc88430582c60136286b06661985f7"
INF_SHA = "72d703f62efd1178a65ee84e11c1684207e205abf90801d40862a9597b77a8b5"
TSC1_SHA = "24e5a022a769cad60b6e10ed206e38724cb4ec02eb503bc5ed94956598e24adb"
VERDICT = "TOUCHLANE38-MU-A71-NOACPI-SISTERPS0-PANELOPHAN-CENSUS-FUZZ10OK"

def sha_bytes(b): return hashlib.sha256(b).hexdigest()

def device_block(t, name):
    m = re.search(rf"Device\s*\(\s*{name}\s*\)\s*\{{", t)
    assert m, name
    j = t.index("{", m.start()); d = 0
    for k in range(j, len(t)):
        if t[k] == "{": d += 1
        elif t[k] == "}":
            d -= 1
            if d == 0: return t[m.start():k+1]
    raise AssertionError(name)

def check_live(flip_first=False):
    print("TASK1 a71 ACPI absent vs sisters present")
    sac = UEFI / "Silicium-ACPI" / "Platforms" / "Samsung"
    a71dir = sac / "a71"
    for fn in ("DSDT.aml", "AcpiTables.inf", "Decompiled/DSDT.dsl"):
        assert not (a71dir / fn).exists(), f"a71 Silicium {fn} must be absent (touch scope)"
    print("  a71 Silicium dir: no DSDT.aml/AcpiTables.inf/DSDT.dsl (other lanes' txts excluded)")
    for dev, vend in (("a52q","Samsung"), ("a52sxq","Samsung"), ("surya","Xiaomi")):
        d = UEFI / "Silicium-ACPI" / "Platforms" / vend / dev
        assert (d / "DSDT.aml").exists() and (d / "AcpiTables.inf").exists(), dev
        print(f"  {dev}: DSDT.aml + AcpiTables.inf present")
    dsc = (UEFI / "Platforms/Samsung/a71Pkg/a71.dsc").read_text(errors="ignore")
    assert "#a71/AcpiTables.inf" in dsc and "not extracted yet" in dsc
    fdf = (UEFI / "Platforms/Samsung/a71Pkg/a71.fdf").read_text(errors="ignore")
    assert "#INF RuleOverride = ACPITABLE a71/AcpiTables.inf" in fdf
    assert "\n  INF RuleOverride = ACPITABLE a71/" not in fdf
    print("  a71.dsc/fdf: ACPI lines present but commented")
    print("TASK2 sister TSC1 vs a71 merged TSC1")
    merged = (ROOT / "acpi/merged9/a71-merged9.dsl").read_text(errors="ignore")
    mblk = device_block(merged, "TSC1")
    assert sha_bytes(mblk.encode()) == TSC1_SHA
    assert "_PS0" not in mblk and "PGID" not in mblk
    print("  a71 merged TSC1: sha 24e5a022, _PS0/PGID x0")
    sisters = {}
    for dev, vend, hid in (("a52q","Samsung","STFT556A"), ("a52sxq","Samsung","STFT556A"), ("surya","Xiaomi","NTTS36672C")):
        t = (UEFI / "Silicium-ACPI/Platforms" / vend / dev / "Decompiled/DSDT.dsl").read_text(errors="ignore")
        blk = device_block(t, "TSC1"); sisters[dev] = blk
        assert f'"{hid}"' in blk
        for tok in ("PGID", "DBUF", "Method (_PS0", "Method (_PS3",
                    "\\_SB.ABD.AVBL", "\\_SB.PEP0.FLD0 = DBUF"):
            assert tok in blk, (dev, tok)
        print(f"  {dev} TSC1 sha={sha_bytes(blk.encode())[:8]} len={len(blk)}: PGID/_PS0/_PS3 ok (HID {hid})")
    a52q = sisters["a52q"]
    for tok in ("\\_SB.I2C8", "0x0049", "0x0009", "\\_SB.GIO0", "\\_SB.PEP0"):
        assert tok in a52q and tok in mblk, tok
    print("  a52q resources == a71 merged (I2C8/0x49/pin9/GIO0/PEP0); _PS0 pattern sister-verbatim x3")
    for kw in ("ABD", "AVBL", "FLD0"):
        assert merged.count(kw) >= 1, kw
    print("  merged9 symbols ABD/AVBL/FLD0 present (scope = lane40)")
    print("TASK3 panel config")
    assert "USE_CUSTOM_DISPLAY_DRIVER      = 1" in dsc
    assert "PcdFrameBufferWidth|1080" in dsc and "PcdFrameBufferHeight|2400" in dsc
    px = UEFI / "Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml"
    ptxt = px.read_text(errors="ignore")
    assert "<HorizontalActive>1080</HorizontalActive>" in ptxt
    assert "<VerticalActive>2400</VerticalActive>" in ptxt
    raw = (UEFI / "Platforms/Samsung/a71Pkg/Include/RAW.inc").read_text(errors="ignore")
    assert "Panel_" not in raw and "FREEFORM" in raw
    pkg = UEFI / "Platforms/Samsung/a71Pkg"
    refs = [str(p.relative_to(pkg)) for p in pkg.rglob("*") if p.is_file()
            and p != px and "Panel_ss_a71" in p.read_text(errors="ignore")]
    assert refs == [], refs
    boe = (UEFI / "Binaries/a71/QcomPkg/RawFiles/Panel_boe_amoled_fhd_plus_dsc_cmd.xml").read_text(errors="ignore")
    assert "1080X2160" in boe
    surya_raw = (UEFI / "Platforms/Xiaomi/suryaPkg/Include/RAW.inc").read_text(errors="ignore")
    assert "Panel_" in surya_raw and "USE_CUSTOM_DISPLAY_DRIVER" in surya_raw
    print("  panel: a71 =1 + 1080x2400 XML orphaned (refs x0), RAW.inc panel x0; surya packages panels; boe 1080x2160 not a71")
    print("TASK4 census note + trio pinning (NO edit anywhere)")
    note = NOTE.read_text(); nsha = sha_bytes(note.encode())
    print(f"  NOTE {NOTE.relative_to(ROOT)} sha256={nsha} size={len(note.encode())}")
    for s in ("CENSUS-NOTE", "no DSDT.aml", "b198f864", "ORPHANED", "lane39"):
        assert s in note, f"note missing {s!r}"
    sysb = (FTDIR / "FingerTipS556A.sys").read_bytes()
    infb = (FTDIR / "FingerTipS556A.inf").read_bytes()
    assert len(sysb) == 36400 and sha_bytes(sysb) == SYS_SHA
    assert sha_bytes(infb) == INF_SHA
    assert len(list(NOTE.parent.glob("*.txt"))) == 18
    print("  trio ok; touchspecs txt x18")
    print("TASK5 FUZZ rng=random.Random(0x7A26) base=scratch SYS; 10 cases <2s/case")
    TMP.mkdir(parents=True, exist_ok=True)
    (TMP / "FingerTipS556A.sys").write_bytes(sysb)
    base = (TMP / "FingerTipS556A.sys").read_bytes()
    print(f"  BASELINE sys_sha256={sha_bytes(base)} size={len(base)} inf_sha256={INF_SHA} note_sha256={nsha}")
    rng = random.Random(0x7A26); cases = []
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
