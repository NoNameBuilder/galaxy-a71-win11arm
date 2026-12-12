#!/usr/bin/env python3
"""WIFILANE56 harness: Partition row + SPSS row + RPEC-prev row + Partition%u census (stdlib only).

Basis quoted: scripts/test-wifilane55.py imported (lane55) for FILES, HD1/SPSS texts, uruns
(maximal UTF16>=4 runs), mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated:
neighbors = adjacent uruns file-order (U-run order); idx0 no prev. No audit doc. Binaries read-only.

Task6 fuzz: Random(0x56), 12 cases cycling slices [0x382a0,0x38310), [0xb7540,0xb7590),
[0xb7360,0xb7420) of base, mut_region kinds i%7, scratch tmp/phase-wifilane56/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane56"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane55 = _load("test_wifilane55", "test-wifilane55.py")
lane10 = lane55.lane10
uruns, mut_region, classifier_sanity = lane55.uruns, lane55.mut_region, lane55.classifier_sanity
FILES, BS, HD1_TEXT, SPSS_TEXT = lane55.FILES, lane55.BS, lane55.HD1_TEXT, lane55.SPSS_TEXT
VERDICT = "WIFILANE56-PARTPCTU1-SPSS-FUZZ12-0VIOL"
IPC_TEXT = BS+"Device"+BS+"IPC"
HEX64 = "ca742bc3f7d8f262d70fb51c5bd97a035d724834c895d700dfbd97eaa952139f"
PART_NEIGH = ((0x382b0,"INVALID PATH"),(0x38a10,IPC_TEXT))
SPSS_NEIGH = ((0xb7550,"QSMG"),(0xb7588,"SPSS"))
RPECPREV_NEIGH = ((0xb7330,"PDName"),(0xb7400,"RPEC"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x56, 12, 2.0, 45.0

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
    # Task1 INVALID recheck
    _i, _p, ic, _n = neigh(U, 0x382b0)
    assert (ic[0],ic[1],ic[2]) == (0x382b0,0x382c8,"INVALID PATH") and len(ic[2]) == 12, "INVALID == lane55 (drift headline)"
    print(f"TASK1 INVALID @{hex(ic[0])} len{len(ic[2])} MATCH")
    # Task2 Partition row
    pi, pp, pc, pn = neigh(U, 0x382d0)
    assert (pc[0],pc[1],pc[2]) == (0x382d0,0x3830e,HD1_TEXT) and len(pc[2]) == 31, "Partition row text/len31 exact (drift headline, %u preserved)"
    assert (pp, pn) == PART_NEIGH, "Partition prev/next exact (U-run order)"
    assert pp == (0x382b0,"INVALID PATH"), "Partition prev==INVALID@0x382b0 yes exact"
    assert len(pn[1]) <= 60, "Partition next <=60c"
    gap_p = pn[0] - 0x382d0
    assert gap_p == 0x740 == 1856, "gap Partition-next 0x740(1856B) exact"
    print(f"TASK2 Partition {pc[2]!r} len31 prev@{hex(pp[0])} {pp[1]!r} prev==INVALID={'yes' if pp==(0x382b0,'INVALID PATH') else 'no'} "
          f"next@{hex(pn[0])} {pn[1][:60]!r} gap={hex(gap_p)}({gap_p}B)")
    # Task3 SPSS row
    si, sp, sc, sn = neigh(U, 0xb7560)
    assert (sc[0],sc[1],sc[2]) == (0xb7560,0xb7586,SPSS_TEXT) and len(sc[2]) == 19, "SPSS row text/len19 exact (drift headline)"
    assert (sp, sn) == SPSS_NEIGH, "SPSS prev/next exact"
    assert sp == (0xb7550,"QSMG"), "SPSS prev==QSMG@0xb7550 yes exact"
    assert len(sn[1]) <= 60, "SPSS next <=60c"
    gap_s = sn[0] - 0xb7560
    assert gap_s == 0x28 == 40, "gap SPSS-next 0x28(40B) exact"
    print(f"TASK3 SPSS {sc[2]!r} len19 prev@{hex(sp[0])} {sp[1]!r} prev==QSMG={'yes' if sp==(0xb7550,'QSMG') else 'no'} "
          f"next@{hex(sn[0])} {sn[1][:60]!r} gap={hex(gap_s)}({gap_s}B)")
    # Task4 RPEC-prev row
    ri, rp, rc, rn = neigh(U, 0xb7378)
    assert (rc[0],rc[1],rc[2]) == (0xb7378,0xb73f8,HEX64) and len(rc[2]) == 64, "RPECprev hex64 row text/len64 exact (drift headline)"
    assert (rp, rn) == RPECPREV_NEIGH, "RPECprev prev/next exact"
    assert rn == (0xb7400,"RPEC"), "RPECprev next==RPEC@0xb7400 yes exact"
    assert len(rp[1]) <= 60, "RPECprev prev <=60c"
    gap_r = 0xb7400 - 0xb7378
    assert gap_r == 0x88 == 136, "gap RPEC-RPECprev 0x88(136B) exact"
    print(f"TASK4 RPECprev {rc[2][:60]!r}.. len{len(rc[2])} prev@{hex(rp[0])} {rp[1][:60]!r} "
          f"next@{hex(rn[0])} {rn[1]!r} next==RPEC={'yes' if rn==(0xb7400,'RPEC') else 'no'} gap={hex(gap_r)}({gap_r}B)")
    # Task5 Partition%u census
    part = [(s,t) for s,e,t in U if "Partition%u" in t]
    assert part == [(0x382d0,HD1_TEXT)] and len(part) == 1, "Partition%u-containing x1 exact plainly actual"
    print(f"TASK5 Partitionpctu-CS x{len(part)} offsets={[hex(s) for s,_ in part]}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-55)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("part", d[0x382a0:0x38310]), ("spss", d[0xb7540:0xb7590]), ("rpecprev", d[0xb7360:0xb7420])]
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
    print(f"FUZZ-DONE seed=0x56 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane56)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; INVALID no drift; Partition next=IPC gap1856; SPSS next=SPSS gap40; "
              f"RPECprev hex64 next=RPEC gap136; Partpctux1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
