#!/usr/bin/env python3
"""GPULANE156 harness (permanent GPU lane): QDSS window +-512B around
GraphicsClient @0x2a3918 (U+A runs verbatim, *Client list order, GPU/GMU/
Adreno/7150 client verdict); UcheClientId runs +-192B + Uche* census; ICBID
+-384B wide neighbours vs lane155 +-128B (new keys only); frontier walk from
@0x135dd8 next>=3; DXKM fuzz Random(0x6156), baseline sha+tokens verbatim.
Methods: A-runs>=4, U-runs>=4 chars (neighbours U>=3). Neighbour window = raw
[o-rad,o+bytelen+rad), A>=4+U>=3 sorted (edge truncation expected). Client
list = U runs in window ending 'Client', offset order. ICBID-wide-new = wide
neighbour tuples not in lane155 +-128B tuple set (EXP_NARROW128 below).
Stdlib only. Scratch tmp/phase-gpulane156/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane156"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6156
EXP_QDSS = [
 (0x2a3718,"U","ath"),(0x2a3720,"U","\\REGISTRY\\MACHINE\\SYSTEM\\CurrentControlSet\\services\\qcqdss\\Parameters"),
 (0x2a37b0,"U","Miniport\\QDSS"),(0x2a37d0,"A","EtrBufferSize"),(0x2a37e0,"A","EtrFileSinkSize"),
 (0x2a37f0,"A","DisableCaptureOnPostmortem"),(0x2a3810,"A","RestartTraceAfterCapture"),
 (0x2a3830,"A","RestartTraceAfterPostmortem"),(0x2a3858,"U","ETM"),(0x2a3860,"U","STM"),
 (0x2a3868,"U","STMHW"),(0x2a3878,"U","STMSW"),(0x2a3888,"U","GFX"),
 (0x2a3890,"A","\\REGISTRY\\MACHINE\\Software\\QCOM\\Drivers\\DxKMD\\Miniport\\QDSS"),
 (0x2a38d0,"U","SinkType"),(0x2a38e8,"U","ETB"),(0x2a38f0,"U","ETRMemory"),(0x2a3908,"U","ETRFile"),
 (0x2a3918,"U","GraphicsClient"),(0x2a3938,"U","MdpBltClient"),(0x2a3958,"U","RotatorClient"),
 (0x2a3978,"U","VideoClient"),(0x2a3990,"U","JpegClient"),(0x2a39a8,"U","CryptoClient"),
 (0x2a39c8,"A","InitSMMUDisplay"),(0x2a39d8,"A","InitSMMUEngine%d"),(0x2a39f0,"A","GFX_REGS"),
 (0x2a3a00,"A","GFX_REG_CONT"),(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),
 (0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),
 (0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),
 (0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount"),
 (0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),(0x2a3ad8,"A","ForceFullMicrocodeReload"),
 (0x2a3af8,"A","DisableUCodeBootstrap"),(0x2a3b10,"A","VertexFetchInterruptsActive"),(0x2a3b30,"A","Enab")]
EXP_CLIENTS = ["GraphicsClient","MdpBltClient","RotatorClient","VideoClient","JpegClient","CryptoClient"]
EXP_UCHE_NEIGH = [
 (0x2a3cd0,"A","PILActivation"),(0x2a3ce0,"A","SleepMode"),(0x2a3cf8,"A","DisableICG"),
 (0x2a3d08,"A","DisableGmuCG"),(0x2a3d18,"A","DisableGmuACD"),
 (0x2a3d28,"A","EnableFallbackToDisableSecureMode"),(0x2a3d50,"A","DisableCPCrashDump"),
 (0x2a3d68,"A","Preemption"),(0x2a3d78,"A","PreemptionCounter"),(0x2a3d90,"A","UcheClientId"),
 (0x2a3da0,"A","ClearPageFaultOnReset"),(0x2a3db8,"A","ICBID_MASTER_GFX3D"),
 (0x2a3dd0,"A","ICBID_SLAVE_EBI1"),(0x2a3de8,"U","GraphicsClientRegisterConfig"),
 (0x2a3e28,"U","qcdxkmsuc850.mbn"),(0x2a3e50,"U","qcdxkm")]
EXP_NARROW128 = [
 (0x2a3d38,"A","DisableSecureMode"),(0x2a3d50,"A","DisableCPCrashDump"),
 (0x2a3d68,"A","Preemption"),(0x2a3d78,"A","PreemptionCounter"),
 (0x2a3d90,"A","UcheClientId"),(0x2a3da0,"A","ClearPageFaultOnReset"),
 (0x2a3db8,"A","ICBID_MASTER_GFX3D"),(0x2a3dd0,"A","ICBID_SLAVE_EBI1"),
 (0x2a3de8,"U","GraphicsClientRegisterConfig"),(0x2a3e28,"U","qcdxkmsuc850.mbn")]
EXP_WIDE384 = [
 (0x2a3c38,"A","FilterBwOffscreen"),(0x2a3c50,"A","TargetBusyPct"),
 (0x2a3c60,"A","TargetBusyPctOffscreen"),(0x2a3c78,"A","SampleRate"),
 (0x2a3c88,"A","SampleRateOffscreen"),(0x2a3ca0,"A","GpuResetValue"),
 (0x2a3cb0,"A","BusResetValue"),(0x2a3cc0,"A","PILRegistration"),(0x2a3cd0,"A","PILActivation"),
 (0x2a3ce0,"A","SleepMode"),(0x2a3cf8,"A","DisableICG"),(0x2a3d08,"A","DisableGmuCG"),
 (0x2a3d18,"A","DisableGmuACD"),(0x2a3d28,"A","EnableFallbackToDisableSecureMode"),
 (0x2a3d50,"A","DisableCPCrashDump"),(0x2a3d68,"A","Preemption"),(0x2a3d78,"A","PreemptionCounter"),
 (0x2a3d90,"A","UcheClientId"),(0x2a3da0,"A","ClearPageFaultOnReset"),
 (0x2a3db8,"A","ICBID_MASTER_GFX3D"),(0x2a3dd0,"A","ICBID_SLAVE_EBI1"),
 (0x2a3de8,"U","GraphicsClientRegisterConfig"),(0x2a3e28,"U","qcdxkmsuc850.mbn"),
 (0x2a3e50,"U","qcdxkmsuc8180.mbn"),(0x2a3e78,"U","qcdxkmsuc7180.mbn"),
 (0x2a3ea0,"U","qcdxkmsuc8280.mbn"),(0x2a3ec8,"A","SecureUcodeLoad"),
 (0x2a3ed8,"A","SecureUcodeAuthenticate"),(0x2a3eee,"U","e\\Callback\\PEPLTVRGFXRestrictionCB"),
 (0x2a3f38,"U","\\Device\\Q")]
EXP_NEXT = [
 (0x135e00,94,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_HIER_P_MAX_NUM_ENH_LAYER"),
 (0x135e60,109,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_HIER_P_MAX_NUM_ENH_LAYER 0x%.8x 0x%.8x "),
 (0x135ed0,54,"FATAL:VedConfigureHybridHP failed in VedHfiSessionInit"),
 (0x135f08,69,"FATAL:VedConfigureHybridHP failed in VedHfiSessionInit 0x%.8x 0x%.8x "),
 (0x135f50,51,"FATAL:VedConfigureHierP failed in VedHfiSessionInit"),
 (0x135f88,66,"FATAL:VedConfigureHierP failed in VedHfiSessionInit 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [8,2,3,2,3,5]
FUZZ_TOKENS = ["Uche","UcheClientId","ICBID","GraphicsClient","GraphicsClientRegisterConfig","GPU",
 "7150","GMU","Gmu","Adreno",".mbn","qcvss","PIL","Pil","SCM","SecureUcodeLoad"]
EXP_DXKM_CENSUS = {"Uche":(1,0),"UcheClientId":(1,0),"ICBID":(2,0),"GraphicsClient":(0,2),
 "GraphicsClientRegisterConfig":(0,1),"GPU":(11,2),"7150":(0,0),"GMU":(0,0),"Gmu":(20,0),
 "Adreno":(1,1),".mbn":(1,18),"qcvss":(0,13),"PIL":(9,0),"Pil":(26,0),"SCM":(52,0),
 "SecureUcodeLoad":(1,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def neigh(data, o, bytelen, rad):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (win.count(k.encode()), win.count(k.encode("utf-16le")))
             for k in ["7150","GMU","Gmu","Adreno","adreno","GPU","Graphics","Uche","Client"]}
    return sorted(a+u), flags, lo, hi
def uche_runs(data):
    a = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
         if "Uche" in m.group().decode("latin1")]
    u = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
         if "Uche" in m.group().decode("utf-16le")]
    return a, u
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
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)): viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} UcheBytes={cen['Uche'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane156-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_QDSS", "EXP_UCHE_NEIGH", "EXP_WIDE384") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: QDSS +-512B around GraphicsClient
        nb, flags, lo, hi = neigh(data, 0x2a3918, 28, 512)
        clients = [t for (_,e,t) in nb if e == "U" and t.endswith("Client")]
        gpu_keys = [(hex(o),t) for (o,e,t) in nb if "GPU" in t]
        print(f"QDSS window {lo:#x}..{hi:#x} runs={len(nb)} flags(A,U)={flags}")
        for (o,e,t) in nb: print(f"  @{o:#x} {e} {t!r}")
        print(f"QDSS CLIENT-LIST order={clients}")
        print(f"QDSS GPU-named runs in window={gpu_keys}")
        print("QDSS VERDICT plainly: *Client list has no GPU/GMU/Adreno/7150 client name (7150/GMU/Adreno x0 in window); "
              "GPU bytes x5 A are later GPUcfg keys (GPU_PDC_*/GPU_CC/GPU_RPMH_CPRF/GPU_RSCC @0x2a3a10..48), not QDSS clients.")
        check(nb == EXP_QDSS and clients == EXP_CLIENTS and flags["7150"]==(0,0) and flags["GMU"]==(0,0)
              and flags["Gmu"]==(0,0) and flags["Adreno"]==(0,0) and flags["GPU"]==(5,0),
              "QDSS +-512B verbatim 45 runs, client list exact, GPU-client none")
        # Task2: UcheClientId +-192B + census
        ua, uu = uche_runs(data)
        sub = Counter()
        for (_,t) in ua+uu:
            for m in re.finditer(r"Uche[A-Za-z]*", t): sub[m.group()] += 1
        print(f"UCHE census A={[(hex(o),t) for o,t in ua]} U={uu} substrings={dict(sub)}")
        nb2, flags2, lo2, hi2 = neigh(data, ua[0][0], len(ua[0][1]), 192)
        print(f"UCHE window {lo2:#x}..{hi2:#x} flags(A,U)={flags2}")
        for (o,e,t) in nb2: print(f"  @{o:#x} {e} {t!r}")
        print("UCHE VERDICT plainly: sole Uche token = cfg key UcheClientId between PreemptionCounter and ClearPageFaultOnReset/ICBID_*; "
              "no other Uche* token in DXKM (bounded census x1). Gmu x2 in window = DisableGmuCG/ACD sibling keys only.")
        check(ua == [(0x2a3d90,"UcheClientId")] and uu == [] and dict(sub) == {"UcheClientId":1}
              and nb2 == EXP_UCHE_NEIGH and flags2["7150"]==(0,0) and flags2["Adreno"]==(0,0),
              "Uche exact x1, +-192B verbatim (16 strings)")
        # Task3: ICBID +-384B wide vs lane155 +-128B new keys
        nb3, flags3, lo3, hi3 = neigh(data, 0x2a3db8, 18, 384)
        new_keys = [(hex(o),e,t) for (o,e,t) in nb3 if (o,e,t) not in EXP_NARROW128]
        print(f"ICBID-WIDE window {lo3:#x}..{hi3:#x} runs={len(nb3)} flags(A,U)={flags3}")
        print(f"ICBID-WIDE new-vs-+128B keys-only ({len(new_keys)})={new_keys}")
        check(nb3 == EXP_WIDE384 and len(new_keys) == 21,
              "ICBID +-384B verbatim 30 runs; new keys vs +-128B = 21 tuples")
        # Task4: frontier from @0x135dd8
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x135dd8]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x135dd8 len={anchor[1] if anchor else -1} next-gaps={gaps} (bare/pct HIER_P, VedConfigureHybridHP, VedConfigureHierP)")
        check(anchor is not None and anchor[1] == 32 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @135dd8 next6 exact gaps 8,2,3,2,3,5")
        # Task5: fuzz Random(0x6156)
        src_cen = dxkm_census(data); src_uche = uche_runs(data)
        check(src_cen == EXP_DXKM_CENSUS and src_uche == ([(0x2a3d90,"UcheClientId")], []),
              "BASELINE source census+Uche exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} uche-verbatim={uche_runs(bdata) == src_uche}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and uche_runs(bdata) == src_uche,
              "FUZZ-BASELINE sha+token-census verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6156({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
