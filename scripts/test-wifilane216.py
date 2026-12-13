#!/usr/bin/env python3
"""WIFILANE216 harness: AddReg/AddProperty ref resolution both INFs (CI, no edit).

Basis: scripts/test-wifilane215.py imported (lane215) for DEM189 chain. Measured:
qcwlan AddReg/AddProperty refs x17, qcsubsys x15; exact-case missing only
caps.Reg/fwVersion.Reg vs [caps.reg]/[fwVersion.reg] (INF names case-insensitive);
CI resolution complete x2. Scratch ONLY tmp/phase-wifilane216/.
Fuzz Random(0xC216); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane216"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane215 = _load("test_wifilane215", "test-wifilane215.py")
lane10 = lane215.lane10
uruns, mut_region, classifier_sanity, aruns = lane215.uruns, lane215.mut_region, lane215.classifier_sanity, lane215.aruns
DEM189, DEM_OFF = lane215.DEM189, lane215.DEM_OFF
VERDICT = "WIFILANE216-ADDREG216-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC216, 12, 2.0, 45.0
EXPECT_REFS = {"qcwlan7150.inf": 17, "qcsubsys7150.inf": 15}
INF_RELS = {
 "qcwlan7150.inf": "vendor/drivers/Drivers/WLAN/qcwlan7150.inf",
 "qcsubsys7150.inf": "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def inf_lines(rel):
    raw = (ROOT / rel).read_bytes()
    return (raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()).splitlines()

def baseline_cheap(expect_count):
    qw = ROOT / lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def refs_pass():
    for name, rel in INF_RELS.items():
        ls = inf_lines(rel)
        secs = {l.strip()[1:-1] for l in ls if l.strip().startswith("[")}
        secs_ci = {x.lower() for x in secs}
        refs = set()
        for l in ls:
            m = re.search(r"(?:AddReg|AddProperty)\s*=\s*(.+)", l)
            if m:
                for tok in m.group(1).split(","):
                    tok = tok.split(";")[0].strip()
                    if tok: refs.add(tok)
        assert len(refs) == EXPECT_REFS[name], f"{name} AddReg/AddProperty refs x{EXPECT_REFS[name]} exact (got x{len(refs)})"
        missing = sorted(r for r in refs if r.lower() not in secs_ci)
        assert missing == [], f"{name} CI-unresolved refs x{len(missing)} (got {missing})"
        case_only = sorted(r for r in refs if r not in secs)
        print(f"ADDREG216 {name} refs x{len(refs)} CI-resolve complete; case-only refs={case_only} MATCH")
    print("ADDREG216-VERDICT plainly: INF section lookup is case-insensitive; no missing reg sections; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["AddReg = caps.Reg", "AddReg = fwVersion.Reg", "[caps.reg]", "[fwVersion.reg]"] + dem) + "\n").encode()
    assert orig0.decode().lower().count("caps.reg") == 2, "fixture baseline caps.reg CI x2 (ref+section)"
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
    print(f"FUZZ-DONE seed=0xC216 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        refs_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane216)"
        print(f"live OK: {VERDICT}; AddReg refs resolve CI x2 INFs (x17/x15); "
              f"fuzz12 seed0xC216 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
