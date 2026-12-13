#!/usr/bin/env python3
"""WIFILANE220 harness: dead-param x4 deeper census (fragment/encoding, no edit).

Basis: scripts/test-wifilane219.py imported (lane219) for DEM189 chain. Measured:
candidates D0PCEnable/PreferredSapBand/gAOACSupported/hsEnable exact-name raw-CI
x0 in qcwlan7150.sys both ASCII + UTF-16LE; fragments: aoac A x2 (log strings
'ter AOAC, so start it!' / 'g after AOAC, so do nothing!'), sap A-strings x8
(SAP/P2PGO unrelated), d0pc/hsenable x0. INF contexts: PreferredSapBand
lines189-193, D0PCEnable 224-228, gAOACSupported 232, hsEnable 300.
String absence != runtime proof: NO edit. Scratch ONLY tmp/phase-wifilane220/.
Fuzz Random(0xC220); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane220"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane219 = _load("test_wifilane219", "test-wifilane219.py")
lane10 = lane219.lane10
uruns, mut_region, classifier_sanity, aruns = lane219.uruns, lane219.mut_region, lane219.classifier_sanity, lane219.aruns
DEM189, DEM_OFF = lane219.DEM189, lane219.DEM_OFF
VERDICT = "WIFILANE220-DEAD220-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC220, 12, 2.0, 45.0
CANDS = ["D0PCEnable", "PreferredSapBand", "gAOACSupported", "hsEnable"]
INF_LINES = {  # exact 0-based index -> substring must be in line
 188: "PreferredSapBand", 189: "PreferredSapBand", 192: "PreferredSapBand",
 223: "D0PCEnable", 227: "D0PCEnable", 231: "gAOACSupported", 299: "hsEnable",
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def dead_pass():
    qw = ROOT / lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    sb = qw.read_bytes(); low = sb.lower(); lowu = sb.decode("utf-16le", "ignore").lower()
    for n in CANDS:
        assert low.count(n.lower().encode()) == 0 and lowu.count(n.lower()) == 0, f"{n} exact-name raw-CI x0 both encodings"
    assert low.count(b"aoac") == 2 and lowu.count("aoac") == 0, "fragment aoac A x2 / U x0 exact"
    assert low.count(b"d0pc") == 0 and low.count(b"hsenable") == 0, "fragments d0pc/hsenable x0"
    aoac_strs = [m.group().decode() for m in re.finditer(rb"[\x20-\x7e]{4,40}", sb) if b"aoac" in m.group().lower()]
    assert aoac_strs == ["ter AOAC, so start it!", "g after AOAC, so do nothing!"], f"aoac log strings exact (got {aoac_strs})"
    inf = (ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf").read_bytes()[2:].decode("utf-16le").splitlines()
    for idx, frag in INF_LINES.items():
        assert frag in inf[idx], f"INF line{idx+1} contains {frag} (got {inf[idx][:60]!r})"
    print("DEAD220 x4 exact-name x0 A+U16; aoac-fragment A x2 log-only; INF lines 189/224/232/300 pinned MATCH")
    print("DEAD220-VERDICT plainly: params unreferenced by name in binary strings; runtime read NOT-EVIDENCED (hash/other-path possible); NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(CANDS + dem) + "\n").encode()
    assert orig0.decode().count("D0PCEnable") == 1, "fixture baseline D0PCEnable x1"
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
    print(f"FUZZ-DONE seed=0xC220 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        dead_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane220)"
        print(f"live OK: {VERDICT}; dead-param deeper census pinned (x0 A+U16, aoac-log x2 only, no edit); "
              f"fuzz12 seed0xC220 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
