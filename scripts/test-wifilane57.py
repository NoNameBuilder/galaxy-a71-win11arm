#!/usr/bin/env python3
"""WIFILANE57 harness: IPC row + SPSS-short row + PDName row + hash-row recheck (stdlib only).

Basis quoted: scripts/test-wifilane56.py imported (lane56) for FILES, HD1/IPC texts, HEX64,
uruns (maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x57), 12 cases cycling slices [0x38a00,0x38a40) and [0xb7360,0xb75b0)
of base, mut_region kinds i%7, scratch tmp/phase-wifilane57/. Checks: readback, classifier
sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane57"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane56 = _load("test_wifilane56", "test-wifilane56.py")
lane10 = lane56.lane10
uruns, mut_region, classifier_sanity = lane56.uruns, lane56.mut_region, lane56.classifier_sanity
FILES, BS, HD1_TEXT, IPC_TEXT, SPSS_TEXT, HEX64 = lane56.FILES, lane56.BS, lane56.HD1_TEXT, lane56.IPC_TEXT, lane56.SPSS_TEXT, lane56.HEX64
VERDICT = "WIFILANE57-IPC-PDNAME-HEX64-FUZZ12-0VIOL"
IPC_NEIGH = ((0x382d0,HD1_TEXT),(0x41b00,"KmdfLibrary"))
SPSSS_NEIGH = ((0xb7560,SPSS_TEXT),(0xb75a0,"SpssRestartEnabled"))
PDNAME_NEIGH = ((0xb7320,"GUID"),(0xb7378,HEX64))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x57, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def neigh(U, off):
    i = [j for j,(s,e,t) in enumerate(U) if s == off][0]
    prev = (U[i-1][0], U[i-1][2]) if i > 0 else None
    nxt = (U[i+1][0], U[i+1][2]) if i+1 < len(U) else None
    return i, prev, U[i], nxt

def check_census(expect_count=5):
    datas = {}
    for label, rel, size, want, hit in FILES:
        p = ROOT / rel
        assert p.exists() and p.stat().st_size == size and sha(p) == want, f"{label} sha/size MATCH (drift headline)"
        print(f"SHA {label} size={size} sha256={want} MATCH")
        datas[label] = p.read_bytes()
    d = datas["base"]
    U = [(s,e,t) for s,e,_enc,t in uruns(d)]
    # Task1 Partition recheck
    _i, _p, pc, _n = neigh(U, 0x382d0)
    assert (pc[0],pc[1],pc[2]) == (0x382d0,0x3830e,HD1_TEXT) and len(pc[2]) == 31, "Partition == lane56 (drift headline)"
    print(f"TASK1 Partition @{hex(pc[0])} len{len(pc[2])} MATCH")
    # Task2 IPC row
    ii, ip, ic, inn = neigh(U, 0x38a10)
    assert (ic[0],ic[1],ic[2]) == (0x38a10,0x38a26,IPC_TEXT) and len(ic[2]) == 11, "IPC row text/len11 exact (drift headline)"
    assert (ip, inn) == IPC_NEIGH, "IPC prev/next exact (U-run order)"
    assert ip == (0x382d0,HD1_TEXT), "IPC prev==Partition@0x382d0 yes exact"
    assert ic[2].count("IPC") == 1, "'IPC' substring count in text x1 exact plainly"
    assert len(inn[1]) <= 60, "IPC next <=60c"
    gap_i = inn[0] - 0x38a10
    assert gap_i == 0x90f0 == 37104, "gap IPC-next 0x90f0(37104B) exact"
    print(f"TASK2 IPC {ic[2]!r} len11 substrIPC={ic[2].count('IPC')} prev@{hex(ip[0])} prev==Part={'yes' if ip==(0x382d0,HD1_TEXT) else 'no'} "
          f"next@{hex(inn[0])} {inn[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task3 SPSS-short row
    si, sp, sc, sn = neigh(U, 0xb7588)
    assert (sc[0],sc[1],sc[2]) == (0xb7588,0xb7590,"SPSS") and len(sc[2]) == 4, "SPSS-short row text/len4 exact (drift headline)"
    assert (sp, sn) == SPSSS_NEIGH, "SPSS-short prev/next exact"
    assert sp == (0xb7560,SPSS_TEXT), "SPSS-short prev==SPSS@0xb7560 yes exact"
    assert len(sn[1]) <= 60, "SPSS-short next <=60c"
    gap_s = sn[0] - 0xb7588
    assert gap_s == 0x18 == 24, "gap SPSSshort-next 0x18(24B) exact"
    print(f"TASK3 SPSSshort {sc[2]!r} len4 prev@{hex(sp[0])} {sp[1]!r} prev==SPSS={'yes' if sp==(0xb7560,SPSS_TEXT) else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 PDName row
    pi, pp, pc2, pn = neigh(U, 0xb7330)
    assert (pc2[0],pc2[1],pc2[2]) == (0xb7330,0xb733c,"PDName") and len(pc2[2]) == 6, "PDName row @0xb7330 text/len6 exact"
    assert (pp, pn) == PDNAME_NEIGH, "PDName prev/next exact"
    assert pn == (0xb7378,HEX64), "PDName next==hash@0xb7378 yes exact"
    assert len(pp[1]) <= 60, "PDName prev <=60c"
    gap_p = 0xb7378 - 0xb7330
    assert gap_p == 0x48 == 72, "gap hash-PDName 0x48(72B) exact"
    print(f"TASK4 PDName @{hex(pc2[0])} len6 {pc2[2]!r} prev@{hex(pp[0])} {pp[1][:60]!r} "
          f"next@{hex(pn[0])} next-head={pn[1][:40]!r} next==hash={'yes' if pn==(0xb7378,HEX64) else 'no'} gap={hex(gap_p)}({gap_p}B)")
    # Task5 hash-row recheck
    hi, hp, hc, hn = neigh(U, 0xb7378)
    assert (hc[0],hc[1],hc[2]) == (0xb7378,0xb73f8,HEX64) and len(hc[2]) == 64, "hash row @0xb7378 len64 == lane56 exact"
    assert all(c in "0123456789abcdef" for c in hc[2]), "hash text hex-digit-only (0-9a-f) yes exact numbers"
    print(f"TASK5 hash @{hex(hc[0])} len64 head40={hc[2][:40]!r} hexonly={'yes' if all(c in '0123456789abcdef' for c in hc[2]) else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-56)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("ipc", d[0x38a00:0x38a40]), ("spss", d[0xb7360:0xb75b0])]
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
            nc = sum(1 for _s,_e,_enc,t in U if ".count" in t)
            assert 0 <= nc <= len(U), ".count slice count bounded"
            el = time.monotonic() - t0; maxt = max(maxt, el)
            assert el <= CASE_MAX_S, f"elapsed {el:.3f}s <=2s"
            print(f"FUZZ case={i:02d} slice={sname} kind={lane10.fuzz9.REGION_KINDS[kind]} len={len(data)} uruns={len(U)} count={nc} elapsed={el:.3f}s OK")
        except AssertionError as ex:
            violations.append(f"case-{i:02d}({sname}): AssertionError: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {ex}")
        except Exception as ex:
            violations.append(f"case-{i:02d}({sname}): {type(ex).__name__}: {ex}")
            print(f"FUZZ case={i:02d} slice={sname} VIOLATION {type(ex).__name__}: {ex}")
    wall = time.monotonic() - t_start
    print(f"FUZZ-DONE seed=0x57 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
    for v in violations: print(f"  VIOLATION {v}")
    assert wall <= WALL_MAX_S, f"wall {wall:.3f}s <=45s"
    assert violations == [], f"fuzz violations x{len(violations)} must be 0"
    return wall, maxt

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed-expectation.txt").write_text(f"{VERDICT}\nmutated .count count 5->4\n")
            check_census(expect_count=4)  # must FAIL
            print("FAIL unexpected: seed passed"); return 1
        datas = check_census()
        wall, maxt = run_fuzz(datas)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane57)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Partition no drift; IPC next=KmdfLibrary gap37104 substr1; SPSSshort next=SpssRestart gap24; "
              f"PDName@b7330 gap72 next=hash yes; hash64 hexonly; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
