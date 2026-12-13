#!/usr/bin/env python3
"""WIFILANE214 harness: Models-section completeness both INFs (refs resolve, no edit).

Basis: scripts/test-wifilane213.py imported (lane213) for DEM189 chain. Measured:
qcwlan sections x40, Manufacturer line24, models lines30-36 x7 (post-lane196 SECA7150);
qcsubsys sections x56, Manufacturer line40 (16299+18912), Standard sections @45/@65.
Assert: every Models install-section reference resolves to a present [section] header.
Scratch ONLY tmp/phase-wifilane214/. Fuzz Random(0xC214); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane214"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane213 = _load("test_wifilane213", "test-wifilane213.py")
lane10 = lane213.lane10
uruns, mut_region, classifier_sanity, aruns = lane213.uruns, lane213.mut_region, lane213.classifier_sanity, lane213.aruns
DEM189, DEM_OFF = lane213.DEM189, lane213.DEM_OFF
VERDICT = "WIFILANE214-MODELS214-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC214, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def baseline_cheap(expect_count):
    qw = ROOT / lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def models_pass():
    q = inf_lines("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
    qsecs = [l.strip() for l in q if l.strip().startswith("[")]
    assert len(qsecs) == 40, f"qcwlan sections x40 exact (got x{len(qsecs)})"
    assert q[23] == "%QUALCOMM% = QUALCOMM, NTARM64.10.0...16299", "qcwlan Manufacturer line24 exact"
    qmodels = q[29:36]
    assert len(qmodels) == 7 and all(l.startswith("%WLAN.DeviceDesc%") for l in qmodels), "qcwlan models x7 lines30-36"
    assert "SUBSYS_SECA7150" in qmodels[5] and "QcWlan.NMODEM.ndi.NTARM64" in qmodels[5], "line35 NMODEM SECA7150 (lane196) exact"
    qrefs = {l.split("=", 1)[1].split(",")[0].strip() for l in qmodels}
    assert qrefs == {"QcWlan.ndi.NTARM64", "QcWlan.NMODEM.ndi.NTARM64"}, f"qcwlan install refs x2 exact (got {sorted(qrefs)})"
    for r in qrefs:
        assert f"[{r}]" in qsecs, f"qcwlan install section [{r}] present"
    s = inf_lines("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
    ssecs = [l.strip() for l in s if l.strip().startswith("[")]
    assert len(ssecs) == 56, f"qcsubsys sections x56 exact (got x{len(ssecs)})"
    assert s[39] == "%QUALCOMM% = Standard, NTARM64.10.0...16299, NTARM64.10.0...18912", "qcsubsys Manufacturer line40 exact"
    assert s[44] == "[Standard.NTARM64.10.0...16299]" and s[64] == "[Standard.NTARM64.10.0...18912]", "Standard sections @45/@65 exact"
    srefs = set()
    for start in (45, 65):  # 0-based: first model line after header
        for l in s[start:]:
            if l.strip().startswith("["): break
            if "=" in l:
                srefs.add(l.split("=", 1)[1].split(",")[0].strip())
    assert srefs, "qcsubsys model refs non-empty"
    for r in sorted(srefs):
        assert f"[{r}]" in ssecs or f"[{r}.NT]" in ssecs, f"qcsubsys install section [{r}]/.NT present"
    n_bare = sum(1 for r in srefs if f"[{r}]" in ssecs)
    print(f"MODELS214 qcwlan sections x40 models x7 refs x2 resolve; qcsubsys sections x56 refs x{len(srefs)} resolve (bare x{n_bare}, .NT-decorated x{len(srefs)-n_bare}) MATCH")
    print("MODELS214-VERDICT plainly: all Models install refs resolve textually; device-emission runtime NOT-EVIDENCED (lane196 note)")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["QcWlan.ndi.NTARM64", "QcWlan.NMODEM.ndi.NTARM64", "[Strings]"] + dem) + "\n").encode()
    assert orig0.decode().count("ndi.NTARM64") == 2, "fixture baseline ndi.NTARM64 x2"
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
    print(f"FUZZ-DONE seed=0xC214 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        models_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane214)"
        print(f"live OK: {VERDICT}; Models refs resolve x2 INFs (sections x40/x56); "
              f"fuzz12 seed0xC214 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
