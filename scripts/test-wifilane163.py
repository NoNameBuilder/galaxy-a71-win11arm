#!/usr/bin/env python3
"""WIFILANE163 harness: Info row FULL + SubC-last recheck + NextOfInfo row + Info census (stdlib only).

Basis quoted: scripts/test-wifilane162.py imported (lane162) for FILES, BS, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev, last idx no next. Gaps = start-offset arithmetic (startdiff basis).
Note: NextOfInfo@0xb97c0 (Error) is next row of Task2 (recheck same row). No audit doc. Binaries read-only.

Task6 fuzz: Random(0xDF), 12 cases cycling slices [0xb9780,0xb97ac), [0xbdfe4,0xbee60),
[0xb97ac,0xb97dc) of base, mut_region kinds i%7, scratch tmp/phase-wifilane163/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane163"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane162 = _load("test_wifilane162", "test-wifilane162.py")
lane10 = lane162.lane10
uruns, mut_region, classifier_sanity = lane162.uruns, lane162.mut_region, lane162.classifier_sanity
FILES, BS = lane162.FILES, lane162.BS
VERDICT = "WIFILANE163-INFO8-SUBCLAST163-FUZZ12-0VIOL"
INFO163_NEIGH = ((0xb9780,"Subsystem crashed"),(0xb97c0,"Error"))
INFO163_CENSUS = [(0xb7300,"PDInfo"),(0xb77c8,"WmiQueryTraceInformation"),(0xb97ac,"Info"),(0xb97d4,"Information"),(0xb9ae8,"win:Info"),(0xb9b3c,"win:Informational"),(0xb9c52,"StringFileInfo"),(0xb9f56,"VarFileInfo")]
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xDF, 12, 2.0, 45.0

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
    # Task1 Subsystem crashed recheck
    _i, _p, cc, _n = neigh(U, 0xb9780)
    assert (cc[0],cc[1],cc[2]) == (0xb9780,0xb97a2,"Subsystem crashed") and len(cc[2]) == 17, "Subsystem crashed == lane162 (drift headline)"
    print(f"TASK1 Subsystem crashed @{hex(cc[0])} len{len(cc[2])} MATCH")
    # Task2 Info row FULL
    ii, ip, ic, in_ = neigh(U, 0xb97ac)
    assert (ic[0],ic[1],ic[2]) == (0xb97ac,0xb97b4,"Info") and len(ic[2]) == 4, "Info row text/len4 exact (drift headline)"
    assert (ip, in_) == INFO163_NEIGH, "Info prev/next exact (whole-file U-run order)"
    assert ip == (0xb9780,"Subsystem crashed"), "Info prev==Subsystem crashed@0xb9780 yes exact"
    assert len(in_[1]) <= 60, "Info next <=60c"
    gap_i = in_[0] - 0xb97ac
    assert gap_i == 0x14 == 20, "gap Info-next 0x14(20B) exact"
    print(f"TASK2 Info {ic[2]!r} len4 prev@{hex(ip[0])} {ip[1]!r} prev==SubsystemCrashed={'yes' if ip==(0xb9780,'Subsystem crashed') else 'no'} "
          f"next@{hex(in_[0])} {in_[1][:60]!r} gap={hex(gap_i)}({gap_i}B)")
    # Task3 SubC-last recheck (lane162 token actuals)
    bi, bp, bc, bn = neigh(U, 0xbee60)
    assert bi == len(U)-1 == 200 and len(U) == 201, "SubC-last idx200/201 numbers only (lane125-162 basis)"
    assert (bc[0],bc[1],bc[2]) == (0xbee60,0xbee68,"SubC") and len(bc[2]) == 4, "SubC-last row text/len4 exact (lane162 token)"
    assert bp == (0xbdfe4,"Qualcomm In"), "SubC-last prev==QualcommIn@0xbdfe4 yes exact"
    assert bn is None, "SubC-last next=None plainly actual (last U-run); gap n/a"
    print(f"TASK3 SubC-last {bc[2]!r} len4 prev@{hex(bp[0])} {bp[1]!r} prev==QualcommIn={'yes' if bp==(0xbdfe4,'Qualcomm In') else 'no'} "
          f"next=None (last idx{bi}/201) gap=n/a MATCH")
    # Task4 Next-of-Info row (same row @0xb97c0, re-derived via Error neighbours)
    ei, ep2, ec2, en2 = neigh(U, 0xb97c0)
    assert ep2 == (0xb97ac,"Info"), "NextOfInfo prev==Info@0xb97ac plainly actual (same row as Task2 next)"
    assert (ec2[0],ec2[1],ec2[2]) == (0xb97c0,0xb97ca,"Error") and len(ec2[2]) == 5, "NextOfInfo row @0xb97c0 text/len5 exact"
    assert en2 == (0xb97d4,"Information"), "Error next==Information (basis)"
    assert len(ec2[2]) <= 60, "NextOfInfo text <=60c"
    gap_e = 0xb97c0 - 0xb97ac
    assert gap_e == 0x14 == 20, "gap NextOfInfo-Info 0x14(20B) exact"
    print(f"TASK4 NextOfInfo @{hex(ec2[0])} len5 {ec2[2]!r} prev@{hex(ep2[0])} {ep2[1]!r} prev==Info={'yes' if ep2==(0xb97ac,'Info') else 'no'} gap={hex(gap_e)}({gap_e}B)")
    # Task5 Info census (containing CS)
    ff = [(s,t) for s,e,t in U if "Info" in t]
    assert ff == INFO163_CENSUS and len(ff) == 8, "Info-containing x8 exact plainly actual"
    assert (0xb97ac,"Info") in ff, "@0xb97ac membership yes"
    print(f"TASK5 Info-CS x{len(ff)} @b97ac-membership={'yes' if (0xb97ac,'Info') in ff else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-162)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("info163", d[0xb9780:0xb97ac]), ("subcl163", d[0xbdfe4:0xbee60]), ("nextinfo", d[0xb97ac:0xb97dc])]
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
    print(f"FUZZ-DONE seed=0xDF cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane163)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; Subsystem crashed no drift; Info next=Error gap20; SubClast next=None gap=n/a; "
              f"NextOfInfo@b97c0 Error gap20 prev=Info yes (same row); Infox8; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
