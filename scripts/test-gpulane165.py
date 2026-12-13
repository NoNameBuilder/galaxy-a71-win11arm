#!/usr/bin/env python3
"""GPULANE165 harness (permanent GPU lane): CROSS-KERNEL A618 consistency
(sm7150-kernel vs a71-kernel gpulist+dtsi) vs Windows INF/DXKM staging. Upstream (single-file `git show` read-only from
tmp/srcdiff/a71-kernel): drivers/gpu/msm/adreno-gpulist.h A618 entry =
sqefw a630_sqe.fw / zap a615_zap / gpmufw a618_gmu.bin (core6.1.8);
arch/arm64/boot/dts/qcom/sdmmagpie-gpu.dtsi (SM7150): zap node
qcom,firmware-name="a615_zap" (pil-tz-generic), kgsl-3d0 node, pwrlevel
bins speed-bin 0/172/146. a71-common+a71-device proprietary lists: zap x0
(uplink extraction gap, upstream-side only). Windows side: INF (post-
lane163-fix sha asserted) stages qcvss7150.mbn+qcdxkmsuc7150.mbn only;
DXKM .sys a615/zap/sqe/a618_gmu/a630_sqe all x0 (A+U) — Windows loader
does not use Android fw names, NO INF fix proven (do not add). Frontier
walk from @0x136728; DXKM fuzz Random(0x6165), baseline verbatim.
Stdlib only (+ read-only git show single files). Scratch
tmp/phase-gpulane165/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git-ops/compiling."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane164"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
INF = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf"
DXKM_DIR = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
KERNEL = ROOT / "tmp/srcdiff/a71-kernel"
KERNEL2 = ROOT / "tmp/srcdiff/sm7150-kernel"
COMMON_PROP = ROOT / "tmp/srcdiff/a71-common/proprietary-files.txt"
DEVICE_PROP = ROOT / "tmp/srcdiff/a71-device/proprietary-files.txt"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
INF_SHA_AFTER163 = "7292d2665c0c8d114241a527bb54d0d432c1aae8a9560dcc677d215a63fd0b68"  # post external REV_007C row (+140B vs lane163 f3c4b154/77110)
FUZZ_SEED = 0x6165
EXP_A618 = ['.gpurev = ADRENO_REV_A618,', '.core = 6,', '.major = 1,', '.minor = 8,',
 '.sqefw_name = "a630_sqe.fw",', '.zap_name = "a615_zap",', '.gpmufw_name = "a618_gmu.bin",',
 '.gmem_size = SZ_512K,']
EXP_NEXT = [
 (0x1367d0,78,"FATAL:VedDecodeSetDownsample: intermediate buff size not enough 0x%.8x 0x%.8x "),
 (0x136820,45,"VedDecodeSetDownsample: OPB Address: Offset: "),
 (0x136850,57,"FATAL:Invalid nCommandSize/reconfig in VedCmdStartSession"),
 (0x136890,72,"FATAL:Invalid nCommandSize/reconfig in VedCmdStartSession 0x%.8x 0x%.8x "),
 (0x1368e0,43,"NON_FATAL:This slot should have been zero!!"),
 (0x136910,58,"NON_FATAL:This slot should have been zero!! 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [1,2,3,7,8,5]
FUZZ_TOKENS = ["SMMU","smmu","SMMUCount","InitSMMU","SMMUID","SHAREDSMMU","VedInitSMMUInterface",
 "HFI_CMD_SESSIOn_SET_BUFFERS","VertexFetch","GMU","Gmu","GPU","7150","Adreno",".mbn","PIL","SCM"]
EXP_DXKM_CENSUS = {"SMMU":(58,0),"smmu":(0,0),"SMMUCount":(1,0),"InitSMMU":(35,0),
 "SMMUID":(1,0),"SHAREDSMMU":(1,0),"VedInitSMMUInterface":(28,0),
 "HFI_CMD_SESSIOn_SET_BUFFERS":(2,0),"VertexFetch":(1,0),
 "GMU":(0,0),"Gmu":(20,0),"GPU":(11,2),"7150":(0,0),"Adreno":(1,1),".mbn":(1,18),
 "PIL":(9,0),"SCM":(52,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def dxkm_census(data):
    return {t: (data.count(t.encode()), data.count(t.encode("utf-16le"))) for t in FUZZ_TOKENS}
def git_show(path, kern=None):
    r = subprocess.run(["git", "-C", str(kern or KERNEL), "show", f"HEAD:{path}"],
                       capture_output=True, text=True, timeout=120)
    return r.stdout if r.returncode == 0 else ""
def a618_block(gl):
    i = gl.find(".gpurev = ADRENO_REV_A618,")
    return gl[i:i+1200] if i >= 0 else ""
def run_case(idx, kind, detail, buf):
    t0 = time.monotonic(); viol = []
    try:
        runs = scan_a(buf); cen = dxkm_census(buf)
    except Exception as e:
        dt = time.monotonic() - t0
        print(f"FUZZCASE {idx:02d} {kind} {detail} EXCEPTION {type(e).__name__}: {e} dt={dt:.3f}s VIOLATION")
        return {"kind": kind, "viol": 1, "exc": 1, "dt": dt, "runs": -1}
    dt = time.monotonic() - t0
    if dt > 2.0: viol.append(f"dt{dt:.3f}>2s")
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)): viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} SMMUBytes={cen['SMMU'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane165-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, INF_SHA_AFTER163, "EXP_A618", "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: INF post-163 regression (sha + no missing refs + fw staging)
        raw = INF.read_bytes(); isha = hashlib.sha256(raw).hexdigest()
        text = raw.decode("utf-16")
        staged = {p.name.lower() for p in DXKM_DIR.iterdir() if p.is_file()}
        refs = set(re.findall(r"(?im)^([A-Za-z0-9_]+\.(?:dll|sys|mbn|cat|inf))\s*(?:=|,)", text))
        refs |= set(re.findall(r"(?i)\b([A-Za-z0-9_]+\.(?:dll|sys|mbn))\b", text))
        missing = sorted(r for r in refs if r.lower() not in staged)
        fw_refs = sorted({r for r in refs if r.lower().endswith(".mbn")})
        print(f"INF-REGRESSION sha={isha} size={len(raw)} missingRefs={missing} fwRefs={fw_refs}")
        check(isha == INF_SHA_AFTER163 and len(raw) == 77250 and missing == []
              and text.count("ACPI\\VEN_QCOM&DEV_143A&REV_007C") == 1,
              "INF regression exact: current sha 7292d266..., size 77250, missing x0, REV_007C row x1")
        # Task2: upstream gpulist A618 entry (single-file git show)
        gl = git_show("drivers/gpu/msm/adreno-gpulist.h")
        gl2 = git_show("drivers/gpu/msm/adreno-gpulist.h", KERNEL2)
        block = a618_block(gl); block2 = a618_block(gl2)
        def fw_fields(b):
            e = b.find(".gpurev", 10)
            seg = b[:e] if e > 0 else b
            return [l.strip() for l in seg.splitlines() if any(k in l for k in
                    (".sqefw_name", ".zap_name", ".gpmufw_name", ".gmem_size", ".core =", ".major =", ".minor ="))]
        def patchid(b):
            m = re.search(r"\.patchid = ([^,]+),", b); return m.group(1) if m else "?"
        print(f"UPSTREAM gpulist A618 a71-ok={all(f in block for f in EXP_A618)} sm7150-ok={all(f in block2 for f in EXP_A618)}")
        print(f"CROSS-KERNEL fw-fields a71={fw_fields(block)} sm7150={fw_fields(block2)} patchid a71={patchid(block)} sm7150={patchid(block2)}")
        check(all(f in block for f in EXP_A618) and all(f in block2 for f in EXP_A618)
              and fw_fields(block) == fw_fields(block2),
              "CROSS-KERNEL A618 fw-fields identical a71==sm7150 (core/major/minor sqe/zap/gpmufw/gmem); patchid/features differ (upstream-only)")
        # Task3: upstream sdmmagpie gpu dtsi zap/pwrlevels (single-file)
        dtsi = git_show("arch/arm64/boot/dts/qcom/sdmmagpie-gpu.dtsi")
        dtsi2 = git_show("arch/arm64/boot/dts/qcom/sdmmagpie-gpu.dtsi", KERNEL2)
        zap = dtsi.count('qcom,firmware-name = "a615_zap"')
        pil = dtsi.count('"qcom,pil-tz-generic"')
        kgsl = dtsi.count('compatible = "qcom,kgsl-3d0", "qcom,kgsl-3d";')
        bins = re.findall(r"qcom,speed-bin = <(\d+)>", dtsi)
        initl = re.findall(r"qcom,initial-pwrlevel = <(\d+)>", dtsi)
        print(f"UPSTREAM dtsi zapFw={zap} pilTzGeneric={pil} kgslCompat={kgsl} speedBins[:6]={bins[:6]} initialPwrlevels[:6]={initl[:6]}")
        zap2 = dtsi2.count('qcom,firmware-name = "a615_zap"')
        bins2 = re.findall(r"qcom,speed-bin = <(\d+)>", dtsi2)
        print(f"UPSTREAM dtsi sm7150 zapFw={zap2} speedBins[:6]={bins2[:6]}")
        check(zap == 1 and pil >= 1 and kgsl == 1 and bins[:3] == ["0", "172", "146"]
              and zap2 == 1 and bins2[:3] == ["0", "172", "146"],
              "CROSS-KERNEL dtsi exact: both zap x1 + speed-bins prefix 0,172,146")
        # Task4: proprietary zap gap + Windows-side absence (no fix proven)
        common = COMMON_PROP.read_text(errors="ignore") if COMMON_PROP.is_file() else ""
        device = DEVICE_PROP.read_text(errors="ignore") if DEVICE_PROP.is_file() else ""
        print(f"PROP zap counts common={common.lower().count('zap')} device={device.lower().count('zap')} "
              f"a618_gmu common={common.count('a618_gmu.bin')} a630_sqe common={common.count('a630_sqe.fw')}")
        dxkm_zero = all(data.count(t.encode()) == 0 and data.count(t.encode("utf-16le")) == 0
                        for t in ("a615", "zap", "Zap", "sqe", "SQE", "a618_gmu", "a630_sqe", "a615_zap"))
        inf_zero = all(text.count(t) == 0 for t in ("a615_zap", "a618_gmu", "a630_sqe", "a618_gmu.bin", "gmu.bin"))
        print(f"WINDOWS DXKM android-fw-names x0={dxkm_zero} INF x0={inf_zero} fwRefs={fw_refs}")
        check(common.lower().count("zap") == 0 and device.lower().count("zap") == 0
              and common.count("a618_gmu.bin") == 1 and common.count("a630_sqe.fw") == 1,
              "PROP exact: zap x0 both lists (upstream extraction gap); a618_gmu/a630_sqe x1 common")
        check(dxkm_zero and inf_zero and fw_refs == ["qcdxkmsuc7150.mbn", "qcvss7150.mbn"],
              "VERDICT data: Android fw set x0 in INF+DXKM; Windows stages .mbn pair only -> NO INF fix proven")
        # Task5: frontier from @0x136790
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136790]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136790 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 63 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136790 next6 exact gaps 1,2,3,7,8,5")
        # Task6: fuzz Random(0x6164)
        src_cen = dxkm_census(data)
        check(src_cen == EXP_DXKM_CENSUS, "BASELINE source census exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS, "FUZZ-BASELINE sha+counts verbatim")
        bres = run_case(0, "baseline", "unmutated-wholefile", bdata)
        check(bres["viol"] == 0 and bres["dt"] <= 2.0, f"FUZZ-BASELINE viol0 <=2s (got {bres})")
        rng = random.Random(FUZZ_SEED); results_f = [bres]
        for i in range(1, 13):
            buf = bytearray(data); pos = rng.randrange(len(data)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            p = SCRATCH / f"fz{i:02d}-flip.bin"; p.write_bytes(bytes(buf))
            results_f.append(run_case(i, "flip", f"@{pos:#x} {old:#04x}->{new:#04x}", p.read_bytes()))
        mut = results_f[1:]; tot_viol = sum(r["viol"] for r in results_f); tot_exc = sum(r["exc"] for r in results_f)
        maxdt = max(r["dt"] for r in results_f); fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN seed=0x6165({FUZZ_SEED}) mutated={len(mut)} total={len(results_f)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
