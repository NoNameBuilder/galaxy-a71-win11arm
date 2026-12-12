#!/usr/bin/env python3
"""WIFILANE26 harness: Device rows3-11 + AMSS-exact x3 detail (stdlib only).

Basis quoted: scripts/test-wifilane25.py imported (lane25) for FILES (rel/size/sha), DEV_U
(full x11 tokens), AMSS_EXACT_OFFS, uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds),
classifier_sanity, DEV_PAT (BS+'Device'+BS). Method stated: Device rows = uruns containing
DEV_PAT CS; suffix = text after first DEV_PAT; placeholders regex %[0-9]*[a-zA-Z%]+ (lane12).
Neighbors = adjacent uruns file-order. No audit doc. Binaries read-only.

Task5 fuzz: Random(0x26), 12 cases cycling slices [0x37f00,0x38400), AMSS@0x36ac8+-256,
AMSS@0x46978+-256 of base, mut_region kinds i%7, scratch tmp/phase-wifilane26/. Checks:
readback, classifier sanity, uruns bound n*8<=len, Device-count bounded, elapsed<=2s,
wall<=45s. Baseline whole-base Device count 11 asserted (seed flips 11->10 FAIL rc1).
Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane26"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane25 = _load("test_wifilane25", "test-wifilane25.py")
lane10 = lane25.lane10
uruns, mut_region, classifier_sanity = lane25.uruns, lane25.mut_region, lane25.classifier_sanity
FILES, DEV_U, AMSS_EXACT_OFFS, DEV_PAT = lane25.FILES, lane25.DEV_U, lane25.AMSS_EXACT_OFFS, lane25.DEV_PAT
BS = lane25.BS
VERDICT = "WIFILANE26-DEVICE11-AMSS3-FUZZ12-0VIOL"
HARD_NEIGH = ((0x37fb0, BS+"Device"+BS+"RPEN"), (0x382b0, "INVALID PATH"))
AMSS_NEIGH = {0x36ac8: ((0x36aa8, "ModemLoadDelay"), (0x36ad8, "SHUT")),
              0x46978: ((0x42486, "V_#Wa"), (0x46988, "AMSS_MPTM")),
              0xb7018: ((0xb6fe8, BS+"DosDevices"+BS+"AMSSStats"), (0xb7028, "Resources"))}
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x26, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_dev=11):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    dev = [(s,e,t) for s,e,t in U if DEV_PAT in t]
    assert len(dev) == expect_dev, f"Device count x{expect_dev} (seed mutates this)"
    assert len(dev) == 11 and dev == DEV_U, "Device x11 == lane25 tokens (drift headline)"
    print("TASK1 Device rows3-11 verbatim (offset len text):")
    for n,(s,e,t) in enumerate(dev,1):
        if n >= 3: print(f"  DEVROW{n} {hex(s)}..{hex(e)} len={len(t)} {t!r}")
    # Task2 Harddisk row
    ht = [t for s,e,t in dev if s == 0x38270][0]
    assert ht == BS+"Device"+BS+"Harddisk%u"+BS+"Partition0", "Harddisk @0x38270 text exact (drift headline)"
    ph = re.findall(r"%[0-9]*[a-zA-Z%]+", ht)
    assert ph == ["%u"], "Harddisk placeholders ['%u'] exact (lane12 regex)"
    hp, hc, hn = neigh(U, 0x38270)
    assert (hp, hn) == HARD_NEIGH, "Harddisk prev/next neighbors exact"
    assert len(hp[1]) <= 60 and len(hn[1]) <= 60, "Harddisk neighbors <=60c"
    print(f"TASK2 Harddisk {ht!r} placeholders={ph} prev@{hex(hp[0])} {hp[1][:60]!r} next@{hex(hn[0])} {hn[1][:60]!r}")
    # Task3 suffixes
    suffixes = [t.split(DEV_PAT,1)[1] for s,e,t in dev]
    assert len(suffixes) == 11 and len(set(suffixes)) == 11, "suffixes x11 distinct exact"
    n_pct = sum("%" in x for x in suffixes)
    assert n_pct == 2, "suffixes containing % x2 exact"
    longest = max(suffixes, key=len)
    assert longest == "Harddisk%u"+BS+"Partition%u"+BS and len(longest) == 23, "longest suffix exact len23"
    print(f"TASK3 suffixes offset-order x11 pct-count={n_pct} longest={longest!r} len={len(longest)}:")
    for (s,e,t), suf in zip(dev, suffixes): print(f"  SUFFIX @{hex(s)} {suf!r}")
    # Task4 AMSS-exact x3 + neighbors
    amss = [(s,e,t) for s,e,t in U if t == "AMSS"]
    assert [(s) for s,e,t in amss] == AMSS_EXACT_OFFS and len(amss) == 3, "AMSS-exact x3 offsets exact"
    print("TASK4 AMSS-exact rows verbatim:")
    for s,e,t in amss: print(f"  AMSS {hex(s)}..{hex(e)} len={len(t)} {t!r}")
    for off in AMSS_EXACT_OFFS:
        p, c, n = neigh(U, off)
        assert (p, n) == AMSS_NEIGH[off], f"AMSS @{hex(off)} neighbors exact"
        print(f"  AMSS-NEIGH @{hex(off)} prev@{hex(p[0])} {p[1][:60]!r} next@{hex(n[0])} {n[1][:60]!r}")
    _, _, n36 = neigh(U, 0x36ac8)
    assert len(n36[1]) <= 60, "@0x36ac8 next <=60c"
    p46, _, n46 = neigh(U, 0x46978)
    assert len(p46[1]) <= 40 and len(n46[1]) <= 40, "@0x46978 neighbors <=40c ea (2 texts logged)"
    print(f"  AMSS@36ac8-next={n36[1]!r}; AMSS@46978 neighbors prev={p46[1]!r} next={n46[1]!r} (x2)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("dev", d[0x37f00:0x38400]), ("amss36", d[0x36ac8-256:0x36ac8+256]), ("amss46", d[0x46978-256:0x46978+256])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 3]; kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            nd = sum(1 for _s,_e,_enc,t in U if DEV_PAT in t)
            assert 0 <= nd <= len(U), "Device slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} device={nd} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x26 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated Device count 11->10\n")
            check_census(expect_dev=10)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane26)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Device11 no drift rows3-11 logged; Harddisk ph=['%u'] neigh RPEN/INVALID-PATH; "
              f"suffix pct2 longest23; AMSSx3 neigh36 SHUT neigh46 AMSS_MPTM; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
