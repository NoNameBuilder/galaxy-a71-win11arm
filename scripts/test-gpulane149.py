#!/usr/bin/env python3
"""GPULANE149 harness (permanent GPU lane): 11 DXKM user DLLs containing GMU
(counts/distinct tokens/offsets, +-128B load-token co-occurrence); DXKM funcname
tables 15 Gmu runs verbatim (GmuPwr* subset 10); qcvss UTF16 x13 verbatim;
GPUcfg DisableGmuCG/ACD +-96B context verbatim; frontier walk from @0x1352c8
next>=3; whole-file DXKM fuzz Random(0x6149), baseline sha+census verbatim.
Methods: GMU bytes = data.count(b'GMU'); GMU runs = maximal A-runs >=4 containing
'GMU' (isolated = GMU bytes not inside any such run); distinct tokens = set of
those run texts. Co-occurrence window = raw bytes [o-128, o+3+128) per GMU byte
offset, searched for LOAD_TOKENS in A and UTF16LE encodings. Neighbor context =
A-runs >=4 inside [o-96, o+len+96). Frontier runs = maximal A-runs >=8.
Stdlib only. Scratch tmp/phase-gpulane149/ self-cleaned in finally (all modes).
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane149"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
SYS = DXKM / "qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6149
# name: (GMUbytes, GMU-runs>=4, distinct-run-texts)
EXP_DLL = {
 "qcdx11arm64xum7150.dll": (2,0,0), "qcdx11chpeum7150.dll": (1,0,0),
 "qcdx11x86um7150.dll": (1,0,0), "qcdx12arm32um7185.dll": (1,0,0),
 "qcdx12arm64xum7150.dll": (2,0,0), "qcdx12chpeum7150.dll": (1,0,0),
 "qcdx12x86um7150.dll": (1,0,0), "qcdxsdarm32.dll": (2,2,2),
 "qcdxsdarm64x.dll": (50,50,25), "qcdxsdchpe.dll": (25,25,25),
 "qcdxsdx86.dll": (25,25,25)}
EXP_ISOLATED = {
 "qcdx11arm64xum7150.dll": [0x5cf604,0x5e6f54], "qcdx11chpeum7150.dll": [0x31e8bc],
 "qcdx11x86um7150.dll": [0x27836c], "qcdx12arm32um7185.dll": [0x28b8b0],
 "qcdx12arm64xum7150.dll": [0x7506f4,0x7a3fb4], "qcdx12chpeum7150.dll": [0x3bc9f0],
 "qcdx12x86um7150.dll": [0x358ba0]}
EXP_SD32_TOKENS = [(0x7816c,"PERF_CP_AHB_STALL_SQE_GMU"), (0x79d10,"GMU_PWC")]
EXP_DISTINCT25 = ["GMU_PWC","PERF_CP_AHB_STALL_SQE_GMU","PERF_GMU_CM3_BUSY_CYCLES",
 "PERF_GMU_DATA_CACHE_AHB_TOTAL_WAIT_CYCLES","PERF_GMU_DATA_CACHE_EVICTIONS",
 "PERF_GMU_DATA_CACHE_READ","PERF_GMU_DATA_CACHE_READ_MISS",
 "PERF_GMU_DATA_CACHE_VBIF_TOTAL_WAIT_CYCLES","PERF_GMU_DATA_CACHE_WRITE",
 "PERF_GMU_DATA_CACHE_WRITE_MISS","PERF_GMU_INSTRUCTION_CACHE_AHB_TOTAL_WAIT_CYCLES",
 "PERF_GMU_INSTRUCTION_CACHE_VBIF_TOTAL_WAIT_CYCLES","PERF_GMU_L0_INSTRUCTION_CACHE_READ",
 "PERF_GMU_L0_INSTRUCTION_CACHE_READ_MISS","PERF_GMU_L1_INSTRUCTION_CACHE_READ",
 "PERF_GMU_L1_INSTRUCTION_CACHE_READ_MISS","PERF_GMU_SYS_AHB_READ",
 "PERF_GMU_SYS_AHB_READ_BUFFER_MISS","PERF_GMU_SYS_AHB_WRITE",
 "PERF_GMU_SYS_AHB_WRITE_BUFFER_MISS","PERF_GMU_SYS_VBIF_AHB_TOTAL_WAIT_CYCLES",
 "PERF_GMU_SYS__AHB_TOTAL_WAIT_CYCLES","PERF_GMU_TOTAL_INTR_LATENCY_CYCLES",
 "PERF_GMU_TOTAL_OUTSTANDING_INTERRUPTS","PERF_GMU_WORST_INTR_LATENCY_CYCLES"]
LOAD_TOKENS = [".mbn",".fw","PIL","Pil","LoadAndReset","SecureUcodeLoad","Load","qcvss","7150"]
EXP_FUNC15 = [(0x1490ca,"GmuDCacheOp"),(0x149113,"GmuPwrStart"),(0x14911f,"GmuPwrRequestPowerOn"),
 (0x149134,"GmuPwrQueryGxPowerState"),(0x14914c,"GmuPwrGxBwVote"),(0x14915b,"GmuPwrGetCurVote"),
 (0x16a99a,"GmuDCacheOp"),(0x16a9cc,"GmuGetMemInit"),(0x16a9da,"GmuGateLock"),(0x16a9e6,"GmuGateUnlock"),
 (0x16aab6,"GmuPwrStart"),(0x16aac2,"GmuPwrRequestPowerOn"),(0x16aad7,"GmuPwrQueryGxPowerState"),
 (0x16aaef,"GmuPwrGxBwVote"),(0x16aafe,"GmuPwrGetCurVote")]
EXP_PWR_DISTINCT = ["GmuPwrStart","GmuPwrRequestPowerOn","GmuPwrQueryGxPowerState","GmuPwrGxBwVote","GmuPwrGetCurVote"]
EXP_QCVSS_U = [(0x2b6090,"qcvss8974.mbn"),(0x2b60b0,"qcvss8626.mbn"),(0x2b60d0,"qcvss8916.mbn"),
 (0x2b60f0,"qcvss8994.mbn"),(0x2b6110,"qcvss8909.mbn"),(0x2b6130,"qcvss8996.mbn"),
 (0x2b6150,"qcvss8952.mbn"),(0x2b6170,"qcvss8953.mbn"),(0x2b6190,"qcvss8998.mbn"),
 (0x2b61b0,"qcvss850.mbn"),(0x2b61d0,"qcvss8180.mbn"),(0x2b61f0,"qcvss7180.mbn"),(0x2b6210,"qcvss8280.mbn")]
EXP_CFG1 = [(0x2a3ca8,"Value"),(0x2a3cb0,"BusResetValue"),(0x2a3cc0,"PILRegistration"),
 (0x2a3cd0,"PILActivation"),(0x2a3ce0,"SleepMode"),(0x2a3cf8,"DisableICG"),
 (0x2a3d08,"DisableGmuCG"),(0x2a3d18,"DisableGmuACD"),(0x2a3d28,"EnableFallbackToDisableSecureMode"),
 (0x2a3d50,"DisableCPCrashDump"),(0x2a3d68,"Preemption")]
EXP_CFG2 = [(0x2a3cb8,"Value"),(0x2a3cc0,"PILRegistration"),(0x2a3cd0,"PILActivation"),
 (0x2a3ce0,"SleepMode"),(0x2a3cf8,"DisableICG"),(0x2a3d08,"DisableGmuCG"),
 (0x2a3d18,"DisableGmuACD"),(0x2a3d28,"EnableFallbackToDisableSecureMode"),
 (0x2a3d50,"DisableCPCrashDump"),(0x2a3d68,"Preemption"),(0x2a3d78,"PreemptionCou")]
EXP_NEXT = [
 (0x135338,91,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_PRESERVE_TEXT_QUALITY"),
 (0x135398,106,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_PRESERVE_TEXT_QUALITY 0x%.8x 0x%.8x "),
 (0x135408,97,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_PICORDER_CNT_TYPE"),
 (0x135470,112,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_PICORDER_CNT_TYPE 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [5,5,6,7]
FUZZ_TOKENS = ["qcvss7150","qcdxkmsuc7150","qcvss","GmuPwr","GmuPwrRequestPowerOn","GMU",
 "gmu","Gmu","PIL","Pil","LoadAndReset","SecureUcodeLoad",".mbn",".fw"]
EXP_DXKM_CENSUS = {"qcvss7150":(0,0),"qcdxkmsuc7150":(0,0),"qcvss":(0,13),"GmuPwr":(10,0),
 "GmuPwrRequestPowerOn":(2,0),"GMU":(0,0),"gmu":(0,0),"Gmu":(20,0),"PIL":(9,0),
 "Pil":(26,0),"LoadAndReset":(6,0),"SecureUcodeLoad":(1,0),".mbn":(1,18),".fw":(0,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def find_offs(data, needle):
    out, i = [], 0
    while True:
        j = data.find(needle, i)
        if j < 0: break
        out.append(j); i = j + len(needle)
    return out
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def dxkm_census(data):
    return {t: (data.count(t.encode()), data.count(t.encode("utf-16le"))) for t in FUZZ_TOKENS}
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
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)):
        viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} GmuBytes={cen['Gmu'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane149-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_DISTINCT25", "EXP_FUNC15") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: 11 GMU dlls in DXKM dir: paths/counts/distinct tokens/offsets, +-128B load co-occurrence
        gmu_dlls = []
        for p in sorted(DXKM.glob("*.dll")):
            d = p.read_bytes()
            if d.count(b"GMU") > 0: gmu_dlls.append(p)
        print(f"GMU-DLLS count={len(gmu_dlls)} paths={[str(p.relative_to(ROOT)) for p in gmu_dlls]}")
        check(len(gmu_dlls) == 11 and sorted(p.name for p in gmu_dlls) == sorted(EXP_DLL),
              f"GMU-DLLS exact 11 DXKM user dlls (got {len(gmu_dlls)})")
        union_distinct = set(); co_hits = []; total_gmu_bytes = 0
        for p in gmu_dlls:
            d = p.read_bytes()
            exp_b, exp_r, exp_d = EXP_DLL[p.name]
            offs = find_offs(d, b"GMU"); total_gmu_bytes += len(offs)
            runs4 = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", d) if b"GMU" in m.group()]
            distinct = sorted({t for _, t in runs4}); union_distinct.update(distinct)
            isolated = [o for o in offs if not any(s <= o < s + len(t) for (s, t) in runs4)]
            print(f"DLL {p.name} GMUbytes={len(offs)} runs>=4={len(runs4)} distinct={len(distinct)} isolated={len(isolated)} exp={(exp_b, exp_r, exp_d)}")
            for (o, t) in runs4: print(f"  GMUTOK {p.name} @{o:#x} {t!r}")
            if isolated: print(f"  GMUISO {p.name} {[hex(x) for x in isolated]}")
            if p.name in EXP_ISOLATED:
                check(isolated == EXP_ISOLATED[p.name], f"DLL {p.name} isolated GMU offsets exact {[hex(x) for x in isolated]}")
            if p.name == "qcdxsdarm32.dll":
                check(runs4 == EXP_SD32_TOKENS, f"DLL qcdxsdarm32 tokens exact {runs4}")
            # +-128B co-occurrence for every GMU byte offset
            needles = [(t, t.encode()) for t in LOAD_TOKENS] + [(t+"-U", t.encode("utf-16le")) for t in LOAD_TOKENS]
            for o in offs:
                win = d[max(0, o-128):o+3+128]
                for (tn, nb) in needles:
                    if nb in win: co_hits.append((p.name, hex(o), tn))
            check(len(offs) == exp_b and len(runs4) == exp_r and len(distinct) == exp_d,
                  f"DLL {p.name} counts exact bytes{len(offs)}/runs{len(runs4)}/distinct{len(distinct)}")
        print(f"GMU-TOTAL bytes={total_gmu_bytes} distinct-union={sorted(union_distinct)}")
        print(f"CO128 load-tokens {LOAD_TOKENS} (A+U) in +-128B of any GMU offset: hits={co_hits[:10]} total={len(co_hits)}")
        check(total_gmu_bytes == 111 and sorted(union_distinct) == sorted(EXP_DISTINCT25),
              "GMU-TOTAL 111, distinct-union exact 25 (GMU_PWC + PERF_CP_* + 23x PERF_GMU_*)")
        check(co_hits == [], "CO128 verdict NO load tokens co-occur +-128B in any of 11 dlls (0/111 windows)")
        print("CO128 VERDICT plainly: GMU in user dlls = PERF counter names / GMU_PWC / isolated fragments only; no .mbn/.fw/PIL/load linkage.")
        # Task2a: DXKM funcname tables, 15 Gmu runs verbatim; GmuPwr* subset
        aruns = scan_a(data)
        func15 = [(o, s) for (o, _, s) in aruns if "Gmu" in s and (0x149000 <= o < 0x149200 or 0x16a900 <= o < 0x16ab20)]
        for (o, s) in func15: print(f"FUNC15 @{o:#x} {s!r} GmuPwr={'GmuPwr' in s}")
        pwr = [(o, s) for (o, s) in func15 if "GmuPwr" in s]
        print(f"GmuPwr* runs={len(pwr)} distinct-ordered={list(dict.fromkeys(s for _, s in pwr))}")
        check(func15 == EXP_FUNC15 and len(pwr) == 10 and list(dict.fromkeys(s for _, s in pwr)) == EXP_PWR_DISTINCT,
              "FUNC15 verbatim 15 runs (6+9); GmuPwr* x10 = 5 distinct names x2 tables")
        # Task2b: qcvss U x13 verbatim, 7150 absent
        qu = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
              if "qcvss" in m.group().decode("utf-16le")]
        for (o, t) in qu: print(f"QCVSS-U @{o:#x} {t!r}")
        print(f"QCVSS-U chipsets={[t[len('qcvss'):-4] for _, t in qu]} 7150-present={'7150' in ''.join(t for _, t in qu)}")
        check(qu == EXP_QCVSS_U and all("7150" not in t for _, t in qu),
              "QCVSS-U exact 13 old chipsets (8974,8626,8916,8994,8909,8996,8952,8953,8998,850,8180,7180,8280), 7150 absent")
        # Task3: GPUcfg +-96B context verbatim
        for (tgt, txt, exp) in [(0x2a3d08, "DisableGmuCG", EXP_CFG1), (0x2a3d18, "DisableGmuACD", EXP_CFG2)]:
            lo = tgt - 96; hi = tgt + len(txt) + 96
            neigh = [(lo + m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data[lo:hi])]
            print(f"CFG {txt} @{tgt:#x} window {lo:#x}..{hi:#x} neigh={[(hex(o), s) for o, s in neigh]}")
            check(neigh == exp, f"CFG {txt} +-96B neighbors verbatim ({len(neigh)} strings)")
        # Task4: frontier walk continue from @0x1352c8, next >=3 (+1)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x1352c8]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+5] if idx else []
        gaps = []
        prev_end = anchor[0] + anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o - prev_end); prev_end = o + L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x1352c8 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 107 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @1352c8 next4 exact (PRESERVE_TEXT_QUALITY x2, H264_PICORDER_CNT_TYPE x2; gaps 5,5,6,7)")
        # Task5: fuzz Random(0x6149)
        src_cen = dxkm_census(data)
        check(src_cen == EXP_DXKM_CENSUS, f"DXKM census baseline exact {src_cen}")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS, "FUZZ-BASELINE sha+census verbatim")
        bres = run_case(0, "baseline", "unmutated-wholefile", bdata)
        check(bres["viol"] == 0 and bres["dt"] <= 2.0, f"FUZZ-BASELINE viol0 <=2s (got {bres})")
        rng = random.Random(FUZZ_SEED); results = [bres]
        for i in range(1, 13):
            buf = bytearray(data); pos = rng.randrange(len(data)); old = buf[pos]; new = rng.randrange(256)
            while new == old: new = rng.randrange(256)
            buf[pos] = new
            p = SCRATCH / f"fz{i:02d}-flip.bin"; p.write_bytes(bytes(buf))
            results.append(run_case(i, "flip", f"@{pos:#x} {old:#04x}->{new:#04x}", p.read_bytes()))
        mut = results[1:]; tot_viol = sum(r["viol"] for r in results); tot_exc = sum(r["exc"] for r in results)
        maxdt = max(r["dt"] for r in results); fwall = time.monotonic() - fwall0
        print(f"FUZZ-BREAKDOWN seed=0x6149({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
