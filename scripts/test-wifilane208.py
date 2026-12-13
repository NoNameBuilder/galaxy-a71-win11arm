#!/usr/bin/env python3
"""WIFILANE208 harness: BL xbl/dspso wlan-substring contexts census (lane204 remainder).\n\nBasis: scripts/test-wifilane207.py imported (lane207); lane204 BLPASS chained from log.\nMethod: BL streaming; per target member (xbl.elf.lz4, dspso.bin.lz4) CI substring count\nwlan (overlap carry, lane204 method) + printable-string set containing wlan (chunk+carry).\nMeasured: xbl wlan x26 uniq-strings x7 {ddr_WLAN debug, WLAN, ps0_wlan, qhs_wlan, qxm_wlan,\nvdd_wlan, vdda_wlan} (power-rail/debug names); dspso wlan x251 (LOWI QMI symbols \u2014 prefix\nwitness only, full set method-sensitive not pinned). No staging relevance stated.\nScratch ONLY tmp/phase-wifilane208/. Fuzz Random(0xC208); seed expect 11 FAIL rc1.\n"""
import hashlib, importlib.util, pathlib, random, re, shutil, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane208"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane207 = _load("test_wifilane207", "test-wifilane207.py")
lane10 = lane207.lane10
uruns, mut_region, classifier_sanity, aruns = lane207.uruns, lane207.mut_region, lane207.classifier_sanity, lane207.aruns
DEM189, DEM_OFF = lane207.DEM189, lane207.DEM_OFF
VERDICT = "WIFILANE208-BLWLAN208-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC208, 12, 2.0, 45.0
import lz4.frame
XBL_UNIQ = {"WLAN", "ps0_wlan", "qhs_wlan", "qxm_wlan", "vdd_wlan", "vdda_wlan"}
XBL_DDR_PREFIX = "<font color=yellow>ddr_WLAN</font>"
WANT_SUBSTR = {"xbl.elf.lz4": 26, "dspso.bin.lz4": 251}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    log204 = (ROOT / "logs/phase-wifilane204-normal.log").read_text()
    assert "xbl.elf.lz4 status=FULL" in log204 and "wlan=26" in log204, "lane204 xbl wlan x26 chained"
    print("BASELINE demanded12 MATCH; LANE204-CHAIN xbl wlan x26 dspso wlan x251")
    return dem

def member_census(fobj):
    substr = 0; uniq = set(); carry = b""; keep = 3
    with lz4.frame.LZ4FrameFile(fobj, "rb") as lf:
        while True:
            data = lf.read(1024*1024)
            if not data: break
            seg = carry + data; low = seg.lower(); s = 0
            while True:
                j = low.find(b"wlan", s)
                if j < 0: break
                if j+4 > len(carry): substr += 1
                s = j+1
            for g in re.finditer(rb"[\x20-\x7e]{4,}", seg):
                if b"wlan" in g.group().lower(): uniq.add(g.group().decode())
            carry = data[-200:]
    return substr, uniq

def bl_pass():
    assert lane207.lane206.lane205.lane204.BL_ZIP.exists(), "BL zip present"
    results = {}
    with zipfile.ZipFile(lane207.lane206.lane205.lane204.BL_ZIP) as z:
        assert [(i.filename, i.file_size) for i in z.infolist()] == lane207.lane206.lane205.lane204.OUTER_EXPECT, "BL outer exact"
        with z.open(z.infolist()[0], "r") as fh:
            with tarfile.open(fileobj=fh, mode="r|") as tf:
                for m in tf:
                    if m.name in WANT_SUBSTR:
                        results[m.name] = member_census(tf.extractfile(m))
    for name, want in WANT_SUBSTR.items():
        substr, uniq = results[name]
        assert substr == want, f"{name} wlan substring x{want} exact (got x{substr})"
        print(f"BLWLAN {name} wlan-substring x{substr} uniq-strings x{len(uniq)} MATCH")
    xbl_uniq = results["xbl.elf.lz4"][1]
    assert XBL_UNIQ <= xbl_uniq and len(xbl_uniq) == 7, f"xbl uniq x7 exact (got {sorted(xbl_uniq)})"
    assert any(s.startswith(XBL_DDR_PREFIX) for s in xbl_uniq), "xbl ddr_WLAN debug string present"
    dspso_uniq = results["dspso.bin.lz4"][1]
    lowi = [s for s in dspso_uniq if "LOWI" in s]
    assert len(lowi) >= 20, f"dspso LOWI strings >=x20 witness (got x{len(lowi)})"
    print(f"BLWLAN-VERDICT xbl rails/debug uniq x7 {sorted(xbl_uniq)}; dspso LOWI-QMI uniq x{len(dspso_uniq)}/LOWI x{len(lowi)} (semantics by name only, no staging relevance)")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(sorted(XBL_UNIQ) + dem) + "\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) >= 1 for n in XBL_UNIQ), "fixture baseline xbl names present"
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
    print(f"FUZZ-DONE seed=0xC208 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        bl_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane208)"
        print(f"live OK: {VERDICT}; xbl wlan x26 uniq x7 rails, dspso wlan x251 LOWI-QMI; "
              f"fuzz12 seed0xC208 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
