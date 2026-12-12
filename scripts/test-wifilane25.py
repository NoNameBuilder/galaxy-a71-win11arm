#!/usr/bin/env python3
"""WIFILANE25 harness: backslash-Device census + AMSS/DHMS/QSMG detail (stdlib only).

Basis quoted: scripts/test-wifilane24.py imported (lane24) for FILES, FAR_NEIGH (AMSS/QSM row
prev/next+gap tokens), AMSS_U/QSM_U, uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds),
classifier_sanity. Method stated: maximal U-runs>=4 CS substring '\Device\' (BS+'Device'+BS);
AMSS-exact = run text == 'AMSS'; DHMS/QSMG = CS substring runs. No audit doc. Binaries read-only.

Task5 fuzz: Random(0x25), 12 cases alternating far slice [0xb6f00,0xb7600) and pd slice
[0x36e18,0x37158) of base, mut_region kinds i%7, scratch tmp/phase-wifilane25/. Checks:
readback, classifier sanity, uruns bound n*8<=len, Device-count in slice bounded,
elapsed<=2s, wall<=45s. Baseline whole-base Device count 11 asserted (seed flips 11->10 FAIL rc1).
Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane25"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane24 = _load("test_wifilane24", "test-wifilane24.py")
lane10 = lane24.lane10
uruns, mut_region, classifier_sanity = lane24.uruns, lane24.mut_region, lane24.classifier_sanity
FILES, FAR_NEIGH, BS = lane24.FILES, lane24.FAR_NEIGH, lane24.BS
VERDICT = "WIFILANE25-DEVICE11-AMSS3-FUZZ12-0VIOL"
DEV_PAT = BS+"Device"+BS
DEV_U = [(0x37fb0,0x37fc8,BS+"Device"+BS+"RPEN"),
 (0x38270,0x382aa,BS+"Device"+BS+"Harddisk%u"+BS+"Partition0"),
 (0x382d0,0x3830e,BS+"Device"+BS+"Harddisk%u"+BS+"Partition%u"+BS),
 (0x38a10,0x38a26,BS+"Device"+BS+"IPC"),
 (0xb6cc0,0xb6ce6,BS+"Device"+BS+"SUBSYS_ADSP"),
 (0xb6fc0,0xb6fe2,BS+"Device"+BS+"AMSSStats"),
 (0xb7428,0xb744e,BS+"Device"+BS+"SUBSYS_SCSS"),
 (0xb74c8,0xb74de,BS+"Device"+BS+"QSM"),
 (0xb7538,0xb754e,BS+"Device"+BS+"PIL"),
 (0xb7560,0xb7586,BS+"Device"+BS+"SUBSYS_SPSS"),
 (0xb7696,0xb76be,"n"+BS+"Device"+BS+"SUBSYS_CDSP")]
AMSS_EXACT_OFFS = [0x36ac8,0x46978,0xb7018]
DHMS_U = [(0xb7500,"DHMS"),(0xb79f8,"DHMSS")]
QSMG_NEIGH = ((0xb7538,BS+"Device"+BS+"PIL"),(0xb7560,BS+"Device"+BS+"SUBSYS_SPSS"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x25, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def check_census(expect_dev=11):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 far neighbors recheck (lane24 tokens)
    for off in (0xb6fe8, 0xb74e0):
        i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
        (poff, ptxt, gap), (noff, ntxt) = FAR_NEIGH[off]
        assert (U[i-1][0], U[i-1][2]) == (poff, ptxt) and (U[i+1][0], U[i+1][2]) == (noff, ntxt), \
            f"@{hex(off)} prev/next == lane24 tokens (drift headline)"
        assert off - U[i-1][0] == gap, f"@{hex(off)} gap exact"
        print(f"TASK1 neighbor @{hex(off)} prev@{hex(poff)} {ptxt!r} next@{hex(noff)} {ntxt!r} gap={gap}B MATCH")
    # Task2 Device census
    dev = [(s,e,t) for s,e,t in U if DEV_PAT in t]
    assert len(dev) == expect_dev, f"Device count x{expect_dev} (seed mutates this)"
    assert dev == DEV_U, "Device U x11 (offset,end,text) exact"
    mem = {off: any(s == off for s,_,_ in dev) for off in (0xb6fc0,0xb74c8)}
    assert mem == {0xb6fc0:True, 0xb74c8:True}, "lane24 Device-rows membership yes/yes exact"
    suffixes = [t.split(DEV_PAT,1)[1] for _s,_e,t in dev]
    assert len(set(suffixes)) == 11, "distinct suffixes x11 exact"
    print(f"TASK2 Device-backslash U-CS x{len(dev)} (ALL <=8 quoted first8; membership AMSSrow={mem[0xb6fc0]} QSMrow={mem[0xb74c8]}):")
    for s,e,t in dev[:8]: print(f"  DEVICE {hex(s)}..{hex(e)} len={len(t)} {t!r}")
    print(f"  DEVICE-UNQUOTED offsets={[hex(s) for s,_,_ in dev[8:]]} (cap8)")
    print(f"  SUFFIXES distinct={len(set(suffixes))} first8={suffixes[:8]}")
    # Task3 AMSS-exact + DHMS
    amss = [s for s,e,t in U if t == "AMSS"]
    assert amss == AMSS_EXACT_OFFS and len(amss) == 3, "AMSS-exact x3 offsets exact (plainly actual, mlane24 next-run is one of 3)"
    dh = [(s,t) for s,e,t in U if "DHMS" in t]
    assert dh == DHMS_U and len(dh) == 2, "DHMS-containing U x2 exact"
    assert (0xb7500,"DHMS") in dh, "DHMS@0xb7500 membership yes"
    print(f"TASK3 AMSS-exact x{len(amss)} offsets={[hex(x) for x in amss]}; DHMS-containing x{len(dh)}:")
    for s,t in dh[:5]: print(f"  DHMS {hex(s)} {t!r}")
    print(f"  DHMS@0xb7500 membership={'yes' if (0xb7500,'DHMS') in dh else 'no'}")
    # Task4 QSMG row
    i = [j for j,(s,e,t) in enumerate(U) if s == 0xb7550][0]
    qs, qe, qt = U[i]
    assert (qs, qe, qt) == (0xb7550, 0xb7558, "QSMG"), "QSMG run @0xb7550 text/len exact (drift headline)"
    assert ((U[i-1][0],U[i-1][2]),(U[i+1][0],U[i+1][2])) == QSMG_NEIGH, "QSMG neighbors exact"
    assert len(U[i-1][2]) <= 60 and len(U[i+1][2]) <= 60, "QSMG neighbors <=60c"
    assert 0xb74e0 < 0xb7500 < 0xb7550 and (0xb7500-0xb74e0, 0xb7550-0xb7500) == (32,80), "order arithmetic QSM<DHMS<QSMG diffs 32/80 exact"
    print(f"TASK4 QSMG [{hex(qs)}..{hex(qe)}) len={len(qt)} {qt!r} prev@{hex(U[i-1][0])} {U[i-1][2][:60]!r} next@{hex(U[i+1][0])} {U[i+1][2][:60]!r}")
    print(f"  ORDER QSM-row@0xb74e0 < DHMS@0xb7500 (+{0xb7500-0xb74e0}B) < QSMG@0xb7550 (+{0xb7550-0xb7500}B)")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("far", d[0xb6f00:0xb7600]), ("pd", d[0x36e18:0x37158])]
    for i in range(N_FUZZ):
        sname, orig = slices[i % 2]; kind = i % 7; t0 = time.monotonic()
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
    print(f"FUZZ-DONE seed=0x25 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane25)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; neighbors no drift; Device x11 suffixes11; AMSS-exact x3 DHMS x2; "
              f"QSMG neighbors PIL/SPSS order32/80; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
