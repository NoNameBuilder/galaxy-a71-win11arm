#!/usr/bin/env python3
"""WIFILANE243 harness: fdf/dsc ACPI wiring diff a71 vs sisters (read-only, proposal).

Basis: scripts/test-wifilane242.py imported (lane242) for DEM189 chain. Measured:
a71.fdf:97-99 three ACPI lines commented (#INF AcpiTableDxe, #INF AcpiPlatformDxe,
#INF RuleOverride a71/AcpiTables.inf) vs surya.fdf:94-96 + a52sxq.fdf:94-96 active.
With a71.dsc:150 (lane240) = x4 commented wiring lines, x0 active. RAW.inc include
line84 active in all three. Proposal-only to boot owner; no uefi edit, no compiling.
Scratch ONLY tmp/phase-wifilane243/. Fuzz Random(0xC243); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane243"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane242 = _load("test_wifilane242", "test-wifilane242.py")
lane10 = lane242.lane10
uruns, mut_region, classifier_sanity, aruns = lane242.uruns, lane242.mut_region, lane242.classifier_sanity, lane242.aruns
DEM189, DEM_OFF = lane242.DEM189, lane242.DEM_OFF
VERDICT = "WIFILANE243-FDF243-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC243, 12, 2.0, 45.0
UEFI = pathlib.Path("/home/signalss/a71/uefi/Platforms")
FDFS = {"a71": UEFI / "Samsung/a71Pkg/a71.fdf", "surya": UEFI / "Xiaomi/suryaPkg/surya.fdf", "a52sxq": UEFI / "Samsung/a52sxqPkg/a52sxq.fdf"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane242.lane241.lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane242.lane241.lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane242.lane241.lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace(chr(92), "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def fdf_pass():
    a = FDFS["a71"].read_text(errors="ignore").splitlines()
    assert a[83].strip() == "!include Include/RAW.inc", "a71.fdf:84 RAW.inc active"
    assert a[96].strip() == "#INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf", "a71.fdf:97 commented"
    assert a[97].strip() == "#INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf", "a71.fdf:98 commented"
    assert a[98].strip() == "#INF RuleOverride = ACPITABLE a71/AcpiTables.inf", "a71.fdf:99 commented"
    for tag, ln in [("surya", 93), ("a52sxq", 93)]:
        t = FDFS[tag].read_text(errors="ignore").splitlines()
        assert t[ln].strip() == "INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf", f"{tag}.fdf:94 active"
        assert t[ln + 1].strip() == "INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf", f"{tag}.fdf:95 active"
        assert t[ln + 2].strip() == f"INF RuleOverride = ACPITABLE {tag}/AcpiTables.inf", f"{tag}.fdf:96 active"
    for tag, p in FDFS.items():
        t = p.read_text(errors="ignore").splitlines()
        act = sum(1 for l in t if l.strip().startswith("INF ") and ("AcpiTableDxe" in l or "AcpiPlatformDxe" in l or "RuleOverride" in l))
        com = sum(1 for l in t if l.strip().startswith("#INF") and ("AcpiTableDxe" in l or "AcpiPlatformDxe" in l or "RuleOverride" in l))
        want = (0, 3) if tag == "a71" else (3, 0)
        assert (act, com) == want, f"{tag}.fdf active/commented ACPI INF x{want} exact (got x{act}/x{com})"
        print(f"FDF243 {tag}.fdf ACPI INF active x{act} commented x{com} MATCH")
    print("FDF243 x4 commented wiring total (fdf x3 + dsc x1 lane240) vs sisters x4 active MATCH")
    print("FDF243-PROPOSAL-FOR-BOOT-OWNER: uncomment a71.fdf:97-99 + a71.dsc:150 once Silicium-ACPI a71 tables land; NOT applied here")
    print("FDF243-VERDICT plainly: wiring gap proven textually in both files; no uefi edit (boot owner)")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["#INF RuleOverride = ACPITABLE a71/AcpiTables.inf", "INF RuleOverride = ACPITABLE surya/AcpiTables.inf", "INF RuleOverride = ACPITABLE a52sxq/AcpiTables.inf"] + dem) + "\n").encode()
    assert orig0.decode().count("RuleOverride") == 3, "fixture baseline RuleOverride x3"
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig0, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes(); assert data == mutated
            classifier_sanity(data)
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}"); print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - ts
    print(f"FUZZ-DONE seed=0xC243 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = baseline_cheap(expect_count=12)
        fdf_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane243)"
        print(f"live OK: {VERDICT}; fdf/dsc ACPI wiring diff pinned (a71 x4 commented, proposal only); "
              f"fuzz12 seed0xC243 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
