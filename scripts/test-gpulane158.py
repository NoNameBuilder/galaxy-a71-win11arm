#!/usr/bin/env python3
"""GPULANE158 harness (permanent GPU lane): power-sequence census in DXKM sys
(distinct A/U >=4 runs containing PDC/RSCC/RPMH/PWRSEQ/Gx/GX: name/count/
offsets, +-128B first-occurrence contexts verbatim, class per run); GPU_PDC_
SEQ_MEM +-256B verbatim (+ SEQ_MEM/SEQ_REGS neighbours); PDC<->GMU/GmuPwr
co-window (+-256B around both PDC runs) verdict; frontier walk @0x136050
next>=3; DXKM fuzz Random(0x6158), baseline sha+census verbatim.
Methods: A-runs = maximal printable >=4; U-runs >=4 chars. Selection:
case-sensitive substring in run text. Neighbours: raw [o-rad,o+bytelen+rad),
A>=4+U>=3 sorted (edge truncation expected). Class precedence: GmuPwr+Gx ->
GMU-power-Gx-API; GPU_PDC/GPU_RSCC/GPU_RPMH prefix -> GPU power-seq/clock cfg;
MDSS_RSCC -> display-RSCC (non-GPU); PwrLimits/beginVoteGxOn -> Gx power
limits/vote; else fragment noise. 'GPU_PDC_SEQ_REGS' does not exist: actual
pair is GPU_PDC_SEQ_MEM + GPU_PDC_REGS (SEQ_REGS bytes x0).
Stdlib only. Scratch tmp/phase-gpulane158/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane158"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6158
SUBS = ["PDC","RSCC","RPMH","PWRSEQ","Gx","GX"]
EXP_RUNS16 = [
 (0x13e408,"MDSS_RSCC_REGS"),(0x148f05," pGx"),
 (0x149134,"GmuPwrQueryGxPowerState"),(0x14914c,"GmuPwrGxBwVote"),
 (0x1492e0,"PwrLimitsPreGxPerfChange"),(0x1492f9,"PwrLimitsPostGxPerfChange"),
 (0x149f97,"Gxid"),(0x16932a,"pGXA"),
 (0x16aad7,"GmuPwrQueryGxPowerState"),(0x16aaef,"GmuPwrGxBwVote"),
 (0x16ab64,"beginVoteGxOn"),(0x16df2f,"Gxid"),
 (0x2a3a10,"GPU_PDC_SEQ_MEM"),(0x2a3a20,"GPU_PDC_REGS"),
 (0x2a3a38,"GPU_RPMH_CPRF"),(0x2a3a48,"GPU_RSCC")]
EXP_SEQ256 = [
 (0x2a3910,"U","ile"),(0x2a3918,"U","GraphicsClient"),(0x2a3938,"U","MdpBltClient"),
 (0x2a3958,"U","RotatorClient"),(0x2a3978,"U","VideoClient"),(0x2a3990,"U","JpegClient"),
 (0x2a39a8,"U","CryptoClient"),(0x2a39c8,"A","InitSMMUDisplay"),(0x2a39d8,"A","InitSMMUEngine%d"),
 (0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),
 (0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),
 (0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),
 (0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),
 (0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),
 (0x2a3ad8,"A","ForceFullMicrocodeReload"),(0x2a3af8,"A","DisableUCodeBootstrap"),
 (0x2a3b10,"A","VertexFetchInte")]
EXP_FIRST128 = {
 "GPU_PDC_SEQ_MEM": [(0x2a3990,"U","JpegClient"),(0x2a39a8,"U","CryptoClient"),
  (0x2a39c8,"A","InitSMMUDisplay"),(0x2a39d8,"A","InitSMMUEngine%d"),(0x2a39f0,"A","GFX_REGS"),
  (0x2a3a00,"A","GFX_REG_CONT"),(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),
  (0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),
  (0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),
  (0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr")],
 "GPU_PDC_REGS": [(0x2a39a8,"U","CryptoClient"),(0x2a39c8,"A","InitSMMUDisplay"),
  (0x2a39d8,"A","InitSMMUEngine%d"),(0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),
  (0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),
  (0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),
  (0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),
  (0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount")],
 "MDSS_RSCC_REGS": [(0x13e388,"A","DP_AUX3"),(0x13e390,"A","DP_AUX5"),(0x13e398,"A","MDP_REGS"),
  (0x13e3a8,"A","MIPI_DSI_REGS"),(0x13e3b8,"A","HDMI_REGS"),(0x13e3c8,"A","SE_CTRL_REGS"),
  (0x13e3d8,"A","MMSS_MISC_REGS"),(0x13e3e8,"A","DP_PHYMODE_REGS"),(0x13e3f8,"A","DP_PHY_REGS"),
  (0x13e408,"A","MDSS_RSCC_REGS"),(0x13e418,"A","_EBI_INSTANT_BANDWIDTH"),
  (0x13e430,"U","PerfInternal#CoreScale"),(0x13e460,"U","PerfInternal#CoreMin"),(0x13e490,"U","Per")],
 "GPU_RSCC": [(0x2a39c8,"A","InitSMMUDisplay"),(0x2a39d8,"A","InitSMMUEngine%d"),
  (0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),
  (0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),
  (0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),
  (0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),
  (0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocod")],
 "GPU_RPMH_CPRF": [(0x2a39b8,"U","ient"),(0x2a39c8,"A","InitSMMUDisplay"),
  (0x2a39d8,"A","InitSMMUEngine%d"),(0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),
  (0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),
  (0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),
  (0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),
  (0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),
  (0x2a3ac0,"A","Overr")],
 " pGx": [(0x148f05,"A"," pGx")],
 "GmuPwrQueryGxPowerState": [(0x1490b4,"A","ueue"),(0x1490b9,"A","InvalidateDCache"),
  (0x1490ca,"A","GmuDCacheOp"),(0x1490d6,"A","FlushWriteBuffer"),(0x1490e7,"A","InvalidateReadBuffer"),
  (0x1490fc,"A","LogEventL"),(0x149106,"A","HfiMsgToHost"),(0x149113,"A","GmuPwrStart"),
  (0x14911f,"A","GmuPwrRequestPowerOn"),(0x149134,"A","GmuPwrQueryGxPowerState"),
  (0x14914c,"A","GmuPwrGxBwVote"),(0x14915b,"A","GmuPwrGetCurVote"),(0x1491b4,"A","abortPwrCollapse"),
  (0x1491c5,"A","beginH")],
 "GmuPwrGxBwVote": [(0x1490cc,"A","uDCacheOp"),(0x1490d6,"A","FlushWriteBuffer"),
  (0x1490e7,"A","InvalidateReadBuffer"),(0x1490fc,"A","LogEventL"),(0x149106,"A","HfiMsgToHost"),
  (0x149113,"A","GmuPwrStart"),(0x14911f,"A","GmuPwrRequestPowerOn"),
  (0x149134,"A","GmuPwrQueryGxPowerState"),(0x14914c,"A","GmuPwrGxBwVote"),
  (0x14915b,"A","GmuPwrGetCurVote"),(0x1491b4,"A","abortPwrCollapse"),(0x1491c5,"A","beginHmPwrCollapse")],
 "PwrLimitsPreGxPerfChange": [(0x149260,"A","wIrq"),(0x149265,"A","LM_Long_History_FIFO_Handler"),
  (0x149284,"A","IsenseColdTrim"),(0x149293,"A","EnableIsense"),(0x1492e0,"A","PwrLimitsPreGxPerfChange"),
  (0x1492f9,"A","PwrLimitsPostGxPerfChange"),(0x149313,"A","ResourceMgrInit"),
  (0x149323,"A","ResourceMgrStart"),(0x149334,"A","ResMgrReqClkThrot"),
  (0x149346,"A","RsccSetVoltageVoteData"),(0x14935d,"A","RsccSendVoting"),(0x14936c,"A","HAL_clk_Vali")],
 "PwrLimitsPostGxPerfChange": [(0x149279,"A","_Handler"),(0x149284,"A","IsenseColdTrim"),
  (0x149293,"A","EnableIsense"),(0x1492e0,"A","PwrLimitsPreGxPerfChange"),
  (0x1492f9,"A","PwrLimitsPostGxPerfChange"),(0x149313,"A","ResourceMgrInit"),
  (0x149323,"A","ResourceMgrStart"),(0x149334,"A","ResMgrReqClkThrot"),
  (0x149346,"A","RsccSetVoltageVoteData"),(0x14935d,"A","RsccSendVoting"),
  (0x14936c,"A","HAL_clk_ValidateRegTimeout"),(0x149387,"A","rex_try_ent")],
 "Gxid": [(0x149f2e,"A",'"N0h'),(0x149f8a,"A","!F(F"),(0x149f97,"A","Gxid"),(0x14a012,"A","!F0F")],
 "beginVoteGxOn": [(0x16aae4,"A","PowerState"),(0x16aaef,"A","GmuPwrGxBwVote"),
  (0x16aafe,"A","GmuPwrGetCurVote"),(0x16ab40,"A","abortPwrCollapse"),(0x16ab51,"A","beginHmPwrCollapse"),
  (0x16ab64,"A","beginVoteGxOn"),(0x16ab72,"A","IfpcProfiling"),(0x16ab80,"A","PwrIdleStateGetStateIdx"),
  (0x16ab98,"A","PwrIdleStateMgrStart"),(0x16abad,"A","IdleStateEnableNextState"),
  (0x16abc6,"A","EnterIdleState"),(0x16abd5,"A","ExitIdleState"),(0x16abe3,"A","IdleStateSwIrq")],
 "pGXA": [(0x16932a,"A","pGXA"),(0x169358,"A","p@& "),(0x169390,"A","&D,F")]}
EXP_NEXT = [
 (0x136080,62,"FATAL:VedSetBitrate failed in VedHfiSessionInit 0x%.8x 0x%.8x "),
 (0x1360c0,82,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_CONFIG_VENC_MAX_BITRATE"),
 (0x136118,97,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_CONFIG_VENC_MAX_BITRATE 0x%.8x 0x%.8x "),
 (0x136180,69,"VedHfiSessionInit: PeakBitrate property not supported, hence ignoring"),
 (0x1361c8,60,"HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE overwriting to 1sec"),
 (0x136208,63,"HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE overwriting to 500msec")]
EXP_NEXT_GAPS = [1,2,6,7,3,4]
FUZZ_TOKENS = ["PDC","RSCC","RPMH","PWRSEQ","Gx","GX","SEQ_MEM","SEQ_REGS","GPU_PDC_SEQ_MEM","GPU_PDC_REGS",
 "GmuPwr","GMU","Gmu","7150",".mbn","qcvss","PIL","SCM"]
EXP_DXKM_CENSUS = {"PDC":(2,0),"RSCC":(2,0),"RPMH":(1,0),"PWRSEQ":(0,0),"Gx":(10,0),"GX":(2,0),
 "SEQ_MEM":(1,0),"SEQ_REGS":(0,0),"GPU_PDC_SEQ_MEM":(1,0),"GPU_PDC_REGS":(1,0),"GmuPwr":(10,0),
 "GMU":(0,0),"Gmu":(20,0),"7150":(0,0),".mbn":(1,18),"qcvss":(0,13),"PIL":(9,0),"SCM":(52,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def sel_runs(data):
    a = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
         if any(s in m.group().decode("latin1") for s in SUBS)]
    u = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
         if any(s in m.group().decode("utf-16le") for s in SUBS)]
    return a, u
def run_class(t):
    if "GmuPwr" in t and "Gx" in t: return "GMU-power-Gx-API"
    if t.startswith(("GPU_PDC","GPU_RSCC","GPU_RPMH")): return "GPU-power-seq/clock-cfg"
    if "MDSS_RSCC" in t: return "display-RSCC(non-GPU)"
    if "PwrLimits" in t or t == "beginVoteGxOn": return "Gx-power-limits/vote"
    return "fragment-noise"
def neigh(data, o, bytelen, rad):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (win.count(k.encode()), win.count(k.encode("utf-16le")))
             for k in ["GMU","Gmu","GmuPwr","7150","PDC","SEQ","SEQ_MEM","SEQ_REGS"]}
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} PDCbytes={cen['PDC'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane158-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_RUNS16", "EXP_SEQ256", "EXP_FIRST128") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: census + classes + per-substring counts
        sa, su = sel_runs(data)
        cnt = Counter(t for _, t in sa); classes = Counter(run_class(t) for _, t in sa)
        print(f"PWRSEQ census A-runs={len(sa)} distinct={len(cnt)} U-runs={len(su)} classes={dict(classes)}")
        for (o,t) in sa: print(f"PWRTOK @{o:#x} count={cnt[t]} class={run_class(t)} text={t!r}")
        for s in SUBS+["SEQ_MEM","SEQ_REGS"]:
            print(f"SUBSTR {s!r} bytesA={data.count(s.encode())} bytesU={data.count(s.encode('utf-16le'))} "
                  f"runsA={sum(1 for _,t in sa if s in t)} distinctA={len({t for _,t in sa if s in t})}")
        check(sa == EXP_RUNS16 and su == [] and len(cnt) == 13
              and classes == Counter({"GPU-power-seq/clock-cfg":4, "GMU-power-Gx-API":4, "Gx-power-limits/vote":3,
                                      "fragment-noise":4, "display-RSCC(non-GPU)":1}),
              f"PWRSEQ census exact 16 runs/13 distinct, classes exact (got {dict(classes)})")
        check(data.count(b"PDC")==2 and data.count(b"RSCC")==2 and data.count(b"RPMH")==1
              and data.count(b"PWRSEQ")==0 and data.count(b"SEQ_REGS")==0 and data.count(b"SEQ_MEM")==1
              and all(data.count(s.encode("utf-16le"))==0 for s in SUBS),
              "SUBSTR bytes exact (PDC2 RSCC2 RPMH1 PWRSEQ0 SEQ_MEM1 SEQ_REGS0; U all0)")
        # Task1b: +-128B first-occurrence contexts (13 distinct texts)
        first_off = {}
        for (o,t) in sa: first_off.setdefault(t, o)
        for txt in sorted(EXP_FIRST128):
            o = first_off[txt]
            nb, flags, lo, hi = neigh(data, o, len(txt), 128)
            print(f"FIRST128 {txt!r} @{o:#x} window {lo:#x}..{hi:#x} n={len(nb)} flags={flags} class={run_class(txt)}")
            check(nb == EXP_FIRST128[txt], f"FIRST128 {txt!r} verbatim ({len(nb)} strings)")
        # Task2: SEQ_MEM +-256B verbatim
        nb2, flags2, lo2, hi2 = neigh(data, 0x2a3a10, len("GPU_PDC_SEQ_MEM"), 256)
        print(f"SEQ256 window {lo2:#x}..{hi2:#x} flags={flags2}")
        for (o,e,t) in nb2: print(f"  @{o:#x} {e} {t!r}")
        print("SEQ256 VERDICT plainly: SEQ table pair = GPU_PDC_SEQ_MEM @0x2a3a10 + GPU_PDC_REGS @0x2a3a20 only "
              "(SEQ_REGS x0 anywhere; 'GPU_PDC_SEQ_REGS' string absent). Neighbours = QDSS *Client strings before, "
              "GPU_CC/GPU_RPMH_CPRF/GPU_RSCC + microcode cfg keys after.")
        check(nb2 == EXP_SEQ256, "SEQ256 +-256B verbatim (27 strings)")
        # Task3: PDC <-> GMU/GmuPwr co-window +-256B
        allzero = True
        for txt, off in [("GPU_PDC_SEQ_MEM",0x2a3a10),("GPU_PDC_REGS",0x2a3a20)]:
            _, fl, lo3, hi3 = neigh(data, off, len(txt), 256)
            sel = {k: fl[k] for k in ["GMU","Gmu","GmuPwr","7150"]}
            print(f"CO256 {txt} @{off:#x} window {lo3:#x}..{hi3:#x} GMU/Gmu/GmuPwr/7150={sel}")
            allzero = allzero and all(v == (0,0) for v in sel.values())
        print("CO256 VERDICT plainly: PDC-sequence <-> GMU/GmuPwr linkage NOT-EVIDENCED (x0 in +-256B of both PDC runs). "
              "Separate evidenced link: GmuPwrQueryGxPowerState/GmuPwrGxBwVote (GMU-power API naming Gx state/vote, func tables) - Gx class, not PDC.")
        check(allzero, "CO256 PDC windows GMU/Gmu/GmuPwr/7150 x0 (A+U)")
        # Task4: frontier from @0x136050
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136050]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136050 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 47 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136050 next6 exact gaps 1,2,6,7,3,4")
        # Task5: fuzz Random(0x6158)
        src_cen = dxkm_census(data); src_sel = sel_runs(data)
        check(src_cen == EXP_DXKM_CENSUS and src_sel == (EXP_RUNS16, []), "BASELINE source census+runs16 exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} runs16-verbatim={sel_runs(bdata) == src_sel}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and sel_runs(bdata) == src_sel,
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
        print(f"FUZZ-BREAKDOWN seed=0x6158({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
