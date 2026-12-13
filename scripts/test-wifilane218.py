#!/usr/bin/env python3
"""WIFILANE218 harness: ControlFlags + qcwlan EventLog sections pinned (no edit).

Basis: scripts/test-wifilane217.py imported (lane217) for DEM189 chain. Measured:
qcwlan [ControlFlags] @line20 empty; [QcWlan.EventLog] @278 AddReg
QcWlan.AddEventLog.reg @281-283 (%%SystemRoot%% netevent.dll, TypesSupported 7).
qcsubsys [ControlFlags] @32 ExcludeFromSelect = *. Scratch ONLY tmp/phase-wifilane218/.
Fuzz Random(0xC218); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane218"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane217 = _load("test_wifilane217", "test-wifilane217.py")
lane10 = lane217.lane10
uruns, mut_region, classifier_sanity, aruns = lane217.uruns, lane217.mut_region, lane217.classifier_sanity, lane217.aruns
DEM189, DEM_OFF = lane217.DEM189, lane217.DEM_OFF
VERDICT = "WIFILANE218-EVENT218-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC218, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def baseline_cheap(expect_count):
    qw = ROOT / lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def event_pass():
    q = inf_lines("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
    assert q[19] == "[ControlFlags]" and q[22] == "[Manufacturer]", "qcwlan ControlFlags @20 empty (lines21-22 blank)"
    assert q[277] == "[QcWlan.EventLog]" and q[278] == "AddReg = QcWlan.AddEventLog.reg", "EventLog @278-279 exact"
    assert q[280] == "[QcWlan.AddEventLog.reg]", "AddEventLog.reg @281 exact"
    assert q[281] == 'HKR,, EventMessageFile, 0x00020000, "%%SystemRoot%%\\System32\\netevent.dll"', "EventMessageFile line282 exact"
    assert q[282] == "HKR,, TypesSupported,   0x00010001, 7", "TypesSupported line283 exact"
    s = inf_lines("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
    assert s[31] == "[ControlFlags]" and s[32] == "ExcludeFromSelect = *", "qcsubsys ControlFlags @32-33 exact"
    print("EVENT218 qcwlan ControlFlags-empty + EventLog netevent.dll/Types7; qcsubsys ExcludeFromSelect=* MATCH")
    print("EVENT218-VERDICT plainly: textual pins only; event-log runtime NOT-EVIDENCED; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["[ControlFlags]", "ExcludeFromSelect = *", "netevent.dll", "TypesSupported"] + dem) + "\n").encode()
    assert orig0.decode().count("ControlFlags") == 1, "fixture baseline ControlFlags x1"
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
    print(f"FUZZ-DONE seed=0xC218 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        event_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane218)"
        print(f"live OK: {VERDICT}; ControlFlags/EventLog pinned x2 INFs; "
              f"fuzz12 seed0xC218 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
