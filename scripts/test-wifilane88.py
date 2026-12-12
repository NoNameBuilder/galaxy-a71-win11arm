#!/usr/bin/env python3
"""WIFILANE88 harness: AdspLicense row + EventData2 row + IsBugPrev row + census (stdlib only).

Basis quoted: scripts/test-wifilane87.py imported (lane87) for FILES, uruns (maximal UTF16>=4 runs),
mut_region (fuzz9 kinds), classifier_sanity, BS. Method stated: neighbors = adjacent uruns file-order
(whole-file U-run order); idx0 no prev. Gaps = start-offset arithmetic (startdiff basis). No audit doc.
Binaries read-only.

Task6 fuzz: Random(0x88), 12 cases cycling slices [0xb6d98,0xb6dc8), [0xb9970,0xb99a0),
[0xb6ed0,0xb6f00) of base, mut_region kinds i%7, scratch tmp/phase-wifilane88/. Checks: readback,
classifier sanity, uruns bound n*8<=len, .count-count bounded, elapsed<=2s, wall<=45s. Baseline
.count-containing count 5 asserted (seed flips 5->4 FAIL rc1). Scratch removed all modes.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, time
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane88"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane87 = _load("test_wifilane87", "test-wifilane87.py")
lane10 = lane87.lane10
uruns, mut_region, classifier_sanity = lane87.uruns, lane87.mut_region, lane87.classifier_sanity
FILES, BS = lane87.FILES, lane87.BS
VERDICT = "WIFILANE88-ADSPLLIC1-EVENTDATA2-FUZZ12-0VIOL"
ADLIC_NEIGH = ((0xb6d98,"RestartTimer"),(0xb6dd8,"FakeCrashTimer"))
EVD2_NEIGH = ((0xb9958,"data"),(0xb99bb,"Data"))
ISBUG88_NEIGH = ((0xb6eb8,"LoadTimer"),(0xb6f00,"SubsysCrashDetectionSignature"))
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0x88, 12, 2.0, 45.0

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
    # Task1 RestartTimer recheck
    _i, _p, rc, _n = neigh(U, 0xb6d98)
    assert (rc[0],rc[1],rc[2]) == (0xb6d98,0xb6db0,"RestartTimer") and len(rc[2]) == 12, "RestartTimer == lane87 (drift headline)"
    print(f"TASK1 RestartTimer @{hex(rc[0])} len{len(rc[2])} MATCH")
    # Task2 AdspLicensePath row
    ai, ap, ac, an = neigh(U, 0xb6db8)
    assert (ac[0],ac[1],ac[2]) == (0xb6db8,0xb6dd6,"AdspLicensePath") and len(ac[2]) == 15, "AdspLicense row text/len15 exact (drift headline)"
    assert (ap, an) == ADLIC_NEIGH, "AdspLicense prev/next exact (whole-file U-run order)"
    assert ap == (0xb6d98,"RestartTimer"), "AdspLicense prev==RestartTimer@0xb6d98 yes exact"
    assert len(an[1]) <= 60, "AdspLicense next <=60c"
    gap_a = an[0] - 0xb6db8
    assert gap_a == 0x20 == 32, "gap AdspLicense-next 0x20(32B) exact"
    print(f"TASK2 AdspLicense {ac[2]!r} len15 prev@{hex(ap[0])} {ap[1]!r} prev==RestartTimer={'yes' if ap==(0xb6d98,'RestartTimer') else 'no'} "
          f"next@{hex(an[0])} {an[1][:60]!r} gap={hex(gap_a)}({gap_a}B)")
    # Task3 EventData2 row
    ei, ep, ec, en = neigh(U, 0xb999b)
    assert (ec[0],ec[1],ec[2]) == (0xb999b,0xb99ad,"EventData") and len(ec[2]) == 9, "EventData2 row text/len9 exact (drift headline)"
    assert (ep, en) == EVD2_NEIGH, "EventData2 prev/next exact"
    assert ep == (0xb9958,"data"), "EventData2 prev==data2@0xb9958 yes exact"
    assert len(en[1]) <= 60, "EventData2 next <=60c"
    gap_e = en[0] - 0xb999b
    assert gap_e == 0x20 == 32, "gap EventData2-next 0x20(32B) exact"
    print(f"TASK3 EventData2 {ec[2]!r} len9 prev@{hex(ep[0])} {ep[1]!r} prev==data2={'yes' if ep==(0xb9958,'data') else 'no'} "
          f"next@{hex(en[0])} {en[1][:60]!r} gap={hex(gap_e)}({gap_e}B)")
    # Task4 IsBugPrev row
    ii, ip, ic, in_ = neigh(U, 0xb6ed0)
    assert (ic[0],ic[1],ic[2]) == (0xb6ed0,0xb6ef2,"IsBugCheckEnabled") and len(ic[2]) == 17, "IsBugPrev row @0xb6ed0 text/len17 exact"
    assert (ip, in_) == ISBUG88_NEIGH, "IsBugPrev prev/next exact"
    assert in_ == (0xb6f00,"SubsysCrashDetectionSignature"), "IsBugPrev next==SubsysCrashSig@0xb6f00 yes exact"
    assert len(ip[1]) <= 60, "IsBugPrev prev <=60c"
    gap_i = 0xb6f00 - 0xb6ed0
    assert gap_i == 0x30 == 48, "gap SubsysCrashSig-IsBugPrev 0x30(48B) exact"
    print(f"TASK4 IsBugPrev @{hex(ic[0])} len17 {ic[2]!r} prev@{hex(ip[0])} {ip[1][:60]!r} "
          f"next@{hex(in_[0])} {in_[1][:60]!r} next==SubsysCrashSig={'yes' if in_==(0xb6f00,'SubsysCrashDetectionSignature') else 'no'} gap={hex(gap_i)}({gap_i}B)")
    # Task5 AdspLicensePath census
    al = [(s,t) for s,e,t in U if "AdspLicensePath" in t]
    assert al == [(0xb6db8,"AdspLicensePath")] and len(al) == 1, "AdspLicense-containing x1 exact (candidate x1 confirmed)"
    assert (0xb6db8,"AdspLicensePath") in al, "@0xb6db8 membership yes"
    print(f"TASK5 AdspLicense-CS x{len(al)} @b6db8-membership={'yes' if (0xb6db8,'AdspLicensePath') in al else 'no'}")
    # baseline .count count
    cnt = [(s,t) for s,e,t in U if ".count" in t]
    assert len(cnt) == expect_count, f".count count x{expect_count} (seed mutates this)"
    assert len(cnt) == 5, ".count-containing x5 exact (lane43-87)"
    print(f"  COUNT-BASELINE x{len(cnt)}")
    return datas

def run_fuzz(datas):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; t_start = time.monotonic()
    d = datas["base"]
    slices = [("adsplicense", d[0xb6d98:0xb6dc8]), ("eventdata2", d[0xb9970:0xb99a0]), ("isbugprev", d[0xb6ed0:0xb6f00])]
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
    print(f"FUZZ-DONE seed=0x88 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane88)"
        for _label, rel, _size, want, _hit in FILES:
            assert sha(ROOT / rel) == want, "binaries read-only post-fuzz sha MATCH"
        print(f"live OK: {VERDICT}; RestartTimer no drift; AdspLicense next=FakeCrashTimer gap32; EventData2 next=Data gap32; "
              f"IsBugPrev@b6ed0 gap48 next=SubsysCrashSig yes; AdspLicensex1; fuzz12 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
