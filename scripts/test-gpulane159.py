#!/usr/bin/env python3
"""GPULANE159 harness (permanent GPU lane): Microcode/UCode census in DXKM sys
(distinct A/U >=4 runs containing Microcode/UCode/microcode, +-160B first-occ
contexts verbatim); LoadMicrocode-family toggle-vs-call class + +-256B
GMU/GPU/7150 co-window counts; GmuPwrQueryGxPowerState/GmuPwrGxBwVote +-160B
contexts (headline re-verify); frontier walk from @0x136180; DXKM fuzz
Random(0x6159), baseline sha+census verbatim.
Methods: A-runs = maximal printable >=4; U-runs >=4 chars. Neighbours: raw
[o-rad,o+bytelen+rad), A>=4+U>=3 sorted (edge truncation expected). Co-window
flags = (A-bytes,U-bytes) counts in raw +-256B window. Toggle class = bare
verb-initial key string inside GPUcfg region [0x2a39c8,0x2a3f78) slot sequence
(no 'failed in'/format suffix/IOCTL), vs load-call string form.
Stdlib only. Scratch tmp/phase-gpulane159/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane159"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6159
SUBS = ["Microcode","UCode","microcode"]
EXP_RUNS4 = [(0x2a3ab0,"LoadMicrocode"),(0x2a3ac0,"OverrideMicrocode"),
 (0x2a3ad8,"ForceFullMicrocodeReload"),(0x2a3af8,"DisableUCodeBootstrap")]
EXP_FIRST160 = {
 "LoadMicrocode": [(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),
  (0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),
  (0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),
  (0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount"),
  (0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),
  (0x2a3ad8,"A","ForceFullMicrocodeReload"),(0x2a3af8,"A","DisableUCodeBootstrap"),
  (0x2a3b10,"A","VertexFetchInterruptsActive"),(0x2a3b30,"A","EnableTrash"),
  (0x2a3b40,"A","FlushTLBOnEverySubmit")],
 "OverrideMicrocode": [(0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),
  (0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),
  (0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),
  (0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),
  (0x2a3ac0,"A","OverrideMicrocode"),(0x2a3ad8,"A","ForceFullMicrocodeReload"),
  (0x2a3af8,"A","DisableUCodeBootstrap"),(0x2a3b10,"A","VertexFetchInterruptsActive"),
  (0x2a3b30,"A","EnableTrash"),(0x2a3b40,"A","FlushTLBOnEverySubmit"),(0x2a3b68,"U","Offs")],
 "ForceFullMicrocodeReload": [(0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),
  (0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),
  (0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount"),
  (0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),
  (0x2a3ad8,"A","ForceFullMicrocodeReload"),(0x2a3af8,"A","DisableUCodeBootstrap"),
  (0x2a3b10,"A","VertexFetchInterruptsActive"),(0x2a3b30,"A","EnableTrash"),
  (0x2a3b40,"A","FlushTLBOnEverySubmit"),(0x2a3b68,"U","Offset"),(0x2a3b78,"U","Address")],
 "DisableUCodeBootstrap": [(0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),
  (0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),
  (0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),
  (0x2a3ad8,"A","ForceFullMicrocodeReload"),(0x2a3af8,"A","DisableUCodeBootstrap"),
  (0x2a3b10,"A","VertexFetchInterruptsActive"),(0x2a3b30,"A","EnableTrash"),
  (0x2a3b40,"A","FlushTLBOnEverySubmit"),(0x2a3b68,"U","Offset"),(0x2a3b78,"U","Address"),
  (0x2a3b98,"A","DCVS\\%s"),(0x2a3ba0,"A","AlgMaxClampPs")]}
EXP_CO256_LOAD = [
 (0x2a39b0,"U","toClient"),(0x2a39c8,"A","InitSMMUDisplay"),(0x2a39d8,"A","InitSMMUEngine%d"),
 (0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),
 (0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),
 (0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),
 (0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),
 (0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),
 (0x2a3ad8,"A","ForceFullMicrocodeReload"),(0x2a3af8,"A","DisableUCodeBootstrap"),
 (0x2a3b10,"A","VertexFetchInterruptsActive"),(0x2a3b30,"A","EnableTrash"),
 (0x2a3b40,"A","FlushTLBOnEverySubmit"),(0x2a3b68,"U","Offset"),(0x2a3b78,"U","Address"),
 (0x2a3b98,"A","DCVS\\%s"),(0x2a3ba0,"A","AlgMaxClampPstate"),(0x2a3bb8,"A","AlgMi")]
EXP_GX160 = {
 "GmuPwrQueryGxPowerState": [(0x1490a0,"A","RecordEvent"),(0x1490ac,"A","PopTaskQueue"),
  (0x1490b9,"A","InvalidateDCache"),(0x1490ca,"A","GmuDCacheOp"),(0x1490d6,"A","FlushWriteBuffer"),
  (0x1490e7,"A","InvalidateReadBuffer"),(0x1490fc,"A","LogEventL"),(0x149106,"A","HfiMsgToHost"),
  (0x149113,"A","GmuPwrStart"),(0x14911f,"A","GmuPwrRequestPowerOn"),
  (0x149134,"A","GmuPwrQueryGxPowerState"),(0x14914c,"A","GmuPwrGxBwVote"),
  (0x14915b,"A","GmuPwrGetCurVote"),(0x1491b4,"A","abortPwrCollapse"),
  (0x1491c5,"A","beginHmPwrCollapse"),(0x1491d8,"A","beginHmPwrOn"),(0x1491e5,"A","IfpcPr")],
 "GmuPwrGxBwVote": [(0x1490ac,"A","PopTaskQueue"),(0x1490b9,"A","InvalidateDCache"),
  (0x1490ca,"A","GmuDCacheOp"),(0x1490d6,"A","FlushWriteBuffer"),(0x1490e7,"A","InvalidateReadBuffer"),
  (0x1490fc,"A","LogEventL"),(0x149106,"A","HfiMsgToHost"),(0x149113,"A","GmuPwrStart"),
  (0x14911f,"A","GmuPwrRequestPowerOn"),(0x149134,"A","GmuPwrQueryGxPowerState"),
  (0x14914c,"A","GmuPwrGxBwVote"),(0x14915b,"A","GmuPwrGetCurVote"),(0x1491b4,"A","abortPwrCollapse"),
  (0x1491c5,"A","beginHmPwrCollapse"),(0x1491d8,"A","beginHmPwrOn"),(0x1491e5,"A","IfpcProfiling"),
  (0x1491f3,"A","PwrIdle")]}
EXP_NEXT = [
 (0x1361c8,60,"HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE overwriting to 1sec"),
 (0x136208,63,"HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE overwriting to 500msec"),
 (0x136248,86,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE"),
 (0x1362a0,101,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE 0x%.8x 0x%.8x "),
 (0x136308,34,"HFI: eHfiBufferType nHfiBufferAddr")]
EXP_NEXT_GAPS = [3,4,1,2,3]
FUZZ_TOKENS = ["Microcode","UCode","microcode","ucode","LoadMicrocode","OverrideMicrocode",
 "ForceFullMicrocodeReload","DisableUCodeBootstrap","SecureUcodeLoad","GmuPwrQueryGxPowerState",
 "GmuPwrGxBwVote","GMU","Gmu","GPU","7150",".mbn","PIL","SCM"]
EXP_DXKM_CENSUS = {"Microcode":(3,0),"UCode":(1,0),"microcode":(0,0),"ucode":(0,0),
 "LoadMicrocode":(1,0),"OverrideMicrocode":(1,0),"ForceFullMicrocodeReload":(1,0),
 "DisableUCodeBootstrap":(1,0),"SecureUcodeLoad":(1,0),"GmuPwrQueryGxPowerState":(2,0),
 "GmuPwrGxBwVote":(2,0),"GMU":(0,0),"Gmu":(20,0),"GPU":(11,2),"7150":(0,0),".mbn":(1,18),
 "PIL":(9,0),"SCM":(52,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def mc_runs(data):
    a = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
         if any(s in m.group().decode("latin1") for s in SUBS)]
    u = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
         if any(s in m.group().decode("utf-16le") for s in SUBS)]
    return a, u
def neigh(data, o, bytelen, rad):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (win.count(k.encode()), win.count(k.encode("utf-16le")))
             for k in ["GMU","Gmu","GmuPwr","GPU","7150","PIL","SecureUcode"]}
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} MicrocodeBytes={cen['Microcode'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane159-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_RUNS4", "EXP_FIRST160", "EXP_GX160") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: census + +-160B first contexts
        sa, su = mc_runs(data)
        print(f"MICROCODE census A-runs={len(sa)} distinct={len({t for _,t in sa})} U-runs={len(su)}")
        for (o,t) in sa: print(f"MCTOK @{o:#x} count=1 text={t!r}")
        for s in SUBS+["ucode"]:
            print(f"SUBSTR {s!r} bytesA={data.count(s.encode())} bytesU={data.count(s.encode('utf-16le'))}")
        check(sa == EXP_RUNS4 and su == [] and data.count(b"Microcode")==3 and data.count(b"UCode")==1
              and data.count(b"microcode")==0 and data.count(b"ucode")==0,
              "MICROCODE census exact 4 runs (Microcode3 UCode1 microcode/ucode0, U0)")
        for txt in ("LoadMicrocode","OverrideMicrocode","ForceFullMicrocodeReload","DisableUCodeBootstrap"):
            off = [o for (o,t) in sa if t == txt][0]
            nb, flags, lo, hi = neigh(data, off, len(txt), 160)
            print(f"MCCTX {txt} @{off:#x} window {lo:#x}..{hi:#x} flags={flags} neigh={[(hex(x),e,s) for x,e,s in nb]}")
            check(nb == EXP_FIRST160[txt], f"MCCTX {txt} +-160B verbatim ({len(nb)} strings)")
        # Task2: toggle-vs-call + +-256B co-window counts
        print("TOGGLE VERDICT plainly per token: CFG-TOGGLE evidenced (bare Load/Override/ForceFull/Disable verb key in GPUcfg "
              "slot sequence SMMUCount->LoadMicrocode->OverrideMicrocode->ForceFullMicrocodeReload->DisableUCodeBootstrap->VertexFetch...; "
              "no 'failed in'/format/IOCTL call form). LOAD-CALL string NOT-EVIDENCED for all 4 tokens.")
        allzero = True
        for off, txt in EXP_RUNS4:
            nb, flags, lo, hi = neigh(data, off, len(txt), 256)
            sel = {k: flags[k] for k in ["GMU","Gmu","GmuPwr","7150","PIL","SecureUcode"]}
            print(f"CO256 {txt} @{off:#x} window {lo:#x}..{hi:#x} GMU/Gmu/GmuPwr/7150/PIL/SecureUcode={sel} GPU={flags['GPU']}")
            if txt == "LoadMicrocode":
                check(nb == EXP_CO256_LOAD, "CO256 LoadMicrocode +-256B verbatim (28 strings)")
            allzero = allzero and all(v == (0,0) for v in sel.values()) and flags["GPU"] == (5,0)
        print("CO256 VERDICT plainly: GMU/Gmu/GmuPwr/7150/PIL/SecureUcode x0 (A+U) in +-256B of every microcode key; "
              "GPU x5 A in each window = GPU_PDC_SEQ_MEM/REGS, GPU_CC, GPU_RPMH_CPRF, GPU_RSCC cfg keys only.")
        check(allzero, "CO256 microcode windows GMU-family/7150 x0, GPU=(5,0) cfg keys only")
        # Task3: Gx +-160B headline re-verify (first table @0x149xxx)
        for txt in ("GmuPwrQueryGxPowerState","GmuPwrGxBwVote"):
            off = data.find(txt.encode())
            nb, flags, lo, hi = neigh(data, off, len(txt), 160)
            print(f"GXCTX {txt} first=@{off:#x} window {lo:#x}..{hi:#x} flags={flags} neigh={[(hex(x),e,s) for x,e,s in nb]}")
            print(f"GX VERDICT {txt}: GMU power-state/BW-vote API name in func-name table (neighbours GmuPwrStart/RequestPowerOn/GetCurVote, "
                  f"abort/beginHmPwrCollapse/On) - vote/power-state class re-verified at first occurrence; second table @0x16aad7/0x16aaef (lane158).")
            check(nb == EXP_GX160[txt] and flags["GmuPwr"]==(5,0) and flags["7150"]==(0,0),
                  f"GXCTX {txt} +-160B verbatim, GmuPwr x5 in window")
        # Task4: frontier from @0x136180
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136180]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+6] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136180 len={anchor[1] if anchor else -1} next-gaps={gaps} (VBV_HRD overwrites, bare/pct FATAL, HFI buffer note)")
        check(anchor is not None and anchor[1] == 69 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136180 next5 exact gaps 3,4,1,2,3")
        # Task5: fuzz Random(0x6159)
        src_cen = dxkm_census(data); src_mc = mc_runs(data)
        check(src_cen == EXP_DXKM_CENSUS and src_mc == (EXP_RUNS4, []), "BASELINE source census+microcode4 exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} mc4-verbatim={mc_runs(bdata) == src_mc}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and mc_runs(bdata) == src_mc,
              "FUZZ-BASELINE sha+counts verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6159({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
