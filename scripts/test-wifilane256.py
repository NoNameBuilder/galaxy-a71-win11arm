#!/usr/bin/env python3
"""WIFILANE256 harness: AcpiTables file-set + a71.dsc:150/a71.fdf:97-99 uncomment pack FINAL.

Basis: scripts/test-wifilane255.py imported (lane255); baseline via
lane255.baseline_cheap verbatim. Pins surya AcpiTables.inf ASL x11 verbatim,
shared Moorea .aml x10, Common/SSDT.aml 61B, merged9 DSDT 16327B, a71
Silicium-ACPI dir lacking AcpiTables.inf/DSDT.aml, and exact before-lines in
a71.dsc:150 + a71.fdf:97-99. Prints final pack; boot owner lands. No compiling.
Scratch ONLY tmp/phase-wifilane256/. Fuzz Random(0xC256); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane256"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane255 = _load("test_wifilane255", "test-wifilane255.py")
lane10 = lane255.lane10
mut_region, classifier_sanity = lane255.mut_region, lane255.classifier_sanity
baseline_cheap = lane255.baseline_cheap
VERDICT = "WIFILANE256-PACK256-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC256, 12, 2.0, 45.0
SACPI = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
UEFI = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
SURYA_ASL = ["DSDT.aml", "Common/SSDT.aml", "Moorea/APIC.aml", "Moorea/CSRT.aml", "Moorea/DBG2.aml", "Moorea/FACP.aml", "Moorea/FACS.aml", "Moorea/GTDT.aml", "Moorea/IORT.aml", "Moorea/MCFG.aml", "Moorea/PPTT.aml"]
PACK_DIFF = [
 ("a71.dsc", 150, "  #a71/AcpiTables.inf", "  a71/AcpiTables.inf"),
 ("a71.fdf", 97, "  #INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf", "  INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf"),
 ("a71.fdf", 98, "  #INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf", "  INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf"),
 ("a71.fdf", 99, "  #INF RuleOverride = ACPITABLE a71/AcpiTables.inf", "  INF RuleOverride = ACPITABLE a71/AcpiTables.inf"),
]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def asl_list(inf):
    return [l.strip()[4:] for l in inf.read_text(errors="ignore").splitlines() if l.strip().startswith("ASL|")]

def pack_pass():
    sur = SACPI / "Platforms/Xiaomi/surya/AcpiTables.inf"
    v = asl_list(sur)
    assert v == SURYA_ASL, f"surya AcpiTables.inf ASL x11 verbatim order (got {v})"
    assert "7E374E25-8E01-4FEE-87F2-390C23C606CD" in sur.read_text(), "surya FILE_GUID pinned"
    moorea = sorted(p.name for p in (SACPI / "Silicon/Qualcomm/Moorea").glob("*.aml"))
    assert len(moorea) == 10, f"shared Moorea .aml x10 exact (got {moorea})"
    assert (SACPI / "Common/SSDT.aml").stat().st_size == 61, "Common/SSDT.aml 61B"
    aml = ROOT / "acpi/merged9/a71-merged9.aml"
    assert aml.exists() and aml.stat().st_size == 16327, "merged9 DSDT source 16327B"
    a71dir = SACPI / "Platforms/Samsung/a71"
    assert a71dir.is_dir() and not (a71dir / "AcpiTables.inf").exists() and not (a71dir / "DSDT.aml").exists(), "a71 Silicium-ACPI dir present, tables not landed"
    files = {"a71.dsc": (UEFI / "a71.dsc").read_text(errors="ignore").splitlines(),
             "a71.fdf": (UEFI / "a71.fdf").read_text(errors="ignore").splitlines()}
    for fn, ln, before, after in PACK_DIFF:
        assert files[fn][ln - 1] == before, f"{fn}:{ln} before-line exact (got {files[fn][ln-1]!r})"
        assert after == before.replace("#", "", 1), f"{fn}:{ln} after = uncomment"
    print("PACK256 file-set: surya ASL x11 verbatim, Moorea-dir x10, Common/SSDT 61B, merged9 DSDT 16327B, a71 tables absent MATCH")
    print("PACK256-FINAL-FOR-BOOT-OWNER step1: create Silicium-ACPI/Platforms/Samsung/a71/{AcpiTables.inf (surya text verbatim, FILE_GUID 7E374E25-8E01-4FEE-87F2-390C23C606CD), DSDT.aml = merged9 16327B}; Common/Moorea resolve from shared dirs")
    for fn, ln, before, after in PACK_DIFF:
        print(f"PACK256-DIFF {fn}:{ln} -{before.strip()} | +{after.strip()}")
    print("PACK256-FINAL-FOR-BOOT-OWNER step2: apply x4 uncomments above AFTER step1 lands; compiling is boot owner")
    print("PACK256-VERDICT plainly: final AcpiTables+uncomment pack exact vs live text; NO uefi edit here")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(SURYA_ASL + [b for _, _, b, _ in PACK_DIFF] + dem) + "\n").encode()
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
    print(f"FUZZ-DONE seed=0xC256 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        pack_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane256)"
        print(f"live OK: {VERDICT}; AcpiTables+uncomment final pack pinned (proposal only); "
              f"fuzz12 seed0xC256 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
