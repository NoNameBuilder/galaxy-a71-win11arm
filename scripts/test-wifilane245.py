#!/usr/bin/env python3
"""WIFILANE245 harness: Binaries/a71 + Pil cfg census (read-only, proposal).

Basis: scripts/test-wifilane244.py imported (lane244); baseline via lane244.lane243
baseline_cheap verbatim. Measured: Binaries/ holds only a71/ (surya/a52sxq
Binaries paths referenced by RAW.inc absent in this checkout); a71/QcomPkg
x126 files, x42 driver dirs, wlan-named x0, .cfg x2 (QcomChargerCfg,
SecParti in RawFiles + uefipil in pkg RawFiles); PILDxe.inf GUID pinned;
a71 uefipil.cfg sections [ABL][ADSP][CDSP][MODEM][ImageFv] x5, [WLAN] x0,
'wlan' text x0; QcomPkg headers TZ_PIL_AUTH_WLAN_PROC (scm_sip:3658) +
EFICHIPINFO_PART_WLAN=7 (EFIChipInfoTypes:197). Windows WLAN loads via
qcsubsys PD (lane209); UEFI-side PIL WLAN NOT-EVIDENCED needed. Proposal only.
Scratch ONLY tmp/phase-wifilane245/. Fuzz Random(0xC245); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane245"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane244 = _load("test_wifilane244", "test-wifilane244.py")
lane10 = lane244.lane10
mut_region, classifier_sanity = lane244.mut_region, lane244.classifier_sanity
VERDICT = "WIFILANE245-BIN245-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC245, 12, 2.0, 45.0
UEFI = pathlib.Path("/home/signalss/a71/uefi")
BIN = UEFI / "Binaries/a71/QcomPkg"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def bin_pass():
    bindirs = sorted(p.name for p in (UEFI / "Binaries").iterdir() if p.is_dir())
    assert bindirs == ["a71"], f"Binaries dirs x1 a71 only (got {bindirs})"
    files = [p for p in BIN.rglob("*") if p.is_file()]
    assert len(files) == 126, f"Binaries/a71/QcomPkg files x126 exact (got x{len(files)})"
    dirs = sorted({str(p.parent.relative_to(BIN)) for p in files})
    assert len(dirs) == 42, f"driver/raw dirs x42 exact (got x{len(dirs)})"
    assert not [p for p in files if "wlan" in p.name.lower()], "wlan-named files x0"
    pil = (BIN / "Drivers/PILDxe/PILDxe.inf").read_text(errors="ignore")
    assert "BASE_NAME                      = PILDxe" in pil and "FILE_GUID                      = 1D317734-4083-47C6-83EA-E3A42F2A6BFF" in pil, "PILDxe.inf GUID pinned"
    cfg = (UEFI / "Platforms/Samsung/a71Pkg/RawFiles/uefipil.cfg").read_text(errors="ignore")
    cfglines = [l.strip() for l in cfg.splitlines()]
    for sec in ["[ABL]", "[ADSP]", "[CDSP]", "[MODEM]", "[ImageFv]"]:
        assert sec in cfglines, f"uefipil.cfg section {sec} present"
    assert "[WLAN]" not in cfg and "wlan" not in cfg.lower(), "uefipil.cfg [WLAN]/wlan text x0"
    scm = (UEFI / "Silicon/Qualcomm/QcomPkg/Include/Protocol/scm_sip_interface.h").read_text(errors="ignore").splitlines()
    assert "TZ_PIL_AUTH_WLAN_PROC" in scm[3657], "scm_sip_interface.h:3658 TZ_PIL_AUTH_WLAN_PROC"
    chip = (UEFI / "Silicon/Qualcomm/QcomPkg/Include/Protocol/EFIChipInfoTypes.h").read_text(errors="ignore").splitlines()
    assert "EFICHIPINFO_PART_WLAN" in chip[196] and "= 7" in chip[196], "EFIChipInfoTypes.h:197 PART_WLAN=7"
    print("BIN245 Binaries x1(a71) files x126 dirs x42 wlan-named x0; uefipil sections x5 [WLAN] x0; headers x2 MATCH")
    print("BIN245-PROPOSAL-FOR-BOOT-OWNER: [WLAN] PIL section only if UEFI-side WLAN load required (not evidenced; Windows loads via qcsubsys PD lane209); NOT applied")
    print("BIN245-VERDICT plainly: no WiFi binaries/config in Mu tree for a71; PIL WLAN absence is consistent, not a proven defect; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["[ADSP]", "[CDSP]", "[MODEM]", "TZ_PIL_AUTH_WLAN_PROC", "EFICHIPINFO_PART_WLAN"] + dem) + "\n").encode()
    assert orig0.decode().count("[MODEM]") == 1, "fixture baseline MODEM x1"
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
    print(f"FUZZ-DONE seed=0xC245 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    assert wall <= WALL_MAX_S and violations == []
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated demanded count 12->11\n")
            lane244.lane243.baseline_cheap(expect_count=11)
            print("FAIL unexpected: seed passed"); return 1
        dem = lane244.lane243.baseline_cheap(expect_count=12)
        bin_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane245)"
        print(f"live OK: {VERDICT}; Binaries/PIL census pinned (no Mu WiFi payload, proposal only); "
              f"fuzz12 seed0xC245 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
