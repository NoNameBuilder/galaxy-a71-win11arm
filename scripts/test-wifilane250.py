#!/usr/bin/env python3
"""WIFILANE250 harness: a71.dsc/fdf uncomment diff pack (text only, boot lands).

Basis: scripts/test-wifilane249.py imported (lane249); baseline via
lane249.baseline_cheap verbatim. Pack: dsc:150 '#a71/AcpiTables.inf' ->
'a71/AcpiTables.inf'; fdf:97-99 '#INF ...' -> 'INF ...' x3 (exact strings asserted
against live uefi text; sister active forms pinned lane243). Prerequisite: lane248
AcpiTables pack landed first. Printed in log; uefi tree untouched, no compiling.
Scratch ONLY tmp/phase-wifilane250/. Fuzz Random(0xC250); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane250"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane249 = _load("test_wifilane249", "test-wifilane249.py")
lane10 = lane249.lane10
mut_region, classifier_sanity = lane249.mut_region, lane249.classifier_sanity
baseline_cheap = lane249.baseline_cheap
VERDICT = "WIFILANE250-DIFF250-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC250, 12, 2.0, 45.0
UEFI = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
DSC = UEFI / "a71.dsc"
FDF = UEFI / "a71.fdf"
PACK = [
 ("a71.dsc", 150, "  #a71/AcpiTables.inf", "  a71/AcpiTables.inf"),
 ("a71.fdf", 97, "  #INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf", "  INF MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf"),
 ("a71.fdf", 98, "  #INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf", "  INF MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf"),
 ("a71.fdf", 99, "  #INF RuleOverride = ACPITABLE a71/AcpiTables.inf", "  INF RuleOverride = ACPITABLE a71/AcpiTables.inf"),
]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def diff_pass():
    files = {"a71.dsc": DSC.read_text(errors="ignore").splitlines(), "a71.fdf": FDF.read_text(errors="ignore").splitlines()}
    for fn, ln, before, after in PACK:
        cur = files[fn][ln - 1]
        assert cur == before, f"{fn}:{ln} before-line exact (got {cur!r})"
        assert after.lstrip().startswith(("a71/", "INF ")), f"{fn}:{ln} after-form sane"
        assert after == before.replace("#", "", 1) or after == before[1:], f"{fn}:{ln} after = uncomment(before)"
        print(f"DIFF250 {fn}:{ln} -{before.strip()} | +{after.strip()} MATCH")
    print("DIFF250-PACK-FOR-BOOT-OWNER: apply x4 uncomments AFTER lane248 AcpiTables.inf+DSDT.aml land in Silicium-ACPI/Platforms/Samsung/a71/; shown as unified diff below")
    print("DIFF250 --- a71.dsc +++ a71.dsc @@ -150 @@ -#a71/AcpiTables.inf +a71/AcpiTables.inf")
    print("DIFF250 --- a71.fdf +++ a71.fdf @@ -97,3 +97,3 @@ -#INF AcpiTableDxe -#INF AcpiPlatformDxe -#INF RuleOverride +INF AcpiTableDxe +INF AcpiPlatformDxe +INF RuleOverride")
    print("DIFF250-VERDICT plainly: x4-line uncomment pack exact vs live text; prerequisite lane248 landing is boot owner; NO uefi edit here")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join([b for _, _, b, _ in PACK] + dem) + "\n").encode()
    assert orig0.decode().count("#INF") == 3, "fixture baseline #INF x3"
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
    print(f"FUZZ-DONE seed=0xC250 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        diff_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane250)"
        print(f"live OK: {VERDICT}; uncomment diff pack x4 pinned (proposal only, uefi untouched); "
              f"fuzz12 seed0xC250 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
