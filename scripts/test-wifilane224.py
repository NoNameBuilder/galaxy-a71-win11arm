#!/usr/bin/env python3
"""WIFILANE224 harness: SUBSYSACL/Drivers_Dir/AMSS_PDInfo sections pinned (no edit).

Basis: scripts/test-wifilane223.py imported (lane223) for DEM189 chain. Measured:
[SUBSYSACL] @182 SDDL line183 exact; [Drivers_Dir] @185 lines186-187 both .sys,
DestinationDirs line23 Drivers_Dir=13, CopyFiles refs x7 (lines86-147);
[AMSS_PDInfo] @190 NumPDs=1 line191 + PDInfo\\0 WLAN (lane209 lines192-193).
Scratch ONLY tmp/phase-wifilane224/. Fuzz Random(0xC224); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane224"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane223 = _load("test_wifilane223", "test-wifilane223.py")
lane10 = lane223.lane10
uruns, mut_region, classifier_sanity, aruns = lane223.uruns, lane223.mut_region, lane223.classifier_sanity, lane223.aruns
DEM189, DEM_OFF = lane223.DEM189, lane223.DEM_OFF
VERDICT = "WIFILANE224-PDINFO224-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC224, 12, 2.0, 45.0
SDDL = 'HKR,, Security,, "D:P(A;;GA;;;BA)(A;;GA;;;SY)(A;;GA;;;S-1-5-84-0-0-0-0-0)"'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def pdinfo_pass():
    qs = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
    s = qs.read_bytes()[2:].decode("utf-16le").splitlines()
    assert s[181] == "[SUBSYSACL]" and s[182] == SDDL, "SUBSYSACL @182-183 SDDL exact"
    assert s[184] == "[Drivers_Dir]" and s[185] == "qcsubsys7150.sys" and s[186] == "qcsubsysti7150.sys", "Drivers_Dir @185-187 exact"
    assert s[22] == "Drivers_Dir = 13", "DestinationDirs Drivers_Dir=13 line23 exact"
    cps = [l for l in s if "CopyFiles" in l and "Drivers_Dir" in l]
    assert len(cps) == 7, f"CopyFiles=Drivers_Dir refs x7 exact (got x{len(cps)})"
    assert s[189] == "[AMSS_PDInfo]", "AMSS_PDInfo @190 exact"
    assert s[190] == 'HKR, PDInfo,   "NumPDs", %REG_DWORD%, 0x00000001', "NumPDs=1 line191 exact"
    assert "%WLAN_PD_NAME%" in s[191] and "%GUID_WLAN_PD%" in s[192], "PDInfo\\0 WLAN lines192-193 (lane209)"
    print("PDINFO224 SUBSYSACL SDDL + Drivers_Dir dest13/CopyFiles x7 + AMSS_PDInfo NumPDs=1 MATCH")
    print("PDINFO224-VERDICT plainly: textual pins only; SDDL/PD runtime semantics NOT-EVIDENCED host-side; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["Drivers_Dir = 13", "CopyFiles = Drivers_Dir", '"NumPDs"'] + dem) + "\n").encode()
    assert orig0.decode().count("Drivers_Dir") == 2, "fixture baseline Drivers_Dir x2"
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
    print(f"FUZZ-DONE seed=0xC224 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        pdinfo_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane224)"
        print(f"live OK: {VERDICT}; SUBSYSACL/Drivers_Dir/AMSS_PDInfo pinned; "
              f"fuzz12 seed0xC224 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
