#!/usr/bin/env python3
"""WIFILANE197 harness: upstream kernel cnss/wlan census closing lane195 (both pinned kernels).\n\nBasis: scripts/test-wifilane196.py imported (lane196) for DEM189 chain + lane194 uruns/aruns/\nmut_region/classifier_sanity. Method: manifests tmp/srcdiff-manifests/{a71,sm7150}-kernel.files.txt\nfull-line census; single-file fetches ONLY via `git -C tmp/srcdiff/<k> show HEAD:<path>`\n(cnss2/main.c, atoll.dtsi, samsung a71 overlays both kernels). No checkout, no compile.\nMeasured: manifest counts differ (a71 72881 lines vs sm7150 75589) but cnss2/main.c identical\nsha both kernels; FW_FILES blocks + of_match exact; atoll icnss node present both (dtsi sha differ);\na71 overlay fragment58=wlan_msa_mem reg, fragment98=icnss vdd-3.3-ch1.\nDriver link (stated): kernel FW3.0 list qwlan30/bdwlan30 == demanded12 tail (lane189 A tokens);\nDEFAULT otp/utf == demanded12 mid. No INF edit this lane (qcsubsys SECA7150 consistency proposed).\nScratch ONLY tmp/phase-wifilane197/. Fuzz Random(0xC197); seed expect 11 FAIL rc1 pre-fetch.\n"""
import hashlib, importlib.util, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-wifilane197"
def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / fn)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
lane196 = _load("test_wifilane196", "test-wifilane196.py")
lane10 = lane196.lane10
uruns, mut_region, classifier_sanity, aruns = lane196.uruns, lane196.mut_region, lane196.classifier_sanity, lane196.aruns
DEM189, DEM_OFF = lane196.DEM189, lane196.DEM_OFF
VERDICT = "WIFILANE197-KERCNS197-DEM12-FUZZ12-0VIOL"
FUZZ_SEED, N_FUZZ, CASE_MAX_S, WALL_MAX_S = 0xC197, 12, 2.0, 45.0
CNSS_SHA = "8f6cc3086985089b5121125649e80bfe527f97832b5a575661c1256a6433401e"
MANIFEST_EXPECT = {  # (total, wlan, cnss, wcnss, qca-wifi|qca_cld)
 "a71-kernel": (72881, 552, 73, 14, 720),
 "sm7150-kernel": (75589, 900, 73, 14, 905),
}
FW30_BLOCK = ('static struct cnss_fw_files FW_FILES_QCA6174_FW_3_0 = {\n'
 '\t"qwlan30.bin", "bdwlan30.bin", "otp30.bin", "utf30.bin",\n'
 '\t"utfbd30.bin", "epping30.bin", "evicted30.bin"\n};')
FWDEF_BLOCK = ('static struct cnss_fw_files FW_FILES_DEFAULT = {\n'
 '\t"qwlan.bin", "bdwlan.bin", "otp.bin", "utf.bin",\n'
 '\t"utfbd.bin", "epping.bin", "evicted.bin"\n};')
OF_COMPAT = ["qcom,cnss", "qcom,cnss-qca6290", "qcom,cnss-qca6390", "qcom,cnss-qca-converged"]
PLAT_NAMES = ["qca6174", "qca6290", "qca6390", "qcaconv"]

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def git_show(kernel, path):
    r = subprocess.run(["git", "-C", str(ROOT / "tmp" / "srcdiff" / kernel), "show", f"HEAD:{path}"],
                       capture_output=True, timeout=120)
    assert r.returncode == 0, f"git show {kernel}:{path} rc={r.returncode} {r.stderr[:160]!r}"
    return r.stdout

def baseline_cheap(expect_count):
    qw = ROOT / lane196.lane194.lane193.lane192.lane191.lane190.QW_REL
    assert qw.exists() and qw.stat().st_size == lane196.lane194.lane193.lane192.lane191.lane190.QW_SIZE and sha(qw) == lane196.lane194.lane193.lane192.lane191.lane190.QW_SHA, "qcwlan.sys sha MATCH"
    d = qw.read_bytes(); dem, offs = [], {}
    for s, e, t in aruns(d):
        if ".bin" in t.lower():
            base = t.replace("\\", "/").rsplit("/", 1)[-1]; dem.append(base)
            if base not in offs: offs[base] = (s, d.lower().find(base.lower().encode()))
    assert dem == DEM189 and len(dem) == expect_count, f"demanded x{expect_count} (seed 12->11)"
    for n in DEM189: assert offs[n] == DEM_OFF[n], f"{n} offsets exact"
    print("BASELINE demanded12 verbatim+offsets MATCH; qcwlan.sys sha MATCH")
    return dem

def check_kernels(dem):
    for k, (tot, wl, cn, wc, qc) in MANIFEST_EXPECT.items():
        lines = (ROOT / "tmp" / "srcdiff-manifests" / f"{k}.files.txt").read_text().splitlines()
        got = (len(lines), sum("wlan" in l.lower() for l in lines), sum("cnss" in l.lower() for l in lines),
               sum("wcnss" in l.lower() for l in lines), sum(bool(re.search(r"qca-wifi|qca_cld", l)) for l in lines))
        assert got == (tot, wl, cn, wc, qc), f"{k} manifest census exact (got {got})"
        print(f"MANIFEST {k} total={tot} wlan={wl} cnss={cn} wcnss={wc} qca-wifi/qca_cld={qc} MATCH")
    mains = {}
    for k in MANIFEST_EXPECT:
        b = git_show(k, "drivers/net/wireless/cnss2/main.c"); t = b.decode()
        assert hashlib.sha256(b).hexdigest() == CNSS_SHA, f"{k} cnss2/main.c sha MATCH (identical both kernels)"
        assert FW30_BLOCK in t and FWDEF_BLOCK in t, f"{k} FW_FILES blocks verbatim"
        for c in OF_COMPAT: assert t.count(f'.compatible = "{c}"') == 1, f"{k} of_match {c} x1"
        for pn in PLAT_NAMES: assert f'.name = "{pn}"' in t, f"{k} platform_id {pn}"
        mains[k] = t
        print(f"CNSS2 {k} main.c sha={CNSS_SHA[:12]}.. FW30+FWDEF verbatim, of_match x4 {OF_COMPAT}, plat_ids {PLAT_NAMES} MATCH")
    assert mains["a71-kernel"] == mains["sm7150-kernel"], "cnss2/main.c identical text both kernels"
    fw30 = ["qwlan30.bin", "bdwlan30.bin", "otp30.bin", "utf30.bin", "utfbd30.bin", "epping30.bin", "evicted30.bin"]
    fwdef = ["qwlan.bin", "bdwlan.bin", "otp.bin", "utf.bin", "utfbd.bin", "epping.bin", "evicted.bin"]
    dem_lower = [d.lower() for d in dem]
    inter30 = [f for f in fw30 if f in dem_lower]; interdef = [f for f in fwdef if f in dem_lower]
    assert inter30 == ["qwlan30.bin", "bdwlan30.bin"], f"FW30∩demanded exact (got {inter30})"
    assert interdef == ["otp.bin", "utf.bin"], f"FWDEF∩demanded exact (got {interdef})"
    print(f"KERNEL-FW-LINK FW3.0∩demanded={inter30} FWDEF∩demanded={interdef} (other demanded12 not in kernel lists)")
    for k in MANIFEST_EXPECT:
        t = git_show(k, "arch/arm64/boot/dts/qcom/atoll.dtsi").decode()
        assert 'icnss: qcom,icnss@18800000 {' in t, f"{k} atoll icnss node present"
        assert 'compatible = "qcom,icnss";' in t and 'qcom,wlan-msa-fixed-region = <&wlan_fw_mem>;' in t, f"{k} icnss compatible+msa exact"
        assert 'wlan_fw_mem: wlan_fw_region@93900000 {' in t, f"{k} wlan_fw_mem region present"
        print(f"DTS {k} atoll.dtsi icnss@18800000 + wlan-msa-fixed-region + wlan_fw_mem@93900000 MATCH")
    a71ov = git_show("a71-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r00.dts").decode()
    assert 'icnss = "/fragment@98:target:0";' in a71ov and 'wlan_msa_mem = "/fragment@58:target:0";' in a71ov, "a71 overlay fixup labels exact"
    assert "reg = <0x0 0x9a700000 0x0 0x180000>;" in a71ov, "fragment58 wlan_msa reg exact"
    assert "vdd-3.3-ch1-supply;" in a71ov, "fragment98 icnss supply exact"
    print("DTS-A71 overlay wlan_msa_mem=fragment@58 reg 0x9a700000/0x180000, icnss=fragment@98 vdd-3.3-ch1 MATCH")
    smov = git_show("sm7150-kernel", "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r00.dts").decode()
    assert '#include "common/sm7150-sec-common.dtsi"' in smov and '#include "a71/sm7150-sec-a71-eur-r00.dtsi"' in smov, "sm7150 overlay includes exact"
    print("DTS-SM7150 overlay plugin includes common+a71-r00 exact MATCH")
    print("PROPOSAL (shared, not edited): qcsubsys7150.inf NM block lacks SECA7150 AMSS entry mirroring qcwlan196 fix; lane198 candidate")

def run_fuzz(dem):
    TMP.mkdir(parents=True, exist_ok=True)
    rng = random.Random(FUZZ_SEED); violations, maxt = [], 0.0; ts = time.monotonic()
    orig0 = ("\n".join(dem + ["qwlan30.bin", "bdwlan30.bin", "otp.bin", "utf.bin"]) + "\n").encode()
    assert all(orig0.lower().count(n.lower().encode()) >= 1 for n in dem), "fixture baseline demanded present"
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
    print(f"FUZZ-DONE seed=0xC197 cases={N_FUZZ} violations={len(violations)} max_case_s={maxt:.3f} wall_s={wall:.3f}")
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
        check_kernels(dem)
        wall, maxt = run_fuzz(dem)
        shutil.rmtree(TMP, ignore_errors=True)
        assert not TMP.exists(), "scratch absent pre-PASS (tmp/phase-wifilane197)"
        print(f"live OK: {VERDICT}; kernel cnss identical both trees, FW30∩demanded=qwlan30/bdwlan30, icnss DTS MATCH; "
              f"fuzz12 seed0xC197 violations0 max_case={maxt:.3f}s wall={wall:.3f}s")
        print("PASS")
        return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}")
        return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
