#!/usr/bin/env python3
"""WIFILANE28 harness: IPC/RPEN rows + region [0x37fb0,0x38a10] census (stdlib only).

Basis quoted: scripts/test-wifilane27.py imported (lane27) for FILES, HARD_ROWS, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
region census = uruns runs with start in [0x37fb0,0x38a10] inclusive; IPC-exact = text=='IPC';
IPC-containing = CS substring. Neighbors = adjacent uruns file-order. No audit doc.

Task6 fuzz: Random(0x28), 12 cases on base slice [0x37f00,0x38b00), mut_region kinds i%7,
scratch tmp/phase-wifilane28/. Checks: readback, classifier sanity, uruns bound n*8<=len,
region-start count bounded, elapsed<=2s, wall<=45s. Baseline region count 5 asserted
(seed flips 5->6 FAIL rc1). Scratch removed all modes; normal asserts absent.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane28"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane27 = _load("test_wifilane27", "test-wifilane27.py")
lane10 = lane27.lane10
uruns, mut_region, classifier_sanity = lane27.uruns, lane27.mut_region, lane27.classifier_sanity
FILES, BS, HARD_ROWS = lane27.FILES, lane27.BS, lane27.HARD_ROWS
VERDICT = "WIFILANE28-IPC1-RPEN-REGION5-FUZZ12-0VIOL"
IPC_TEXT = BS+"Device"+BS+"IPC"; RPEN_TEXT = BS+"Device"+BS+"RPEN"
REGION = [(0x37fb0,0x37fc8,RPEN_TEXT),(0x38270,0x382aa,HARD_ROWS[0][2]),
 (0x382b0,0x382c8,"INVALID PATH"),(0x382d0,0x3830e,HARD_ROWS[1][2]),(0x38a10,0x38a26,IPC_TEXT)]
IPC_NEIGH = ((0x382d0,HARD_ROWS[1][2]),(0x41b00,"KmdfLibrary"))
RPEN_NEIGH = ((0x37618,"local"),(0x38270,HARD_ROWS[0][2]))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x28, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    return (U[i-1][0], U[i-1][2]), U[i], (U[i+1][0], U[i+1][2])

def check_census(expect_region=5):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 Harddisk+INVALID recheck
    hard = [(s,e,t) for s,e,t in U if "Harddisk" in t]
    inv = [(s,e,t) for s,e,t in U if "INVALID PATH" in t]
    assert hard == HARD_ROWS and inv == [(0x382b0,0x382c8,"INVALID PATH")], "Harddisk x2 + INVALID x1 exact (drift headline)"
    print(f"TASK1 Harddisk x{len(hard)} INVALID x{len(inv)} offsets hard={[hex(s) for s,_,_ in hard]} invalid=@0x382b0 MATCH")
    # Task2 IPC row
    ip, ic, inx = neigh(U, 0x38a10)
    assert (ic[0],ic[1],ic[2]) == (0x38a10,0x38a26,IPC_TEXT) and len(ic[2]) == 11, "IPC row text/len11 exact (drift headline)"
    assert (ip, inx) == IPC_NEIGH, "IPC prev/next exact"
    assert len(ip[1]) <= 60 and len(inx[1]) <= 60, "IPC neighbors <=60c"
    gap_ipc = 0x38a10 - 0x382b0
    assert gap_ipc == 0x760 == 1888, "gap IPCstart-INVALIDstart 0x760(1888B) exact"
    print(f"TASK2 IPC {ic[2]!r} len11 prev@{hex(ip[0])} {ip[1][:60]!r} next@{hex(inx[0])} {inx[1][:60]!r} gapIPC-INVALID={hex(gap_ipc)}({gap_ipc}B)")
    # Task3 RPEN row
    rp, rc, rn = neigh(U, 0x37fb0)
    assert (rc[0],rc[1],rc[2]) == (0x37fb0,0x37fc8,RPEN_TEXT) and len(rc[2]) == 12, "RPEN row text/len12 exact"
    assert (rp, rn) == RPEN_NEIGH, "RPEN prev/next exact"
    assert len(rp[1]) <= 60 and len(rn[1]) <= 60, "RPEN neighbors <=60c"
    hp, _, _ = neigh(U, 0x38270)
    assert hp == (0x37fb0, RPEN_TEXT), "Harddisk0-prev==RPEN yes exact"
    gap_rpen = 0x38270 - 0x37fb0
    assert gap_rpen == 0x2c0 == 704, "gap Harddisk0-RPEN 0x2c0(704B) exact"
    print(f"TASK3 RPEN {rc[2]!r} len12 prev@{hex(rp[0])} {rp[1][:60]!r} next@{hex(rn[0])} {rn[1][:60]!r} "
          f"Harddisk0-prev==RPEN={'yes' if hp==(0x37fb0,RPEN_TEXT) else 'no'} gap={hex(gap_rpen)}({gap_rpen}B)")
    # Task4 region census
    reg = [(s,e,t) for s,e,t in U if 0x37fb0 <= s <= 0x38a10]
    assert len(reg) == expect_region, f"region count x{expect_region} (seed mutates this)"
    assert reg == REGION and len(reg) <= 12, "region start-in x5 exact <=12"
    print(f"TASK4 region start-in [0x37fb0,0x38a10] x{len(reg)} offsets={[hex(s) for s,_,_ in reg]}:")
    for s,e,t in reg: print(f"  REGION {hex(s)}..{hex(e)} len={len(t)} {t!r}")
    # Task5 IPC census
    exact = [(s,t) for s,e,t in U if t == "IPC"]
    cont = [(s,t) for s,e,t in U if "IPC" in t]
    assert exact == [], "IPC-exact x0 exact (plainly actual; candidate expectation false)"
    assert cont == [(0x38a10, IPC_TEXT)] and len(cont) == 1, "IPC-containing x1 exact"
    print(f"TASK5 IPC-exact x{len(exact)}; IPC-containing x{len(cont)} (<=5 quoted):")
    for s,t in cont[:5]: print(f"  IPC-CONT {hex(s)} {t!r}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    orig = datas["base"][0x37f00:0x38b00]
    for i in range(N_FUZZ):
        kind = i % 7; t0 = time.monotonic()
        try:
            mutated = mut_region(orig, rng, kind)
            path = TMP / f"fuzz-case-{i:02d}.bin"; path.write_bytes(mutated)
            data = path.read_bytes()
            assert data == mutated, "scratch readback == mutated copy"
            classifier_sanity(data)
            U = uruns(data)
            assert len(U)*8 <= len(data), "uruns count bounded n*8<=len"
            nr = sum(1 for s,_e,_enc,_t in U if 0x37fb0-0x37f00 <= s <= 0x38a10-0x37f00)
            assert 0 <= nr <= len(U), "region slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} region={nr} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}: AssertionError: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}: {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x28 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated region count 5->6\n")
            check_census(expect_region=6)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane28)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Hardx2/INVx1 no drift; IPC next=KmdfLibrary gap1888; RPEN prev=local gap704; "
              f"region5; IPCexact0/cont1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
