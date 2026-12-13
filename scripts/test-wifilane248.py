#!/usr/bin/env python3
"""WIFILANE248 harness: a71 AcpiTables.inf readiness pack spec (text only, no landing).

Basis: scripts/test-wifilane247.py imported (lane247); baseline via
lane247.lane246.lane245.lane244.lane243 baseline_cheap verbatim. Measured:
surya AcpiTables.inf ASL x11 (DSDT, Common/SSDT, Moorea x9), a52sxq ASL x11
(Kodiak x9: no FACS, +SPCR), same FILE_GUID both. Shared Moorea dir .aml x10
(incl DSDT_Minimal, INF-unreferenced); Common/SSDT.aml 61B present. Repo
acpi/moorea-fixed x7 = INF Moorea set minus CSRT/MCFG. merged9 DSDT source
a71-merged9.aml 16327B present. Pack printed in log; uefi tree untouched.
Scratch ONLY tmp/phase-wifilane248/. Fuzz Random(0xC248); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane248"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane247 = _load("test_wifilane247", "test-wifilane247.py")
lane10 = lane247.lane10
mut_region, classifier_sanity = lane247.mut_region, lane247.classifier_sanity
baseline_cheap = lane247.lane246.lane245.lane244.lane243.baseline_cheap
VERDICT = "WIFILANE248-ACPI248-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC248, 12, 2.0, 45.0
SACPI = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
SURYA_ASL = ["DSDT.aml", "Common/SSDT.aml", "Moorea/APIC.aml", "Moorea/CSRT.aml", "Moorea/DBG2.aml", "Moorea/FACS.aml", "Moorea/FACP.aml", "Moorea/GTDT.aml", "Moorea/IORT.aml", "Moorea/MCFG.aml", "Moorea/PPTT.aml"]
MOOREA_DIR = SACPI / "Silicon/Qualcomm/Moorea"
ACPI_PACK = """[Defines]
  INF_VERSION                    = 0x00010005
  BASE_NAME                      = AcpiTables
  FILE_GUID                      = 7E374E25-8E01-4FEE-87F2-390C23C606CD
  MODULE_TYPE                    = USER_DEFINED
  VERSION_STRING                 = 1.0

[Binaries]
  ASL|DSDT.aml
  ASL|Common/SSDT.aml
  ASL|Moorea/APIC.aml
  ASL|Moorea/CSRT.aml
  ASL|Moorea/DBG2.aml
  ASL|Moorea/FACS.aml
  ASL|Moorea/FACP.aml
  ASL|Moorea/GTDT.aml
  ASL|Moorea/IORT.aml
  ASL|Moorea/MCFG.aml
  ASL|Moorea/PPTT.aml"""

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def asl_list(inf):
    return [l.strip()[4:] for l in inf.read_text(errors="ignore").splitlines() if l.strip().startswith("ASL|")]

def acpi248_pass():
    sur = SACPI / "Platforms/Xiaomi/surya/AcpiTables.inf"
    a52 = SACPI / "Platforms/Samsung/a52sxq/AcpiTables.inf"
    assert asl_list(sur) == SURYA_ASL or sorted(asl_list(sur)) == sorted(SURYA_ASL), "surya ASL set pinned"
    v = asl_list(sur)
    assert len(v) == 11 and set(v) == set(SURYA_ASL), f"surya ASL x11 exact (got x{len(v)})"
    x = asl_list(a52)
    assert len(x) == 11 and "Kodiak/FACS.aml" not in x and "Kodiak/SPCR.aml" in x, "a52sxq ASL x11 Kodiak diff pinned"
    assert "7E374E25-8E01-4FEE-87F2-390C23C606CD" in sur.read_text() and "7E374E25-8E01-4FEE-87F2-390C23C606CD" in a52.read_text(), "sister FILE_GUID shared"
    moorea = sorted(p.name for p in MOOREA_DIR.glob("*.aml"))
    assert len(moorea) == 10 and "DSDT_Minimal.aml" in moorea, f"shared Moorea .aml x10 exact (got {moorea})"
    inf_moorea = sorted(s.split("/")[1] for s in SURYA_ASL if s.startswith("Moorea/"))
    assert set(inf_moorea) <= set(moorea) and len(inf_moorea) == 9, "surya Moorea INF set x9 subset of shared dir"
    assert (SACPI / "Common/SSDT.aml").exists() and (SACPI / "Common/SSDT.aml").stat().st_size == 61, "Common/SSDT.aml 61B present"
    mf = sorted(p.name for p in (ROOT / "acpi/moorea-fixed").glob("*.aml"))
    assert mf == ["APIC.aml", "DBG2.aml", "FACP.aml", "FACS.aml", "GTDT.aml", "IORT.aml", "PPTT.aml"], f"repo moorea-fixed x7 exact (got {mf})"
    assert set(inf_moorea) - set(mf) == {"CSRT.aml", "MCFG.aml"}, "repo moorea-fixed missing CSRT/MCFG vs INF set"
    aml = ROOT / "acpi/merged9/a71-merged9.aml"
    assert aml.exists() and aml.stat().st_size == 16327, "merged9 DSDT.aml source 16327B present"
    print("ACPI248 surya ASL x11 / a52sxq x11 / Moorea-dir x10 / moorea-fixed x7 / merged9 DSDT 16327B MATCH")
    print("ACPI248-PACK-FOR-BOOT-OWNER: Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf = below (surya Moorea template verbatim) + DSDT.aml from merged9; NOT written here")
    for l in ACPI_PACK.splitlines():
        print(f"ACPI248-PACK {l}")
    print("ACPI248-VERDICT plainly: readiness spec complete textually; landing/compiling is boot owner; NO uefi edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(SURYA_ASL + dem) + "\n").encode()
    assert orig0.decode().count("Moorea/") == 9, "fixture baseline Moorea x9"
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
    print(f"FUZZ-DONE seed=0xC248 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        acpi248_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane248)"
        print(f"live OK: {VERDICT}; AcpiTables readiness pack pinned (spec text only, boot lands); "
              f"fuzz12 seed0xC248 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
