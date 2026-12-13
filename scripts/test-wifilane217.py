#!/usr/bin/env python3
"""WIFILANE217 harness: Include/Needs chain pin both INFs (no edit).

Basis: scripts/test-wifilane216.py imported (lane216) for DEM189 chain. Measured:
qcwlan Include=netvwifibus.inf x6 + Needs x6 {VWiFiBus.CopyFiles x2, .Services x2,
.PnPFilterRegistration.HW x2} (NORMAL+NMODEM x2 each); netvwifibus.inf loose-ABSENT
vendor-wide (Windows inbox assumption NOT-EVIDENCED host-side); qcsubsys x0.
Scratch ONLY tmp/phase-wifilane217/. Fuzz Random(0xC217); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane217"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane216 = _load("test_wifilane216", "test-wifilane216.py")
lane10 = lane216.lane10
uruns, mut_region, classifier_sanity, aruns = lane216.uruns, lane216.mut_region, lane216.classifier_sanity, lane216.aruns
DEM189, DEM_OFF = lane216.DEM189, lane216.DEM_OFF
VERDICT = "WIFILANE217-INCLUDE217-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC217, 12, 2.0, 45.0
NEEDS_EXPECT = {"VWiFiBus.CopyFiles": 2, "VWiFiBus.Services": 2, "VWiFiBus.PnPFilterRegistration.HW": 2}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def baseline_cheap(expect_count):
    qw = ROOT / lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def include_pass():
    q = inf_lines("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
    inc = [l.strip() for l in q if re.match(r"\s*Include\s*=", l)]
    needs = [l.split("=", 1)[1].strip() for l in q if re.match(r"\s*Needs\s*=", l)]
    assert len(inc) == 6 and all("netvwifibus.inf" in l for l in inc), f"qcwlan Include x6 netvwifibus exact (got x{len(inc)})"
    assert dict(Counter(needs)) == NEEDS_EXPECT, f"qcwlan Needs census exact (got {dict(Counter(needs))})"
    s = inf_lines("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
    assert [l for l in s if re.match(r"\s*(Include|Needs)\s*=", l)] == [], "qcsubsys Include/Needs x0 exact"
    hits = [str(p) for p in (ROOT / "vendor").rglob("netvwifibus.inf")]
    assert hits == [], f"netvwifibus.inf loose-absent vendor-wide (got {hits})"
    print("INCLUDE217 qcwlan Include x6/Needs x6 (CopyFiles/Services/HW x2 each), netvwifibus loose-absent, qcsubsys x0 MATCH")
    print("INCLUDE217-VERDICT plainly: inbox-INF presence on target NOT-EVIDENCED host-side (standard Windows VWiFiBus inbox pattern by name only); no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["Include = netvwifibus.inf"] * 6 + list(NEEDS_EXPECT) + dem) + "\n").encode()
    assert orig0.decode().count("netvwifibus.inf") == 6, "fixture baseline netvwifibus x6"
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
    print(f"FUZZ-DONE seed=0xC217 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        include_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane217)"
        print(f"live OK: {VERDICT}; Include/Needs x6 pinned, inbox file loose-absent stated; "
              f"fuzz12 seed0xC217 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
