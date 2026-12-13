#!/usr/bin/env python3
"""WIFILANE215 harness: CopyFiles <-> SourceDisksFiles <-> loose consistency (no edit).

Basis: scripts/test-wifilane214.py imported (lane214) for DEM189 chain. Measured:
qcwlan SourceDisksFiles x4 {wlanmdsp.mbn,data.msc,bdwlan.bin,qcwlan7150.sys} +
.ARM64 x1 {qcwlan7150.sys}; CopyFiles union (QcWlan.CopyFiles/WlanFWFiles/
bdwlanFiles lines141-151) == that set CI; all x4 loose-present CI (WLANMDSP.MBN/
Data.msc case differs). qcsubsys SourceDisksFiles x2 {both .sys} loose present.
Scratch ONLY tmp/phase-wifilane215/. Fuzz Random(0xC215); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane215"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane214 = _load("test_wifilane214", "test-wifilane214.py")
lane10 = lane214.lane10
uruns, mut_region, classifier_sanity, aruns = lane214.uruns, lane214.mut_region, lane214.classifier_sanity, lane214.aruns
DEM189, DEM_OFF = lane214.DEM189, lane214.DEM_OFF
VERDICT = "WIFILANE215-COPY215-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC215, 12, 2.0, 45.0
QW_SDF = {"wlanmdsp.mbn", "data.msc", "bdwlan.bin", "qcwlan7150.sys"}
QS_SDF = {"qcsubsys7150.sys", "qcsubsysti7150.sys"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def section_body(lines, name):
    out = []
    on = False
    for l in lines:
        if l.strip() == f"[{name}]": on = True; continue
        if on and l.strip().startswith("["): break
        if on: out.append(l)
    return out

def baseline_cheap(expect_count):
    qw = ROOT / lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def copy_pass():
    q = inf_lines("vendor/drivers/Drivers/WLAN/qcwlan7150.inf")
    sdf = {l.split("=")[0].strip().lower() for l in section_body(q, "SourceDisksFiles") if "=" in l}
    assert sdf == QW_SDF, f"qcwlan SourceDisksFiles x4 exact (got {sorted(sdf)})"
    sdfa = {l.split("=")[0].strip().lower() for l in section_body(q, "SourceDisksFiles.ARM64") if "=" in l}
    assert sdfa == {"qcwlan7150.sys"}, f"qcwlan SourceDisksFiles.ARM64 x1 exact (got {sorted(sdfa)})"
    cp = set()
    for sec in ["QcWlan.CopyFiles", "WlanFWFiles", "bdwlanFiles"]:
        for l in section_body(q, sec):
            t = l.strip()
            if t and not t.startswith(";"):
                cp.add(t.split(",")[0].strip().lower())
    assert cp == QW_SDF, f"qcwlan CopyFiles union == SDF CI exact (cp={sorted(cp)})"
    loose = {p.name.lower() for p in (ROOT / "vendor/drivers/Drivers/WLAN").iterdir() if p.is_file()}
    assert QW_SDF <= loose, "qcwlan SDF files loose-present CI"
    s = inf_lines("vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
    ssdf = {l.split("=")[0].strip().lower() for l in section_body(s, "SourceDisksFiles") if "=" in l}
    assert ssdf == QS_SDF, f"qcsubsys SourceDisksFiles x2 exact (got {sorted(ssdf)})"
    sloose = {p.name.lower() for p in (ROOT / "vendor/drivers/Drivers/Subsystems/CombinedSubsystem").iterdir() if p.is_file()}
    assert QS_SDF <= sloose, "qcsubsys SDF files loose-present"
    print("COPY215 qcwlan SDF x4 + ARM64 x1, CopyFiles-union==SDF CI, loose CI-present; qcsubsys SDF x2 loose MATCH")
    print("COPY215-VERDICT plainly: case variance (wlanmdsp.mbn vs WLANMDSP.MBN) CI-resolved by Windows FS; ARM64-fallback semantics NOT-EVIDENCED (lane201)")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(sorted(QW_SDF | QS_SDF) + dem) + "\n").encode()
    assert orig0.decode().count("qcwlan7150.sys") == 1, "fixture baseline sys x1"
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
    print(f"FUZZ-DONE seed=0xC215 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        copy_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane215)"
        print(f"live OK: {VERDICT}; CopyFiles/SDF/loose consistent x2 INFs; "
              f"fuzz12 seed0xC215 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
