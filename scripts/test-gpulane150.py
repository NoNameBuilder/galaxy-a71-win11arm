#!/usr/bin/env python3
"""GPULANE150 harness (permanent GPU lane): GPUcfg key-table census in measured
region [0x2a39c8,0x2a3f78) holding PILRegistration/PILActivation (all A-runs>=3 /
U-runs>=3chars verbatim+offsets, classes PIL/GMU/Venus-VED/other); whole-DXKM
PIL* tokens (all 8 case-variant byte counts A+U, distinct >=4 runs with PIL/Pil,
offsets, per-token verdict; +-128B context for PILRegistration/PILActivation);
frontier walk from @0x135470 next>=3; whole-file DXKM fuzz Random(0x6150).
Region bounds measured: start 0x2a39c8 InitSMMUDisplay = first aligned cfg slot
after QDSS registry-path run @0x2a3890; end 0x2a3f78 Width = first panel-override
U string (exclusive; last included mx.lvl @0x2a3f70). Classify cfg key: contains
'PIL' -> PIL-related; elif contains 'Gmu'/'GMU' -> GMU-related; elif contains
'Ved'/'VED'/'Venus' -> Venus/VED-related; else other. PIL-token verdict: cfg pair
= generic GPUcfg keys (Venus-PIL and GPU/GMU-PIL-load NOT-EVIDENCED per token);
runs with VedPil/IOCTL_PIL/hPilInterface = Venus PIL evidenced.
Stdlib only. Scratch tmp/phase-gpulane150/ self-cleaned in finally (all modes).
Seed: --seed flips sha prefix in a tmp copy of this script -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, itertools, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane150"
DXKM = ROOT / "vendor/drivers/Drivers/Graphics/DXKM"
SYS = DXKM / "qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6150
CFG_LO, CFG_HI = 0x2a39c8, 0x2a3f78
EXP_CFG = [
 (0x2a39c8,"A","InitSMMUDisplay"),(0x2a39d8,"A","InitSMMUEngine%d"),(0x2a39f0,"A","GFX_REGS"),
 (0x2a3a00,"A","GFX_REG_CONT"),(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),
 (0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),
 (0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),
 (0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount"),
 (0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),(0x2a3ad8,"A","ForceFullMicrocodeReload"),
 (0x2a3af8,"A","DisableUCodeBootstrap"),(0x2a3b10,"A","VertexFetchInterruptsActive"),
 (0x2a3b30,"A","EnableTrash"),(0x2a3b40,"A","FlushTLBOnEverySubmit"),(0x2a3b68,"U","Offset"),
 (0x2a3b78,"U","Address"),(0x2a3b98,"A","DCVS\\%s"),(0x2a3ba0,"A","AlgMaxClampPstate"),
 (0x2a3bb8,"A","AlgMinClampPstate"),(0x2a3bd0,"A","UseDefaultModel"),(0x2a3be0,"A","IncreaseFilterBw"),
 (0x2a3bf8,"A","IncreaseFilterBwOffscreen"),(0x2a3c18,"A","DecreaseFilterBw"),
 (0x2a3c30,"A","DecreaseFilterBwOffscreen"),(0x2a3c50,"A","TargetBusyPct"),
 (0x2a3c60,"A","TargetBusyPctOffscreen"),(0x2a3c78,"A","SampleRate"),(0x2a3c88,"A","SampleRateOffscreen"),
 (0x2a3ca0,"A","GpuResetValue"),(0x2a3cb0,"A","BusResetValue"),(0x2a3cc0,"A","PILRegistration"),
 (0x2a3cd0,"A","PILActivation"),(0x2a3ce0,"A","SleepMode"),(0x2a3cf0,"A","A6x"),
 (0x2a3cf8,"A","DisableICG"),(0x2a3d08,"A","DisableGmuCG"),(0x2a3d18,"A","DisableGmuACD"),
 (0x2a3d28,"A","EnableFallbackToDisableSecureMode"),(0x2a3d50,"A","DisableCPCrashDump"),
 (0x2a3d68,"A","Preemption"),(0x2a3d78,"A","PreemptionCounter"),(0x2a3d90,"A","UcheClientId"),
 (0x2a3da0,"A","ClearPageFaultOnReset"),(0x2a3db8,"A","ICBID_MASTER_GFX3D"),(0x2a3dd0,"A","ICBID_SLAVE_EBI1"),
 (0x2a3de8,"U","GraphicsClientRegisterConfig"),(0x2a3e28,"U","qcdxkmsuc850.mbn"),
 (0x2a3e50,"U","qcdxkmsuc8180.mbn"),(0x2a3e78,"U","qcdxkmsuc7180.mbn"),(0x2a3ea0,"U","qcdxkmsuc8280.mbn"),
 (0x2a3ec8,"A","SecureUcodeLoad"),(0x2a3ed8,"A","SecureUcodeAuthenticate"),
 (0x2a3eee,"U","e\\Callback\\PEPLTVRGFXRestrictionCB"),(0x2a3f38,"U","\\Device\\QCOM_PEPDriver"),
 (0x2a3f68,"A","gfx.lvl"),(0x2a3f70,"A","mx.lvl")]
EXP_PIL27 = [
 (0x12c460,"FATAL:UnregisterInterfaceCb hPilInterface failed in VedStopEngine"),
 (0x12c4a8,"FATAL:UnregisterInterfaceCb hPilInterface failed in VedStopEngine 0x%.8x 0x%.8x "),
 (0x130d98,"FATAL:RegisterInterfaceCb failed for hPilInterface in VedInitHibernation"),
 (0x130de8,"FATAL:RegisterInterfaceCb failed for hPilInterface in VedInitHibernation 0x%.8x 0x%.8x "),
 (0x130e48,"FATAL:ActivateInterfaceCb failed for hPilInterface in VedInitHibernation"),
 (0x130e98,"FATAL:ActivateInterfaceCb failed for hPilInterface in VedInitHibernation 0x%.8x 0x%.8x "),
 (0x2a3cc0,"PILRegistration"),(0x2a3cd0,"PILActivation"),
 (0x2a7028,"FATAL:RegisterInterfaceCb failed for hPilInterface in VedStartEngine"),
 (0x2a7070,"FATAL:RegisterInterfaceCb failed for hPilInterface in VedStartEngine 0x%.8x 0x%.8x "),
 (0x2a70c8,"FATAL:ActivateInterfaceCb failed for hPilInterface in VedStartEngine"),
 (0x2a7110,"FATAL:ActivateInterfaceCb failed for hPilInterface in VedStartEngine 0x%.8x 0x%.8x "),
 (0x2ad1c8,"FATAL:VedPilLoad failed in VedPilLoadAndReset"),
 (0x2ad1f8,"FATAL:VedPilLoad failed in VedPilLoadAndReset 0x%.8x 0x%.8x "),
 (0x2ad238,"FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset"),
 (0x2ad280,"FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset 0x%.8x 0x%.8x "),
 (0x2ad498,"Calling IOCTL_PIL_TZ_LOAD_IMAGE"),
 (0x2ad568,"FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad"),
 (0x2ad5a0,"FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad 0x%.8x 0x%.8x "),
 (0x2ad5e8,"FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload"),
 (0x2ad620,"FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload 0x%.8x 0x%.8x "),
 (0x2adee8,"FATAL:VedPilLoadAndReset failed in VedInitVideoCore"),
 (0x2adf20,"FATAL:VedPilLoadAndReset failed in VedInitVideoCore 0x%.8x 0x%.8x "),
 (0x2ae708,"FATAL:VedPilUnload failed in VedDeInitVideoCore"),
 (0x2ae738,"FATAL:VedPilUnload failed in VedDeInitVideoCore 0x%.8x 0x%.8x "),
 (0x2aeda0,"FATAL:Unregister hPilInterface failed in VedDeInitHibernation"),
 (0x2aede0,"FATAL:Unregister hPilInterface failed in VedDeInitHibernation 0x%.8x 0x%.8x ")]
EXP_PILCTX = {
 "PILRegistration": [(0x2a3c40,"Offscreen"),(0x2a3c50,"TargetBusyPct"),(0x2a3c60,"TargetBusyPctOffscreen"),
  (0x2a3c78,"SampleRate"),(0x2a3c88,"SampleRateOffscreen"),(0x2a3ca0,"GpuResetValue"),
  (0x2a3cb0,"BusResetValue"),(0x2a3cc0,"PILRegistration"),(0x2a3cd0,"PILActivation"),
  (0x2a3ce0,"SleepMode"),(0x2a3cf8,"DisableICG"),(0x2a3d08,"DisableGmuCG"),
  (0x2a3d18,"DisableGmuACD"),(0x2a3d28,"EnableFallbackToDisableSecureMode")],
 "PILActivation": [(0x2a3c50,"TargetBusyPct"),(0x2a3c60,"TargetBusyPctOffscreen"),
  (0x2a3c78,"SampleRate"),(0x2a3c88,"SampleRateOffscreen"),(0x2a3ca0,"GpuResetValue"),
  (0x2a3cb0,"BusResetValue"),(0x2a3cc0,"PILRegistration"),(0x2a3cd0,"PILActivation"),
  (0x2a3ce0,"SleepMode"),(0x2a3cf8,"DisableICG"),(0x2a3d08,"DisableGmuCG"),
  (0x2a3d18,"DisableGmuACD"),(0x2a3d28,"EnableFallbackToDisableSecureMode"),(0x2a3d50,"DisableCPCras")]}
EXP_NEXT = [
 (0x1354e8,95,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_GENERATE_AUDNAL"),
 (0x135548,110,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_GENERATE_AUDNAL 0x%.8x 0x%.8x "),
 (0x1355b8,91,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_NAL_SVC_EXT"),
 (0x135618,106,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_NAL_SVC_EXT 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [8,1,2,5]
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
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def cfg_rows(data):
    a = [(CFG_LO+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{3,}", data[CFG_LO:CFG_HI])]
    u = [(CFG_LO+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", data[CFG_LO:CFG_HI])]
    return sorted(a+u)
def cfg_class(t):
    if "PIL" in t: return "PIL-related"
    if "Gmu" in t or "GMU" in t: return "GMU-related"
    if "Ved" in t or "VED" in t or "Venus" in t: return "Venus/VED-related"
    return "other"
def pil_hits(data):
    return [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
            if "PIL" in m.group().decode("latin1") or "Pil" in m.group().decode("latin1")]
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
            flipped = SCRATCH / "test-gpulane150-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_PIL27", "EXP_CFG") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: GPUcfg region census
        rows = cfg_rows(data)
        classes = Counter(cfg_class(t) for _,_,t in rows)
        print(f"CFG-REGION bounds=[{CFG_LO:#x},{CFG_HI:#x}) start=InitSMMUDisplay end-excl=Width(panel U) rows={len(rows)} A={sum(1 for _,e,_ in rows if e=='A')} U={sum(1 for _,e,_ in rows if e=='U')} classes={dict(classes)}")
        for (o, e, t) in rows: print(f"CFGKEY @{o:#x} {e} class={cfg_class(t)} text={t!r}")
        check(rows == EXP_CFG and len(rows) == 64, f"CFG-REGION verbatim 64 keys (got {len(rows)})")
        check(classes == Counter({"other":60, "PIL-related":2, "GMU-related":2}),
              f"CFG classes exact PIL2 GMU2 Venus/VED0 other60 (got {dict(classes)})")
        # Task2a: PIL case-variant byte counts A+U, isolated pil offset
        print("PIL-CASEVARIANTS bytes (A,U):")
        exp_var = {"PIL":9,"Pil":26,"pil":1}
        ok_var = True
        for combo in itertools.product("Pp","Ii","Ll"):
            t = "".join(combo); a = data.count(t.encode()); u = data.count(t.encode("utf-16le"))
            print(f"  {t!r} A={a} U={u}")
            ok_var = ok_var and (a, u) == (exp_var.get(t, 0), 0)
        pil_low_off = data.find(b"pil")
        ci_only = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
                   if "pil" in m.group().decode("latin1").lower() and "PIL" not in m.group().decode("latin1") and "Pil" not in m.group().decode("latin1")]
        print(f"  lowercase 'pil' isolated byte-offset={pil_low_off:#x} runs>=4-caseinsensitive-only={ci_only}")
        check(ok_var and pil_low_off == 0xb41a0 and ci_only == [],
              "PIL case-variants exact (PIL9 Pil26 pil1-isolated@0xb41a0, rest0, U all0)")
        # Task2b: distinct PIL/Pil runs verbatim + per-token verdict
        hits = pil_hits(data)
        print(f"PIL-RUNS>=4 count={len(hits)} distinct={len({t for _,t in hits})}")
        n_venus = n_cfg = 0
        for (o, t) in hits:
            if t in ("PILRegistration", "PILActivation"):
                verdict = "GENERIC-GPUcfg-key: Venus-PIL NOT-EVIDENCED; GPU/GMU-PIL-load NOT-EVIDENCED"
                n_cfg += 1
            elif "VedPil" in t or "IOCTL_PIL" in t or "hPilInterface" in t:
                verdict = "Venus/Ved-PIL evidenced (VedPil/IOCTL_PIL/hPilInterface in Ved* fn)"
                n_venus += 1
            else:
                verdict = "other"
            print(f"PILTOK @{o:#x} verdict={verdict} text={t!r}")
        check(hits == EXP_PIL27 and len({t for _,t in hits}) == 27 and n_venus == 25 and n_cfg == 2,
              f"PIL tokens exact 27 distinct (25 Venus evidenced, 2 cfg-generic; got venus{n_venus} cfg{n_cfg})")
        # Task2c: +-128B context for PILRegistration/PILActivation
        for txt, tgt in [("PILRegistration", 0x2a3cc0), ("PILActivation", 0x2a3cd0)]:
            lo = tgt - 128; hi = tgt + len(txt) + 128; win = data[lo:hi]
            neigh = [(lo+m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
            flags = {k: (k.encode() in win) for k in ["Ved","VED","Venus","Gmu","GMU",".mbn","IOCTL_PIL","LoadAndReset","SecureUcode","qcvss","7150"]}
            print(f"PILCTX {txt} @{tgt:#x} window {lo:#x}..{hi:#x} flags={flags} neigh={[(hex(o),s) for o,s in neigh]}")
            print(f"PILCTX VERDICT {txt}: generic GPUcfg key; Venus-PIL NOT-EVIDENCED and GPU/GMU-PIL-load NOT-EVIDENCED "
                  f"(Gmu cfg keys in window = sibling table keys only, flags Gmu={flags['Gmu']}, load/mbn/Ved tokens all absent).")
            check(neigh == EXP_PILCTX[txt] and not any(flags[k] for k in ["Ved","VED","Venus","GMU",".mbn","IOCTL_PIL","LoadAndReset","SecureUcode","qcvss","7150"]) and flags["Gmu"],
                  f"PILCTX {txt} +-128B verbatim, no Ved/load/mbn tokens (Gmu sibling-keys only)")
        # Task3: frontier walk from @0x135470
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x135470]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+5] if idx else []
        gaps = []; prev_end = anchor[0] + anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o - prev_end); prev_end = o + L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x135470 len={anchor[1] if anchor else -1} next-gaps={gaps} (bare/pct pairs: GENERATE_AUDNAL bare+pct, NAL_SVC_EXT bare+pct)")
        check(anchor is not None and anchor[1] == 112 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @135470 next4 exact bare/pct pairs (gaps 8,1,2,5)")
        # Task4: fuzz Random(0x6150), baseline sha + census + key counts verbatim
        src_cen = dxkm_census(data); src_cfg = cfg_rows(data); src_pil = pil_hits(data)
        check(src_cen == EXP_DXKM_CENSUS and src_cfg == EXP_CFG and src_pil == EXP_PIL27,
              "BASELINE source census+cfg64+pil27 exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        bcfg = cfg_rows(bdata); bpil = pil_hits(bdata)
        bcls = Counter(cfg_class(t) for _,_,t in bcfg)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} cfg64-verbatim={bcfg == src_cfg} classes={dict(bcls)} pil27-verbatim={bpil == src_pil}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and bcfg == EXP_CFG and bpil == EXP_PIL27
              and bcls == Counter({"other":60, "PIL-related":2, "GMU-related":2}),
              "FUZZ-BASELINE sha+census+key-counts verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6150({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
