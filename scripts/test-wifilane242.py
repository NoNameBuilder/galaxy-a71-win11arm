#!/usr/bin/env python3
"""WIFILANE242 harness: MemoryMapLib WLAN-fw reservation diff (read-only, proposal).

Basis: scripts/test-wifilane241.py imported (lane241) for DEM189 chain. Parsed
AddMem entries: a71Pkg x23, suryaPkg x20, a52sxqPkg x38. Containment: a71 fw_mem
0x9A700000+0x180000 (merged9/DTS lane197) lies inside 'DXE Heap' [0x97700000+
0x4500000) Conv SYS_MEM, NOT a named Reserv entry; surya fw 0x97500000 inside
'PIL_REGION' [0x8AB00000+0xDA00000) Reserv; a52sxq has explicit 'WLAN FW'
[0x80C00000+0xC00000) Reserv == its DSDT MMIO (lane241). Discrepancy is
boot/stability-owner domain: proposal only, uefi tree untouched, no compiling.
Scratch ONLY tmp/phase-wifilane242/. Fuzz Random(0xC242); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane242"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane241 = _load("test_wifilane241", "test-wifilane241.py")
lane10 = lane241.lane10
uruns, mut_region, classifier_sanity, aruns = lane241.uruns, lane241.mut_region, lane241.classifier_sanity, lane241.aruns
DEM189, DEM_OFF = lane241.DEM189, lane241.DEM_OFF
VERDICT = "WIFILANE242-MEMMAP242-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC242, 12, 2.0, 45.0
UEFI = pathlib.Path("/home/signalss/a71/uefi/Platforms")
ENT = re.compile(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*AddMem')
def entries(rel):
    t = (UEFI / rel).read_text(errors="ignore")
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16)) for m in ENT.finditer(t)]
def find(ents, name):
    hits = [e for e in ents if e[0] == name]
    assert len(hits) == 1, f"entry {name} x1 (got x{len(hits)})"
    return hits[0]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane241.lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane241.lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane241.lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def memmap_pass():
    a71 = entries("Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
    sur = entries("Xiaomi/suryaPkg/Library/MemoryMapLib/MemoryMapLib.c")
    a52 = entries("Samsung/a52sxqPkg/Library/MemoryMapLib/MemoryMapLib.c")
    assert (len(a71), len(sur), len(a52)) == (23, 20, 38), f"entry counts x23/x20/x38 exact (got x{len(a71)}/x{len(sur)}/x{len(a52)})"
    assert not any("wlan" in n.lower() for n, _, _ in a71) and not any("wlan" in n.lower() for n, _, _ in sur), "a71/surya no WLAN-named entry"
    _, hb, hs = find(a71, "DXE Heap")
    assert (hb, hs) == (0x97700000, 0x04500000) and hb <= 0x9A700000 < hb + hs, "a71 fw_mem 0x9A700000 inside DXE Heap"
    _, pb, ps = find(a71, "PIL Reserved")
    assert (pb, ps) == (0x8AB00000, 0x0CB00000) and pb + ps == 0x97600000 <= 0x9A700000, "a71 PIL Reserved ends 0x97600000 below fw_mem"
    _, sb, ss = find(sur, "PIL_REGION")
    assert (sb, ss) == (0x8AB00000, 0x0DA00000) and sb <= 0x97500000 < sb + ss, "surya fw 0x97500000 inside PIL_REGION"
    _, wb, ws = find(a52, "WLAN FW")
    assert (wb, ws) == (0x80C00000, 0x00C00000), "a52sxq WLAN FW entry exact == DSDT MMIO (lane241)"
    print("MEMMAP242 counts x23/x20/x38; a71 fw in DXE-Heap-Conv, surya fw in PIL-Reserv, a52sxq explicit WLAN-FW MATCH")
    print("MEMMAP242-PROPOSAL-FOR-BOOT/STABILITY-OWNER: carve a71 fw_mem 0x9A700000+0x180000 as named Reserv (a52sxq pattern) or document DT-owned reserved-ok; NOT applied here")
    print("MEMMAP242-VERDICT plainly: reservation-shape discrepancy proven textually; fix belongs to boot owner; NO uefi edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['{"WLAN FW"', '{"DXE Heap"', '{"PIL_REGION"', "0x9A700000", "0x97500000"] + dem) + "\n").encode()
    assert orig0.decode().count("WLAN FW") == 1, "fixture baseline WLAN FW x1"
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
    print(f"FUZZ-DONE seed=0xC242 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        memmap_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane242)"
        print(f"live OK: {VERDICT}; MemoryMapLib fw reservation diff pinned (proposal to boot owner, no uefi edit); "
              f"fuzz12 seed0xC242 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
