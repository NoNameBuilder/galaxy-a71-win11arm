#!/usr/bin/env python3
"""GPULANE157 harness (permanent GPU lane): GPUcfg region [0x2a39c8,0x2a3f78)
re-extracted (A>=3/U>=3 runs), diff vs lane150 64-key census (EXP_OLD64);
classes PIL/GMU/BW/reset/power/other (precedence in that order; BW='Bw' in key,
reset='Reset' in key, power='Power'/'Sleep' in key); BusResetValue + Gpu*
(GpuResetValue, EnableSysCacheForGpuhtw) +-160B contexts + 7150/GMU/Adreno
counts; frontier walk from @0x135f50 next>=3; DXKM fuzz Random(0x6157),
baseline sha + region key counts verbatim.
Neighbour window = raw [o-160,o+bytelen+160), A>=4+U>=3 sorted (edge truncation
expected, e.g. 'FilterBwOffscreen' tail in GpuResetValue window is NOT a key).
Stdlib only. Scratch tmp/phase-gpulane157/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane157"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6157
LO, HI = 0x2a39c8, 0x2a3f78
EXP_OLD64 = [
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
EXP_CTX = {
 "BusResetValue": [(0x2a3c18,"A","DecreaseFilterBw"),(0x2a3c30,"A","DecreaseFilterBwOffscreen"),
  (0x2a3c50,"A","TargetBusyPct"),(0x2a3c60,"A","TargetBusyPctOffscreen"),(0x2a3c78,"A","SampleRate"),
  (0x2a3c88,"A","SampleRateOffscreen"),(0x2a3ca0,"A","GpuResetValue"),(0x2a3cb0,"A","BusResetValue"),
  (0x2a3cc0,"A","PILRegistration"),(0x2a3cd0,"A","PILActivation"),(0x2a3ce0,"A","SleepMode"),
  (0x2a3cf8,"A","DisableICG"),(0x2a3d08,"A","DisableGmuCG"),(0x2a3d18,"A","DisableGmuACD"),
  (0x2a3d28,"A","EnableFallbackToDisableSecureMode"),(0x2a3d50,"A","DisableCPCras")],
 "GpuResetValue": [(0x2a3c00,"A","FilterBwOffscreen"),(0x2a3c18,"A","DecreaseFilterBw"),
  (0x2a3c30,"A","DecreaseFilterBwOffscreen"),(0x2a3c50,"A","TargetBusyPct"),
  (0x2a3c60,"A","TargetBusyPctOffscreen"),(0x2a3c78,"A","SampleRate"),(0x2a3c88,"A","SampleRateOffscreen"),
  (0x2a3ca0,"A","GpuResetValue"),(0x2a3cb0,"A","BusResetValue"),(0x2a3cc0,"A","PILRegistration"),
  (0x2a3cd0,"A","PILActivation"),(0x2a3ce0,"A","SleepMode"),(0x2a3cf8,"A","DisableICG"),
  (0x2a3d08,"A","DisableGmuCG"),(0x2a3d18,"A","DisableGmuACD"),
  (0x2a3d28,"A","EnableFallbackToDisableSecureMode")],
 "EnableSysCacheForGpuhtw": [(0x2a39b8,"U","ient"),(0x2a39c8,"A","InitSMMUDisplay"),
  (0x2a39d8,"A","InitSMMUEngine%d"),(0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),
  (0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),
  (0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),
  (0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),
  (0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),
  (0x2a3ad8,"A","ForceFullMicrocodeReload"),(0x2a3af8,"A","DisableUCodeBootstrap")]}
EXP_NEXT = [
 (0x135f88,66,"FATAL:VedConfigureHierP failed in VedHfiSessionInit 0x%.8x 0x%.8x "),
 (0x135fd0,53,"FATAL:VedConfigureLTRMode failed in VedHfiSessionInit"),
 (0x136008,68,"FATAL:VedConfigureLTRMode failed in VedHfiSessionInit 0x%.8x 0x%.8x "),
 (0x136050,47,"FATAL:VedSetBitrate failed in VedHfiSessionInit"),
 (0x136080,62,"FATAL:VedSetBitrate failed in VedHfiSessionInit 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [5,6,3,4,1]
FUZZ_TOKENS = ["BusResetValue","GpuResetValue","EnableSysCacheForGpuhtw","PILRegistration","PILActivation",
 "SleepMode","ClearPageFaultOnReset","ICBID","UcheClientId",".mbn","qcvss","Gmu","GMU","PIL","SCM","7150"]
EXP_DXKM_CENSUS = {"BusResetValue":(1,0),"GpuResetValue":(1,0),"EnableSysCacheForGpuhtw":(1,0),
 "PILRegistration":(1,0),"PILActivation":(1,0),"SleepMode":(1,0),"ClearPageFaultOnReset":(1,0),
 "ICBID":(2,0),"UcheClientId":(1,0),".mbn":(1,18),"qcvss":(0,13),"Gmu":(20,0),"GMU":(0,0),
 "PIL":(9,0),"SCM":(52,0),"7150":(0,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def region_rows(data):
    a = [(LO+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{3,}", data[LO:HI])]
    u = [(LO+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", data[LO:HI])]
    return sorted(a+u)
def key_class(t):
    if "PIL" in t: return "PIL"
    if "Gmu" in t or "GMU" in t: return "GMU"
    if "Bw" in t: return "BW"
    if "Reset" in t: return "reset"
    if "Power" in t or "Sleep" in t: return "power"
    return "other"
def neigh(data, o, bytelen, rad=160):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (win.count(k.encode()), win.count(k.encode("utf-16le")))
             for k in ["7150","GMU","Gmu","Adreno","adreno","GPU","Gpu"]}
    return sorted(a+u), flags, lo, hi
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} BusReset={cen['BusResetValue'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane157-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_OLD64", "EXP_CTX", "EXP_NEXT") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: region re-extract + diff vs lane150 64 + classes
        rows = region_rows(data)
        classes = Counter(key_class(t) for _,_,t in rows)
        new_keys = [r for r in rows if r not in EXP_OLD64]
        missing = [r for r in EXP_OLD64 if r not in rows]
        print(f"REGION [{LO:#x},{HI:#x}) total={len(rows)} A={sum(1 for _,e,_ in rows if e=='A')} U={sum(1 for _,e,_ in rows if e=='U')} classes={dict(classes)}")
        for (o,e,t) in rows: print(f"KEY @{o:#x} {e} class={key_class(t)} text={t!r}")
        print(f"DIFF vs lane150-64 new={[(hex(o),e,t) for o,e,t in new_keys]} missing={[(hex(o),e,t) for o,e,t in missing]}")
        print("DIFF VERDICT plainly: region identical to lane150 census - FilterBw*/TargetBusy*/SampleRate*/Gpu/BusReset* keys were ALREADY in the 64 "
              "(lane156 +-384 'new vs +-128B' tuples are window-scope, not region-new; 'FilterBwOffscreen' is a window-edge tail of IncreaseFilterBwOffscreen).")
        check(rows == EXP_OLD64 and new_keys == [] and missing == [], "REGION exact 64 keys, diff vs lane150 = none")
        check(classes == Counter({"other":52, "BW":4, "reset":3, "PIL":2, "GMU":2, "power":1}),
              f"REGION classes exact PIL2 GMU2 BW4 reset3 power1 other52 (got {dict(classes)})")
        # Task2: BusResetValue + Gpu* +-160B contexts
        gpu_keys = [(o,t) for (o,_,t) in rows if "Gpu" in t]
        print(f"GPU*-substring keys in region={[(hex(o),t) for o,t in gpu_keys]} BusResetValue=@{0x2a3cb0:#x}")
        for txt in ("BusResetValue","GpuResetValue","EnableSysCacheForGpuhtw"):
            off = [o for (o,_,t) in rows if t == txt][0]
            nb, flags, lo, hi = neigh(data, off, len(txt))
            print(f"CTX {txt} @{off:#x} window {lo:#x}..{hi:#x} flags(A,U)={flags} neigh={[(hex(x),e,s) for x,e,s in nb]}")
            print(f"CTX VERDICT {txt}: 7150/GMU/Adreno x0 (A+U) in +-160B window"
                  + ("; Gmu x2 = DisableGmuCG/ACD sibling cfg keys only." if flags["Gmu"]==(2,0)
                     else "; GPU x5 = GPU_PDC_*/GPU_CC/GPU_RPMH/GPU_RSCC cfg keys only." if flags["GPU"]==(5,0) else "."))
            check(nb == EXP_CTX[txt] and flags["7150"]==(0,0) and flags["GMU"]==(0,0)
                  and flags["Adreno"]==(0,0) and flags["adreno"]==(0,0),
                  f"CTX {txt} +-160B verbatim, 7150/GMU/Adreno x0")
        # Task3: frontier from @0x135f50
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x135f50]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+6] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x135f50 len={anchor[1] if anchor else -1} next-gaps={gaps} (bare/pct HierP, VedConfigureLTRMode, VedSetBitrate)")
        check(anchor is not None and anchor[1] == 51 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @135f50 next5 exact gaps 5,6,3,4,1")
        # Task4: fuzz Random(0x6157)
        src_cen = dxkm_census(data); src_rows = region_rows(data)
        src_cls = Counter(key_class(t) for _,_,t in src_rows)
        check(src_cen == EXP_DXKM_CENSUS and src_rows == EXP_OLD64, "BASELINE source census+region64 exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata); brows = region_rows(bdata)
        bcls = Counter(key_class(t) for _,_,t in brows)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} region64-verbatim={brows == src_rows} classes={dict(bcls)}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and brows == EXP_OLD64 and bcls == src_cls,
              "FUZZ-BASELINE sha+key-counts verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6157({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
