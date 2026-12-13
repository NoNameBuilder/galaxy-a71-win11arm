#!/usr/bin/env python3
"""WIFILANE221 harness: netvwifibus.inf loose-presence sweep wider roots (no edit).

Basis: scripts/test-wifilane220.py imported (lane220) for DEM189 chain. Lane217 proved
vendor/ rglob x0. Wider bounded sweep: find /home/signalss -maxdepth 7 -iname
netvwifibus.inf excluding this repo -> x0 (sister WoA trees carry none loose either,
consistent with Windows-inbox INF not redistributed). qcwlan Include x6 re-pinned.
Inbox presence on target NOT-EVIDENCED host-side. Scratch ONLY tmp/phase-wifilane221/.
Fuzz Random(0xC221); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane221"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane220 = _load("test_wifilane220", "test-wifilane220.py")
lane10 = lane220.lane10
uruns, mut_region, classifier_sanity, aruns = lane220.uruns, lane220.mut_region, lane220.classifier_sanity, lane220.aruns
DEM189, DEM_OFF = lane220.DEM189, lane220.DEM_OFF
VERDICT = "WIFILANE221-NETVW221-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC221, 12, 2.0, 45.0

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def sweep_pass():
    t0 = time.monotonic()
    r = subprocess.run(["find", "/home/signalss", "-maxdepth", "7", "-iname", "netvwifibus.inf",
                        "-not", "-path", f"{ROOT}/*"],
                       capture_output=True, text=True, timeout=300)
    assert r.returncode in (0, 1), f"find rc0/1 (got {r.returncode}; rc1=permission noise)"
    hits = [h for h in r.stdout.splitlines() if h.strip()]
    assert hits == [], f"netvwifibus.inf depth<=7 outside-repo x0 exact (got {hits[:5]} x{len(hits)})"
    el = time.monotonic() - t0
    q = (ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf").read_bytes()[2:].decode("utf-16le").splitlines()
    inc = [l for l in q if re.match(r"\s*Include\s*=\s*netvwifibus\.inf", l)]
    assert len(inc) == 6, f"qcwlan Include netvwifibus x6 re-pinned (got x{len(inc)})"
    log217 = (ROOT / "logs/phase-wifilane217-normal.log").read_text()
    assert "Include/Needs x6" in log217, "lane217 chained"
    print(f"NETVW221 sweep depth<=7 outside-repo x0 elapsed={el:.1f}s; Include x6 re-pinned MATCH")
    print("NETVW221-VERDICT plainly: no loose copy anywhere scanned (bounded depth); inbox-on-target NOT-EVIDENCED; no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["Include = netvwifibus.inf"] * 6 + dem) + "\n").encode()
    assert orig0.decode().count("netvwifibus.inf") == 6, "fixture baseline netvwifibus x6"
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
    print(f"FUZZ-DONE seed=0xC221 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        sweep_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane221)"
        print(f"live OK: {VERDICT}; netvwifibus loose x0 depth<=7 + vendor, Include x6 pinned; "
              f"fuzz12 seed0xC221 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
