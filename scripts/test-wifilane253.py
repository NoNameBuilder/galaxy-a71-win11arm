#!/usr/bin/env python3
"""WIFILANE253 harness: lane249 carve re-proof against current uefi MemoryMapLib.

Basis: scripts/test-wifilane252.py imported (lane252); baseline via
lane252.baseline_cheap verbatim. Recomputes fresh: source sha256 pinned this run,
entries x23, DXE Heap [0x97700000+0x4500000) still contains fw_mem 0x9A700000,
3-line split (heap-low 0x03000000 / carve 0x180000 / heap-high 0x01380000) yields
x25, zero overlaps, size preserved. Dry-run in scratch; uefi untouched.
Scratch ONLY tmp/phase-wifilane253/. Fuzz Random(0xC253); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane253"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane252 = _load("test_wifilane252", "test-wifilane252.py")
lane10 = lane252.lane10
mut_region, classifier_sanity = lane252.mut_region, lane252.classifier_sanity
baseline_cheap = lane252.baseline_cheap
VERDICT = "WIFILANE253-CARVE253-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC253, 12, 2.0, 45.0
SRC = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
ENT = re.compile(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*AddMem')

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def parse(t):
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16)) for m in ENT.finditer(t)]
def no_overlap(ents):
    s = sorted(ents, key=lambda e: e[1])
    return all(s[i][1] + s[i][2] <= s[i + 1][1] for i in range(len(s) - 1))

def carve253_pass():
    src_sha = sha(SRC)
    text = SRC.read_text(errors="ignore")
    ents0 = parse(text)
    assert len(ents0) == 23, f"source entries x23 exact (got x{len(ents0)})"
    heap = [e for e in ents0 if e[0] == "DXE Heap"]
    assert heap == [("DXE Heap", 0x97700000, 0x04500000)], "DXE Heap entry exact"
    assert 0x97700000 <= 0x9A700000 < 0x97700000 + 0x04500000, "fw_mem still inside DXE Heap"
    assert not any(n == "WLAN FW" for n, _, _ in ents0), "no WLAN FW entry yet (carve not landed)"
    old = [l for l in text.splitlines() if '"DXE Heap"' in l]
    assert len(old) == 1, "DXE Heap line x1"
    new = [
        '  {"DXE Heap (below WLAN FW)", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
        '  {"WLAN FW",                0x9A700000, 0x00180000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},',
        '  {"DXE Heap (above WLAN FW)", 0x9A880000, 0x01380000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    ]
    TMP.mkdir(parents=True, exist_ok=True)
    dst = TMP / "MemoryMapLib.c.dryrun2"
    dst.write_text(text.replace(old[0], "\n".join(new)))
    ents1 = parse(dst.read_text(errors="ignore"))
    assert len(ents1) == 25 and ("WLAN FW", 0x9A700000, 0x180000) in ents1, "patched x25 + carve exact"
    assert 0x03000000 + 0x180000 + 0x01380000 == 0x04500000, "size sum preserved"
    assert no_overlap(ents1), "patched overlaps x0"
    assert sha(SRC) == src_sha, "uefi source unchanged"
    print(f"CARVE253 source sha256={src_sha[:16]} entries x23->x25 dry-run overlaps x0 size-preserved MATCH")
    print("CARVE253-VERDICT plainly: lane249 carve still applies cleanly to current tree text; NOT landed (boot owner); NO uefi edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['{"WLAN FW"', '{"DXE Heap"', "0x9A700000", "0x04500000"] + dem) + "\n").encode()
    assert orig0.decode().count("0x9A700000") == 1, "fixture baseline fw base x1"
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
    print(f"FUZZ-DONE seed=0xC253 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        carve253_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane253)"
        print(f"live OK: {VERDICT}; carve re-proven vs current MemoryMapLib (dry-run only); "
              f"fuzz12 seed0xC253 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
