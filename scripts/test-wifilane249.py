#!/usr/bin/env python3
"""WIFILANE249 harness: fw_mem MemoryMapLib carve dry-run in scratch (no landing).

Basis: scripts/test-wifilane248.py imported (lane248); baseline via
lane248.lane247.lane246.lane245.lane244.lane243 baseline_cheap verbatim. Dry-run:
copy a71 MemoryMapLib.c text to scratch, split 'DXE Heap' [0x97700000+0x4500000)
into heap-low +0x300000 / 'WLAN FW' Reserv carve [0x9A700000+0x180000) / heap-high
[0x9A880000+0x01380000). Assert entries x23->x25, sizes sum preserved, zero overlaps,
uefi source sha unchanged. Scratch deleted in finally; boot owner lands (or not).
Fuzz Random(0xC249); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane249"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane248 = _load("test_wifilane248", "test-wifilane248.py")
lane10 = lane248.lane10
mut_region, classifier_sanity = lane248.mut_region, lane248.classifier_sanity
baseline_cheap = lane248.lane247.lane246.lane245.lane244.lane243.baseline_cheap
VERDICT = "WIFILANE249-CARVE249-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC249, 12, 2.0, 45.0
SRC = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
ENT = re.compile(r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*AddMem')
HEAP_OLD = None  # captured from source line at runtime

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def parse(t):
    return [(m.group(1), int(m.group(2), 16), int(m.group(3), 16)) for m in ENT.finditer(t)]
def no_overlap(ents):
    s = sorted(ents, key=lambda e: e[1])
    return all(s[i][1] + s[i][2] <= s[i + 1][1] for i in range(len(s) - 1))

def carve_pass():
    global HEAP_OLD
    before = sha(SRC)
    text = SRC.read_text(errors="ignore")
    ents0 = parse(text)
    assert len(ents0) == 23, f"source entries x23 exact (got x{len(ents0)})"
    heap = [e for e in ents0 if e[0] == "DXE Heap"]
    assert heap == [("DXE Heap", 0x97700000, 0x04500000)], f"DXE Heap entry exact (got {heap})"
    line = [l for l in text.splitlines() if '"DXE Heap"' in l]
    assert len(line) == 1, "DXE Heap source line x1"
    HEAP_OLD = line[0]
    new_lines = [
        '  {"DXE Heap (below WLAN FW)", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
        '  {"WLAN FW",                0x9A700000, 0x00180000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},',
        '  {"DXE Heap (above WLAN FW)", 0x9A880000, 0x01380000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
    ]
    patched = text.replace(HEAP_OLD, "\n".join(new_lines))
    assert patched != text, "dry-run patch applied in scratch text"
    TMP.mkdir(parents=True, exist_ok=True)
    dst = TMP / "MemoryMapLib.c.dryrun"
    dst.write_text(patched)
    ents1 = parse(dst.read_text(errors="ignore"))
    assert len(ents1) == 25, f"patched entries x25 exact (got x{len(ents1)})"
    assert ("WLAN FW", 0x9A700000, 0x00180000) in ents1, "carve entry exact"
    lo = [e for e in ents1 if e[0].startswith("DXE Heap (below")][0]
    hi = [e for e in ents1 if e[0].startswith("DXE Heap (above")][0]
    assert lo[1] + lo[2] + 0x180000 + hi[2] == 0x97700000 + 0x04500000, "heap+carve span preserved"
    assert lo[2] + 0x180000 + hi[2] == 0x04500000, "size sum preserved (heap shrinks by carve)"
    assert no_overlap(ents1), "patched table zero overlaps (pairwise by base)"
    assert sha(SRC) == before, "uefi source unchanged (dry-run only)"
    print(f"CARVE249 dry-run: DXE Heap split x1->x3, entries x23->x25, span+size preserved, overlaps x0 MATCH")
    print(f"CARVE249 old-line: {HEAP_OLD.strip()}")
    for l in new_lines:
        print(f"CARVE249 new-line: {l.strip()}")
    print("CARVE249-PROPOSAL-FOR-BOOT-OWNER: above 3-line replacement in a71Pkg MemoryMapLib.c; scratch copy deleted, NOT landed here")
    print("CARVE249-VERDICT plainly: carve is arithmetically clean; landing decision (heap split vs DT-owned reserved-ok) is boot owner; NO uefi edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['{"WLAN FW"', '{"DXE Heap"', "0x9A700000", "0x00180000"] + dem) + "\n").encode()
    assert orig0.decode().count("DXE Heap") == 1, "fixture baseline DXE Heap x1"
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
    print(f"FUZZ-DONE seed=0xC249 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        carve_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane249)"
        print(f"live OK: {VERDICT}; fw_mem carve dry-run clean in scratch (proposal only, uefi untouched); "
              f"fuzz12 seed0xC249 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
