#!/usr/bin/env python3
"""WIFILANE241 harness: sister DSDT QWLN nodes vs merged9 a71 (read-only, no edit).

Basis: scripts/test-wifilane240.py imported (lane240) for DEM189 chain. Measured:
surya DSDT Device(QWLN) @29403 under AMSS (_HID QCOM141E @29390), _DEP PEP0/MMU0,
MMIO 0x18800000/0x800000 + 0x0C250000/0x10 + 0x97500000/0x180000, IRQ 0x1BE first.
a52sxq Device(QWLN) @13300 under WPSS, _DEP x3 (+IPC0), _S0W 0x03, MMIO
0x17A10040/0x10 + 0x80C00000/0xC00000, IRQ 0x320 first. merged9 a71 matches surya
shape (AMSS QCOM141E, QWLN, 0x18800000, IRQ 0x01BE) with a71 fw_mem 0x9A700000
per DTS (lane197). QCOM142B x0 in both sisters. Proposal-only; no edit.
Scratch ONLY tmp/phase-wifilane241/. Fuzz Random(0xC241); seed expect 11 FAIL rc1.
"""
import hashlib, importlib.util, pathlib, random, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane241"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane240 = _load("test_wifilane240", "test-wifilane240.py")
lane10 = lane240.lane10
uruns, mut_region, classifier_sanity, aruns = lane240.uruns, lane240.mut_region, lane240.classifier_sanity, lane240.aruns
DEM189, DEM_OFF = lane240.DEM189, lane240.DEM_OFF
VERDICT = "WIFILANE241-SISTER241-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC241, 12, 2.0, 45.0
SACPI = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms")
SURYA = SACPI / "Xiaomi/surya/Decompiled/DSDT.dsl"
A52SXQ = SACPI / "Samsung/a52sxq/Decompiled/DSDT.dsl"
MERGED9 = ROOT / "acpi/merged9/a71-merged9.dsl"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def baseline_cheap(expect_count):
    qw = ROOT / lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane240.lane239.lane238.lane237.lane236.lane235.lane234.lane233.lane232.lane231.lane230.lane229.lane228.lane227.lane226.lane225.lane224.lane223.lane222.lane221.lane220.lane219.lane218.lane217.lane216.lane215.lane214.lane213.lane212.lane211.lane210.lane209.lane208.lane207.lane206.lane205.lane204.lane203.lane202.lane201.lane200.lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def sister_pass():
    s = SURYA.read_text(errors="ignore").splitlines()
    assert s[29389].strip().startswith('Name (_HID, "QCOM141E")'), "surya AMSS _HID QCOM141E :29390"
    assert s[29402].strip() == "Device (QWLN)", "surya Device(QWLN) :29403"
    assert "_HID" not in s[29403] and "_HID" not in s[29404], "surya QWLN opens _ADR/_DEP (no _HID)"
    assert "0x18800000" in s[29426] and "0x00800000" in s[29427], "surya MMIO1 0x18800000/0x800000 :29427-28"
    assert "0x0C250000" in s[29430], "surya MMIO2 0x0C250000 :29431"
    assert "0x97500000" in s[29434] and "0x00180000" in s[29435], "surya fw_mem 0x97500000/0x180000 :29435-36"
    assert "0x000001BE" in s[29439], "surya IRQ first 0x1BE :29440"
    assert "\\_SB.AMSS.QWLN.WRST" in "\n".join(s[29417:29421]), "surya _PRR AMSS.QWLN.WRST"
    assert sum("QCOM142B" in l for l in s) == 0, "surya QCOM142B x0"
    a = A52SXQ.read_text(errors="ignore").splitlines()
    assert a[13299].strip() == "Device (QWLN)", "a52sxq Device(QWLN) :13300"
    assert "\\_SB.IPC0" in a[13306], "a52sxq _DEP IPC0 :13307 (x3)"
    assert "\\_SB.WPSS.QWLN.WRST" in a[13317], "a52sxq _PRR WPSS.QWLN.WRST :13318"
    assert "0x80C00000" in a[13328], "a52sxq MMIO 0x80C00000 :13329"
    assert "0x00000320" in a[13333], "a52sxq IRQ first 0x320 :13334"
    assert sum("QCOM141E" in l for l in a) == 0 and sum("QCOM142B" in l for l in a) == 0, "a52sxq QCOM141E/QCOM142B x0"
    m = MERGED9.read_text(errors="ignore").splitlines()
    assert 'Name (_HID, "QCOM141E")' in m[1467], "merged9 AMSS _HID QCOM141E :1468"
    assert m[1484].strip() == "Device (QWLN)", "merged9 Device(QWLN) :1485"
    assert "0x18800000, 0x00800000" in m[1496] and "0x9A700000, 0x00180000" in m[1497], "merged9 MMIO pair :1497-98"
    assert "0x01BE" in m[1499], "merged9 IRQ first 0x01BE :1500"
    print("SISTER241 surya=AMSS/QWLN sm7150 shape; a52sxq=WPSS/Kodiak shape; merged9 matches surya w/ a71 fw_mem MATCH")
    print("SISTER241-VERDICT plainly: merged9 QWLN shape sister-consistent; per-device fw_mem/IRQ diffs are hardware, not defects; NO edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(['Name (_HID, "QCOM141E")', "Device (QWLN)", "0x18800000", "0x9A700000", "0x80C00000"] + dem) + "\n").encode()
    assert orig0.decode().count("Device (QWLN)") == 1, "fixture baseline QWLN x1"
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
    print(f"FUZZ-DONE seed=0xC241 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        sister_pass()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane241)"
        print(f"live OK: {VERDICT}; sister QWLN shapes pinned (merged9 = surya sm7150 pattern, a71 fw_mem); "
              f"fuzz12 seed0xC241 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
