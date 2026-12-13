#!/usr/bin/env python3
"""WIFILANE246 harness: ConfigurationMapLib + DSC PCD diff (read-only).

Basis: scripts/test-wifilane245.py imported (lane245); baseline via
lane245.lane244.lane243.baseline_cheap (via lane243) verbatim. Measured: ConfigurationMapLib.c
lines/bytes a71 62/2384, surya 50/1538, a52sxq 57/1765, 'wlan' x0 all; DSC lines
a71 x153, surya x85, a52sxq x90; 'Pcd' x19/x13/x14; 'wlan' x0 all; 'qcom' x2/x2/x3
(PcdPlatformType WP/WP/LA + LA-only PcdStorageIsUfs3). No WiFi PCD/config
discrepancy in own-domain pkg text; nothing to fix. Scratch ONLY
tmp/phase-wifilane246/. Fuzz Random(0xC246); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane246"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane245 = _load("test_wifilane245", "test-wifilane245.py")
lane10 = lane245.lane10
mut_region, classifier_sanity = lane245.mut_region, lane245.classifier_sanity
VERDICT = "WIFILANE246-CFG246-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC246, 12, 2.0, 45.0
UEFI = pathlib.Path("/home/signalss/a71/uefi/Platforms")
CFGMAP = {"a71": (62, 2384), "surya": (50, 1538), "a52sxq": (57, 1765)}
DSC = {"a71": (153, 19, 2), "surya": (85, 13, 2), "a52sxq": (90, 14, 3)}
RELS = {
 "a71": ("Samsung/a71Pkg/Library/ConfigurationMapLib/ConfigurationMapLib.c", "Samsung/a71Pkg/a71.dsc"),
 "surya": ("Xiaomi/suryaPkg/Library/ConfigurationMapLib/ConfigurationMapLib.c", "Xiaomi/suryaPkg/surya.dsc"),
 "a52sxq": ("Samsung/a52sxqPkg/Library/ConfigurationMapLib/ConfigurationMapLib.c", "Samsung/a52sxqPkg/a52sxq.dsc"),
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def cfg_pass():
    for tag, (crel, drel) in RELS.items():
        ct = (UEFI / crel).read_bytes()
        assert (len(ct.decode(errors="ignore").splitlines()), len(ct)) == CFGMAP[tag], f"{tag} ConfigurationMapLib lines/bytes exact"
        assert b"wlan" not in ct.lower(), f"{tag} ConfigurationMapLib wlan x0"
        dt = (UEFI / drel).read_text(errors="ignore")
        lines, npcd, nqcom = DSC[tag]
        assert len(dt.splitlines()) == lines and dt.count("Pcd") == npcd and dt.lower().count("qcom") == nqcom, f"{tag} DSC lines/Pcd/qcom exact"
        assert "wlan" not in dt.lower(), f"{tag} DSC wlan x0"
        print(f"CFG246 {tag} cfgmap {CFGMAP[tag]} dsc lines x{lines} Pcd x{npcd} qcom x{nqcom} wlan x0 MATCH")
    a = (UEFI / "Samsung/a71Pkg/a71.dsc").read_text(errors="ignore").splitlines()
    assert 'gQcomPkgTokenSpaceGuid.PcdPlatformType|"WP"' in a[94], "a71.dsc:95 PcdPlatformType WP"
    s = (UEFI / "Xiaomi/suryaPkg/surya.dsc").read_text(errors="ignore").splitlines()
    assert 'gQcomPkgTokenSpaceGuid.PcdPlatformType|"WP"' in s[67], "surya.dsc:68 PcdPlatformType WP"
    x = (UEFI / "Samsung/a52sxqPkg/a52sxq.dsc").read_text(errors="ignore").splitlines()
    assert 'gQcomPkgTokenSpaceGuid.PcdPlatformType|"LA"' in x[67], "a52sxq.dsc:68 PcdPlatformType LA"
    assert "PcdStorageIsUfs3" in x[72], "a52sxq.dsc:73 PcdStorageIsUfs3 (LA-only)"
    print("CFG246-VERDICT plainly: no WiFi config/PCD text in any pkg; platform-type diff is SoC-class, not WiFi; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['gQcomPkgTokenSpaceGuid.PcdPlatformType|"WP"', 'gQcomPkgTokenSpaceGuid.PcdPlatformType|"LA"', "PcdStorageIsUfs3"] + dem) + "\n").encode()
    assert orig0.decode().count("PcdPlatformType") == 2, "fixture baseline PcdPlatformType x2"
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
    print(f"FUZZ-DONE seed=0xC246 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            lane245.lane244.lane243.baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = lane245.lane244.lane243.baseline_cheap(expect_count=12)
        cfg_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane246)"
        print(f"live OK: {VERDICT}; ConfigurationMapLib/DSC diff pinned (no WiFi config text, no edit); "
              f"fuzz12 seed0xC246 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
