#!/usr/bin/env python3
"""WIFILANE226 harness: SUBSYSReg* + Wdf sections pinned (no edit).

Basis: scripts/test-wifilane225.py imported (lane225) for DEM189 chain. Measured:
[SUBSYSReg] @370 RPEC ADSP GUID line374; [SUBSYSReg_AMSS_COMMON] @404 Interfaces
line406 + SHUT=1 line408 + VLMT binary line410; [_AMSS_MSM] @419 RPEC x2 line420;
[_AMSS_APQ_A] @422; [_AMSS_MPTM] @426 VLMT line428; [SUBSYS_Device.NT.Wdf] @462
KmdfLibraryVersion=1.25 line465. Scratch ONLY tmp/phase-wifilane226/.
Fuzz Random(0xC226); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane226"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane225 = _load("test_wifilane225", "test-wifilane225.py")
lane10 = lane225.lane10
uruns, mut_region, classifier_sanity, aruns = lane225.uruns, lane225.mut_region, lane225.classifier_sanity, lane225.aruns
DEM189, DEM_OFF = lane225.DEM189, lane225.DEM_OFF
VERDICT = "WIFILANE226-SUBREG226-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC226, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def subreg_pass():
    qs = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
    s = qs.read_bytes()[2:].decode("utf-16le").splitlines()
    assert s[369] == "[SUBSYSReg]", "SUBSYSReg @370 exact"
    assert "{99CA9C16-4E1E-4970-B49E-2CA56753588B}" in s[373], "ADSP RPEC GUID line374"
    assert s[403] == "[SUBSYSReg_AMSS_COMMON]", "AMSS_COMMON @404 exact"
    assert "%GUID_TFTP_INTERFACE%" in s[405], "AMSS Interfaces TFTP line406"
    assert '"SHUT", %REG_DWORD%, 1' in s[407], "SHUT=1 line408"
    assert s[418] == "[SUBSYSReg_AMSS_MSM]", "AMSS_MSM @419 exact"
    assert s[419].count("{") == 2, "AMSS_MSM RPEC GUIDs x2 line420"
    assert s[421] == "[SUBSYSReg_AMSS_APQ_A]", "AMSS_APQ_A @422 exact"
    assert s[425] == "[SUBSYSReg_AMSS_MPTM]", "AMSS_MPTM @426 exact"
    assert s[461] == "[SUBSYS_Device.NT.Wdf]", "Wdf install @462 exact"
    assert s[462] == "KmdfService = qcsubsys, SUBSYS_wdfsect", "KmdfService line463 exact"
    assert s[464] == "KmdfLibraryVersion = 1.25", "KmdfLibraryVersion=1.25 line465 exact"
    assert s[466] == "[WLAN_Hashmapping]", "WLAN_Hashmapping @467 exact (lane209)"
    print("SUBREG226 SUBSYSReg x5 sections + Wdf Kmdf 1.25 pinned MATCH")
    print("SUBREG226-VERDICT plainly: GUID/VLMT semantics by name only NOT-EVIDENCED; textual pin; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["KmdfLibraryVersion = 1.25", "[SUBSYSReg]", "%GUID_TFTP_INTERFACE%"] + dem) + "\n").encode()
    assert orig0.decode().count("SUBSYSReg") == 1, "fixture baseline SUBSYSReg x1"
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
    print(f"FUZZ-DONE seed=0xC226 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        subreg_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane226)"
        print(f"live OK: {VERDICT}; SUBSYSReg/Wdf pinned (Kmdf 1.25); "
              f"fuzz12 seed0xC226 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
