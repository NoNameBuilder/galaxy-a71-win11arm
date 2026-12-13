#!/usr/bin/env python3
"""WIFILANE200 harness: cnss fw-path/selection logic vs Windows WLAN Local/Remote paths.\n\nBasis: scripts/test-wifilane199.py imported (lane199) for DEM189 chain + lane194 helpers;\nlane196/198 INF after-shas asserted (line466->468 shift from lane198 x2 inserts stated).\nKernel: cnss2/main.c both trees sha 8f6cc308... (lane197); single-file git show fetch only.\nMeasured: cnss_fw_path_table x4+terminator verbatim (lines2129-2135); cnss_get_fw_path uses\ntable only if is_converged_dt else last entry \"\" (2141-2144); cnss_get_fw_files_for_target\n(257-278) selects FW_FILES_QCA6174_FW_3_0 on QCA6174_REV3/REV3_2_VERSION else FW_FILES_DEFAULT.\nWindows: qcwlan Local %13%\\\\WLANMDSP.MBN (line97), qcsubsys Remote rfs path (line468 post-198).\nNo edit: path schemes differ by OS (kernel relative subdir vs Windows registry staged path),\nno proven discrepancy. Scratch ONLY tmp/phase-wifilane200/. Fuzz Random(0xC200); seed 11 FAIL.\n"""
import hashlib, importlib.util, pathlib, random, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane200"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane199 = _load("test_wifilane199", "test-wifilane199.py")
lane10 = lane199.lane10
uruns, mut_region, classifier_sanity, aruns = lane199.uruns, lane199.mut_region, lane199.classifier_sanity, lane199.aruns
DEM189, DEM_OFF = lane199.DEM189, lane199.DEM_OFF
VERDICT = "WIFILANE200-FWPATH200-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC200, 12, 2.0, 45.0
CNSS_SHA = "8f6cc3086985089b5121125649e80bfe527f97832b5a575661c1256a6433401e"
FWPATH_BLOCK = ('static const struct cnss_fw_path cnss_fw_path_table[] = {\n'
 '\t{ QCA6174_DEVICE_ID, "qca6174/" },\n'
 '\t{ QCA6290_DEVICE_ID, "qca6290/" },\n'
 '\t{ QCA6390_DEVICE_ID, "qca6390/" },\n'
 '\t{ QCN7605_DEVICE_ID, "qcn7605/" },\n'
 '\t{ 0, "" }\n};')
REMOTE_LINE = "HKR, WlanPathMapping, Remote, %REG_SZ%, \\rfs\\msm\\mpss\\readonly\\firmware\\image\\wlanmdsp.mbn"
LOCAL_LINE = "HKR,, Local,, %13%\\WLANMDSP.MBN"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def git_show(kernel, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / kernel), "show", f"HEAD:{path}"], capture_output=True, timeout=120)
    assert r.returncode == 0, f"git show {kernel}:{path} rc={r.returncode}"
    return r.stdout

def baseline_cheap(expect_count):
    qw = ROOT / lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane199.lane198.lane197.lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 MATCH; qcwlan.sys sha MATCH")
    return dem

def check_paths():
    for k in ("a71-kernel", "sm7150-kernel"):
        b = git_show(k, "drivers/net/wireless/cnss2/main.c"); t = b.decode()
        assert hashlib.sha256(b).hexdigest() == CNSS_SHA, f"{k} main.c sha MATCH"
        assert FWPATH_BLOCK in t, f"{k} fw_path_table verbatim"
        assert "if (!plat_priv->is_converged_dt) {" in t, f"{k} non-converged fallback present"
        assert "path = cnss_fw_path_table[size - 1].path;" in t, f"{k} fallback-to-empty-path present"
        sel = ("case QCA6174_REV3_VERSION:\n\tcase QCA6174_REV3_2_VERSION:\n"
               "\t\tmemcpy(pfw_files, &FW_FILES_QCA6174_FW_3_0, sizeof(*pfw_files));")
        assert sel in t, f"{k} FW30 selection REV3/REV3_2 verbatim"
        assert "memcpy(pfw_files, &FW_FILES_DEFAULT, sizeof(*pfw_files));" in t, f"{k} FWDEF default selection"
        print(f"FWPATH {k} table x4+term verbatim, converged-only subdir lookup, FW30-on-REV3 else FWDEF MATCH")
    qw_inf = (ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf").read_bytes()
    assert sha(ROOT / "vendor/drivers/Drivers/WLAN/qcwlan7150.inf") == lane199.lane198.QW_INF_AFTER_SHA, "qcwlan.inf after-sha MATCH"
    qwt = qw_inf[2:].decode("utf-16le").splitlines()
    assert qwt[96] == LOCAL_LINE, "qcwlan line97 Local verbatim exact"
    qs = ROOT / lane199.lane198.QS_REL
    assert sha(qs) == lane199.lane198.QS_AFTER_SHA, "qcsubsys.inf after-sha MATCH"
    qst = qs.read_bytes()[2:].decode("utf-16le").splitlines()
    assert qst[467] == REMOTE_LINE, "qcsubsys line468 Remote verbatim exact (466+2 lane198 inserts)"
    print("WINPATH Local %13%\\WLANMDSP.MBN @qcwlan:97; Remote rfs/.../wlanmdsp.mbn @qcsubsys:468 MATCH")
    print("VERDICT plainly: kernel subdir scheme vs Windows registry path scheme differ by OS; no proven discrepancy, no edit")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(["qca6174/", "qca6290/", "qca6390/", "qcn7605/", REMOTE_LINE, LOCAL_LINE] + dem) + "\n").encode()
    assert orig0.decode().count("qca6174/") == 1, "fixture baseline qca6174/ x1"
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
    print(f"FUZZ-DONE seed=0xC200 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        check_paths()
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane200)"
        print(f"live OK: {VERDICT}; fw_path_table+selection verbatim both kernels, Win Local/Remote lines exact; "
              f"fuzz12 seed0xC200 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
