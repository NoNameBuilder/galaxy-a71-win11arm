#!/usr/bin/env python3
"""WIFILANE211 harness: INF Strings-section completeness census (both WiFi INFs, no edit).

Basis: scripts/test-wifilane210.py imported (lane210) for DEM189 chain. Method: parse
[Strings] defs vs %NAME% uses in qcwlan7150.inf + qcsubsys7150.inf. Measured:
qcwlan defs x17 used x16, qcsubsys defs x28 used x26. Undefined uses are DIRIDs
(%13%/%SystemRoot%) + SERVICE_* constants (include-provided NOT-EVIDENCED host-side).
Orphans pinned exact (qcwlan x6 param-desc leftovers, qcsubsys x3). Orphan removal
unproven -> NO edit. Scratch ONLY tmp/phase-wifilane211/. Fuzz Random(0xC211); seed 11 FAIL.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane211"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane210 = _load("test_wifilane210", "test-wifilane210.py")
lane10 = lane210.lane10
uruns, mut_region, classifier_sanity, aruns = lane210.uruns, lane210.mut_region, lane210.classifier_sanity, lane210.aruns
DEM189, DEM_OFF = lane210.DEM189, lane210.DEM_OFF
VERDICT = "WIFILANE211-STRINGS211-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC211, 12, 2.0, 45.0
EXPECT = {
 "qcwlan7150.inf": {"defs": 17, "used": 16,
   "undef": ["13", "SERVICE_DEMAND_START", "SERVICE_ERROR_NORMAL", "SERVICE_KERNEL_DRIVER", "SystemRoot"],
   "orphan": ["WirelessMode", "adhocchannel", "roamRssiA", "rssiThrHighMin", "rssiThrHighNormal", "scanTime"]},
 "qcsubsys7150.inf": {"defs": 28, "used": 26, "undef": ["13"], "orphan": ["FASTRPC", "REG_QWORD", "TFTP"]},
}
INF_RELS = {
 "qcwlan7150.inf": "vendor/drivers/Drivers/WLAN/qcwlan7150.inf",
 "qcsubsys7150.inf": "vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def strings_pass():
    for name, rel in INF_RELS.items():
        raw = (ROOT / rel).read_bytes()
        txt = raw[2:].decode("utf-16le") if raw[:2] == b"\xff\xfe" else raw.decode()
        lines = txt.splitlines()
        si = [i for i, l in enumerate(lines) if l.strip() == "[Strings]"]
        assert len(si) == 1, f"{name} [Strings] x1"
        defs = {}
        for i in range(si[0]+1, len(lines)):
            m = re.match(r"\s*([A-Za-z0-9_.]+)\s*=", lines[i])
            if m: defs[m.group(1)] = i+1
        used = {}
        for i, l in enumerate(lines):
            for m in re.finditer(r"%([A-Za-z0-9_.]+)%", l):
                used.setdefault(m.group(1), []).append(i+1)
        exp = EXPECT[name]
        assert len(defs) == exp["defs"], f"{name} defs x{exp['defs']} exact (got x{len(defs)})"
        assert len(used) == exp["used"], f"{name} used x{exp['used']} exact (got x{len(used)})"
        assert sorted(set(used) - set(defs)) == exp["undef"], f"{name} undefined set exact"
        assert sorted(set(defs) - set(used)) == exp["orphan"], f"{name} orphan set exact"
        print(f"STRINGS211 {name} defs x{len(defs)} used x{len(used)} undef={exp['undef']} orphan={exp['orphan']} MATCH")
    print("STRINGS211-VERDICT plainly: undefined = DIRIDs + include-provided SERVICE_* (host NOT-EVIDENCED, standard INF pattern); orphans inert leftovers; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    names = EXPECT["qcwlan7150.inf"]["orphan"] + EXPECT["qcsubsys7150.inf"]["orphan"]
    orig0 = ("\n".join(["%" + n + "%" for n in names] + dem) + "\n").encode()
    assert orig0.decode().count("%WirelessMode%") == 1, "fixture baseline orphan name x1"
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
    print(f"FUZZ-DONE seed=0xC211 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        strings_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane211)"
        print(f"live OK: {VERDICT}; Strings census x2 INFs pinned (undef DIRID/SERVICE-*, orphans x9 inert, no edit); "
              f"fuzz12 seed0xC211 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
