#!/usr/bin/env python3
"""WIFILANE227 harness: AMSS_Children MQBI/APQ_A variants census (no edit).

Basis: scripts/test-wifilane226.py imported (lane226) for DEM189 chain. Measured:
[AMSS_Children_MSM_MQBI] @252 NumChildren Desktop=2 + Mobile=2, QCOM142B x2,
WLAN GUID x2, child0 WLAN fields as MSM. [AMSS_Children_APQ_A] @293
NumChildren Desktop=1 only (Mobile x0), QCOM142B x1, WLAN GUID x1. Variant
asymmetry pinned as-is (no edit basis). Scratch ONLY tmp/phase-wifilane227/.
Fuzz Random(0xC227); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane227"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane226 = _load("test_wifilane226", "test-wifilane226.py")
lane10 = lane226.lane10
uruns, mut_region, classifier_sanity, aruns = lane226.uruns, lane226.mut_region, lane226.classifier_sanity, lane226.aruns
DEM189, DEM_OFF = lane226.DEM189, lane226.DEM_OFF
VERDICT = "WIFILANE227-CHILDVAR227-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC227, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def section_body(lines, name):
    out = []; on = False
    for l in lines:
        if l.strip() == f"[{name}]": on = True; continue
        if on and l.strip().startswith("["): break
        if on: out.append(l)
    return out

def childvar_pass():
    qs = ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf"
    s = qs.read_bytes()[2:].decode("utf-16le").splitlines()
    assert s[251] == "[AMSS_Children_MSM_MQBI]", "MQBI @252 exact"
    assert s[292] == "[AMSS_Children_APQ_A]", "APQ_A @293 exact"
    mq = section_body(s, "AMSS_Children_MSM_MQBI")
    assert any('"NumChildren", %REG_DWORD%, 0x00000002' in l and "Desktop" in l for l in mq), "MQBI Desktop NumChildren=2"
    assert any('"NumChildren", %REG_DWORD%, 0x00000002' in l and "Mobile" in l for l in mq), "MQBI Mobile NumChildren=2"
    assert sum("QCOM142B" in l for l in mq) == 2 and sum("%GUID_WLAN_PD%" in l for l in mq) == 2, "MQBI QCOM142B/WLAN-GUID x2"
    ap = section_body(s, "AMSS_Children_APQ_A")
    assert any('"NumChildren", %REG_DWORD%, 0x00000001' in l and "Desktop" in l for l in ap), "APQ Desktop NumChildren=1"
    assert sum("Mobile" in l for l in ap) == 0, "APQ Mobile subkeys x0"
    assert sum("QCOM142B" in l for l in ap) == 1 and sum("%GUID_WLAN_PD%" in l for l in ap) == 1, "APQ QCOM142B/WLAN-GUID x1"
    print("CHILDVAR227 MQBI NumChildren D2/M2 WLANx2; APQ_A NumChildren D1-only WLANx1 MATCH")
    print("CHILDVAR227-VERDICT plainly: variant asymmetry as-designed textually; runtime NOT-EVIDENCED; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["QCOM142B", "NumChildren", "[AMSS_Children_MSM_MQBI]", "[AMSS_Children_APQ_A]"] + dem) + "\n").encode()
    assert orig0.decode().count("QCOM142B") == 1, "fixture baseline HID x1"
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
    print(f"FUZZ-DONE seed=0xC227 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        childvar_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane227)"
        print(f"live OK: {VERDICT}; Children MQBI/APQ variants pinned; "
              f"fuzz12 seed0xC227 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
