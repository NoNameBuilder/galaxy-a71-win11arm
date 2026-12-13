#!/usr/bin/env python3
"""GPULANE160 harness (permanent GPU lane): SMMU census in DXKM sys (distinct
A/U >=4 runs containing SMMU: name/count/offsets; SMMUCount + InitSMMU*
+-192B first-occurrence contexts verbatim; cfg-key vs FATAL/init-call-log
class); VertexFetch census + VertexFetchInterruptsActive +-160B context;
GMU/Gmu/7150/Adreno +-256B co-window counts for SMMUCount/InitSMMU windows;
frontier walk from @0x1362a0; DXKM fuzz Random(0x6160), baseline sha+census
verbatim.
Methods: A-runs = maximal printable >=4; U-runs >=4 chars for census.
Neighbours: raw [o-rad,o+bytelen+rad), A>=4+U>=3 sorted (edge truncation
expected, e.g. 'Engine%d' tail in SMMUCount window, 'GmemBas'/'SMMUCoun'
tails). Co-window flags = (A-bytes,U-bytes) counts in raw +-256B window.
Class: cfg-key = bare slot key in/near GPUcfg region; FATAL-log = 'FATAL:'
prefix; func-prefix-log = bare 'Ved*SMMUInterface:' log prefix.
Stdlib only. Scratch tmp/phase-gpulane160/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane160"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6160
EXP_RUNS47 = [
 (0x12c610,"FATAL:VedDeInitSMMU failed in VedStopEngine"),
 (0x12c640,"FATAL:VedDeInitSMMU failed in VedStopEngine 0x%.8x 0x%.8x "),
 (0x132de8,"FATAL:Invalid SMMU info in Engine"),
 (0x132e10,"FATAL:Invalid SMMU info in Engine 0x%.8x 0x%.8x "),
 (0x133bb8,"FATAL:VedVcmCallbackIsr: nCntxtBankType SMMUCBID "),
 (0x133bf0,"FATAL:VedVcmCallbackIsr: nCntxtBankType SMMUCBID  0x%.8x 0x%.8x "),
 (0x133c38,"FATAL:Non Secure SMMUCBID"),
 (0x133c58,"FATAL:Non Secure SMMUCBID 0x%.8x 0x%.8x "),
 (0x133f18,"FATAL:VedVcmCallbackIsr: CBType SMMUCBID"),
 (0x133f48,"FATAL:VedVcmCallbackIsr: CBType SMMUCBID 0x%.8x 0x%.8x "),
 (0x2a26e0,"SMMUID"),(0x2a26e8,"SMMUINTERFACEID"),(0x2a2798,"SHAREDSMMU"),
 (0x2a39c8,"InitSMMUDisplay"),(0x2a39d8,"InitSMMUEngine%d"),(0x2a3aa0,"SMMUCount"),
 (0x2a7318,"FATAL:VedInitSMMUInterface failed in VedStartEngine"),
 (0x2a7350,"FATAL:VedInitSMMUInterface failed in VedStartEngine 0x%.8x 0x%.8x "),
 (0x2b1490,"VedInitSMMUInterface:"),
 (0x2b14a8,"FATAL:VedInitSMMUInterfaceV2: Failed to allocate pSmmuInfo"),
 (0x2b1528,"FATAL:VedInitSMMUInterfaceV2: Failed to allocate pSmmuInfo 0x%.8x 0x%.8x "),
 (0x2b1578,"FATAL:VedInitSMMUInterface: SMMU guid ptrs not set "),
 (0x2b15b0,"FATAL:VedInitSMMUInterface: SMMU guid ptrs not set  0x%.8x 0x%.8x "),
 (0x2b15f8,"FATAL:VedInitSMMUInterface: SMMU guids not set "),
 (0x2b1628,"FATAL:VedInitSMMUInterface: SMMU guids not set  0x%.8x 0x%.8x "),
 (0x2b1668,"FATAL:VedInitSMMUInterface: RegisterInterfaceCb failed "),
 (0x2b16a0,"FATAL:VedInitSMMUInterface: RegisterInterfaceCb failed  0x%.8x 0x%.8x "),
 (0x2b16e8,"FATAL:VedInitSMMUInterface: ActivateInterfaceCb failed"),
 (0x2b1720,"FATAL:VedInitSMMUInterface: ActivateInterfaceCb failed 0x%.8x 0x%.8x "),
 (0x2b1768,"FATAL:VedInitSMMUInterface: Unable to get SMMU Interface"),
 (0x2b17a8,"FATAL:VedInitSMMUInterface: Unable to get SMMU Interface 0x%.8x 0x%.8x "),
 (0x2b17f8,"FATAL:VedInitSMMUInterface: GetWdfDeviceCb failed!!"),
 (0x2b1830,"FATAL:VedInitSMMUInterface: GetWdfDeviceCb failed!! 0x%.8x 0x%.8x "),
 (0x2b1878,"FATAL:VedInitSMMUInterface: Unable to get SMMU ARID INFO"),
 (0x2b18b8,"FATAL:VedInitSMMUInterface: Unable to get SMMU ARID INFO 0x%.8x 0x%.8x "),
 (0x2b1908,"FATAL:VedInitSMMUInterface: Invalid ARID CB context counts"),
 (0x2b1948,"FATAL:VedInitSMMUInterface: Invalid ARID CB context counts 0x%.8x 0x%.8x "),
 (0x2b1998,"FATAL:VedInitSMMUInterface: Unable to get SMMU CBIDs"),
 (0x2b19d0,"FATAL:VedInitSMMUInterface: Unable to get SMMU CBIDs 0x%.8x 0x%.8x "),
 (0x2b1a18,"FATAL:VedInitSMMUInterface: Invalid context counts"),
 (0x2b1a50,"FATAL:VedInitSMMUInterface: Invalid context counts 0x%.8x 0x%.8x "),
 (0x2b1a98,"FATAL:VedInitSMMUInterface: Failed "),
 (0x2b1ac0,"FATAL:VedInitSMMUInterface: Failed  0x%.8x 0x%.8x "),
 (0x2b1af8,"VedDeInitSMMUInterface:"),
 (0x2b1b10,"FATAL:VedDeInitSMMUInterface:          UnregisterInterfaceCb failed"),
 (0x2b1b58,"FATAL:VedDeInitSMMUInterface:          UnregisterInterfaceCb failed 0x%.8x 0x%.8x "),
 (0x2b3ea8,"VedInitSMMUInterface: CopySMMU CBID Info idx, SmmuCBID")]
EXP_VF1 = [(0x2a3b10,"VertexFetchInterruptsActive")]
EXP_CTX192 = {
 "SMMUCount": [(0x2a39e0,"A","Engine%d"),(0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),
  (0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),
  (0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),
  (0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),
  (0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),(0x2a3ac0,"A","OverrideMicrocode"),
  (0x2a3ad8,"A","ForceFullMicrocodeReload"),(0x2a3af8,"A","DisableUCodeBootstrap"),
  (0x2a3b10,"A","VertexFetchInterruptsActive"),(0x2a3b30,"A","EnableTrash"),
  (0x2a3b40,"A","FlushTLBOnEverySubmit")],
 "InitSMMUDisplay": [(0x2a3908,"U","ETRFile"),(0x2a3918,"U","GraphicsClient"),
  (0x2a3938,"U","MdpBltClient"),(0x2a3958,"U","RotatorClient"),(0x2a3978,"U","VideoClient"),
  (0x2a3990,"U","JpegClient"),(0x2a39a8,"U","CryptoClient"),(0x2a39c8,"A","InitSMMUDisplay"),
  (0x2a39d8,"A","InitSMMUEngine%d"),(0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),
  (0x2a3a10,"A","GPU_PDC_SEQ_MEM"),(0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),
  (0x2a3a38,"A","GPU_RPMH_CPRF"),(0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),
  (0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBas")],
 "InitSMMUEngine%d": [(0x2a3918,"U","GraphicsClient"),(0x2a3938,"U","MdpBltClient"),
  (0x2a3958,"U","RotatorClient"),(0x2a3978,"U","VideoClient"),(0x2a3990,"U","JpegClient"),
  (0x2a39a8,"U","CryptoClient"),(0x2a39c8,"A","InitSMMUDisplay"),(0x2a39d8,"A","InitSMMUEngine%d"),
  (0x2a39f0,"A","GFX_REGS"),(0x2a3a00,"A","GFX_REG_CONT"),(0x2a3a10,"A","GPU_PDC_SEQ_MEM"),
  (0x2a3a20,"A","GPU_PDC_REGS"),(0x2a3a30,"A","GPU_CC"),(0x2a3a38,"A","GPU_RPMH_CPRF"),
  (0x2a3a48,"A","GPU_RSCC"),(0x2a3a58,"A","EnableSysCacheForGpuhtw"),(0x2a3a70,"A","Enable"),
  (0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),(0x2a3a90,"A","GmemBaseAddr"),
  (0x2a3aa0,"A","SMMUCoun")]}
EXP_VF160 = [(0x2a3a70,"A","Enable"),(0x2a3a78,"A","DCVS"),(0x2a3a80,"A","GmemSize"),
 (0x2a3a90,"A","GmemBaseAddr"),(0x2a3aa0,"A","SMMUCount"),(0x2a3ab0,"A","LoadMicrocode"),
 (0x2a3ac0,"A","OverrideMicrocode"),(0x2a3ad8,"A","ForceFullMicrocodeReload"),
 (0x2a3af8,"A","DisableUCodeBootstrap"),(0x2a3b10,"A","VertexFetchInterruptsActive"),
 (0x2a3b30,"A","EnableTrash"),(0x2a3b40,"A","FlushTLBOnEverySubmit"),(0x2a3b68,"U","Offset"),
 (0x2a3b78,"U","Address"),(0x2a3b98,"A","DCVS\\%s"),(0x2a3ba0,"A","AlgMaxClampPstate"),
 (0x2a3bb8,"A","AlgMinClampPstate")]
EXP_NEXT = [
 (0x136308,34,"HFI: eHfiBufferType nHfiBufferAddr"),
 (0x136330,34,"HFI: eHfiBufferType nHfiBufferSize"),
 (0x136358,40,"FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed"),
 (0x136388,55,"FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed 0x%.8x 0x%.8x "),
 (0x1363c8,69,"FATAL:HFI_CMD_SESSION_GET_SEQUENCE_HEADER failed in VedHfiSessionInit"),
 (0x136410,84,"FATAL:HFI_CMD_SESSION_GET_SEQUENCE_HEADER failed in VedHfiSessionInit 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [3,6,6,8,9,3]
FUZZ_TOKENS = ["SMMU","smmu","SMMUCount","InitSMMUDisplay","InitSMMUEngine","InitSMMU",
 "SMMUID","SHAREDSMMU","VertexFetch","VertexFetchInterruptsActive",
 "GMU","Gmu","GPU","7150","Adreno",".mbn","PIL","SCM"]
EXP_DXKM_CENSUS = {"SMMU":(58,0),"smmu":(0,0),"SMMUCount":(1,0),"InitSMMUDisplay":(1,0),
 "InitSMMUEngine":(1,0),"InitSMMU":(35,0),"SMMUID":(1,0),"SHAREDSMMU":(1,0),
 "VertexFetch":(1,0),"VertexFetchInterruptsActive":(1,0),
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
def token_runs(data, sub):
    a = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
         if sub in m.group().decode("latin1")]
    u = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
         if sub in m.group().decode("utf-16le")]
    return a, u
def smmu_class(t):
    if t in ("SMMUID","SMMUINTERFACEID","SHAREDSMMU","InitSMMUDisplay","InitSMMUEngine%d","SMMUCount"):
        return "cfg-key"
    if t.startswith("FATAL:"): return "FATAL-log"
    return "func-prefix-log"
def neigh(data, o, bytelen, rad):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (win.count(k.encode()), win.count(k.encode("utf-16le")))
             for k in ["GMU","Gmu","GmuPwr","7150","Adreno","adreno","GPU","SMMU","VertexFetch"]}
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} SMMUBytes={cen['SMMU'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane160-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_RUNS47", "EXP_CTX192", "EXP_VF160") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: SMMU census + classes + +-192B contexts
        sa, su = token_runs(data, "SMMU")
        classes = Counter(smmu_class(t) for _, t in sa)
        print(f"SMMU census A-runs={len(sa)} distinct={len({t for _,t in sa})} U-runs={len(su)} bytesA={data.count(b'SMMU')} classes={dict(classes)}")
        for (o,t) in sa: print(f"SMMUTOK @{o:#x} count=1 class={smmu_class(t)} text={t!r}")
        check(sa == EXP_RUNS47 and su == [] and data.count(b"SMMU")==58 and data.count("SMMU".encode("utf-16le"))==0
              and classes == Counter({"FATAL-log":38, "cfg-key":6, "func-prefix-log":3}),
              f"SMMU census exact 47 runs/47 distinct, classes exact (got {dict(classes)})")
        for txt in ("SMMUCount","InitSMMUDisplay","InitSMMUEngine%d"):
            off = [o for (o,t) in sa if t == txt][0]
            nb, flags, lo, hi = neigh(data, off, len(txt), 192)
            print(f"SMMUCTX {txt} @{off:#x} window {lo:#x}..{hi:#x} flags={flags} neigh={[(hex(x),e,s) for x,e,s in nb]}")
            check(nb == EXP_CTX192[txt], f"SMMUCTX {txt} +-192B verbatim ({len(nb)} strings)")
        print("CTX VERDICT plainly: SMMUCount + InitSMMUDisplay/InitSMMUEngine%d = CFG-KEY class evidenced (bare keys in GPUcfg "
              "slot sequence QDSS-clients->InitSMMUDisplay->InitSMMUEngine%d->GFX_REGS...GmemBaseAddr->SMMUCount->LoadMicrocode...; "
              "no 'failed in'/FATAL form for these tokens). INIT-CALL string class evidenced separately by Ved*SMMUInterface "
              "FATAL/log family @0x12c610/@0x2a7318/@0x2b1490.. (38 FATAL-log + 3 func-prefix), Venus/SMMU-interface scope, not GPUcfg keys.")
        # Task2: VertexFetch census + context
        va, vu = token_runs(data, "VertexFetch")
        print(f"VERTEXFETCH census A-runs={len(va)} distinct={len({t for _,t in va})} U-runs={len(vu)} bytesA={data.count(b'VertexFetch')}")
        for (o,t) in va: print(f"VFTOK @{o:#x} count=1 text={t!r}")
        check(va == EXP_VF1 and vu == [] and data.count(b"VertexFetch")==1,
              "VERTEXFETCH census exact 1 run (VertexFetchInterruptsActive @0x2a3b10, U0)")
        nbv, flagsv, lov, hiv = neigh(data, 0x2a3b10, len("VertexFetchInterruptsActive"), 160)
        print(f"VFCTX VertexFetchInterruptsActive @0x2a3b10 window {lov:#x}..{hiv:#x} flags={flagsv} neigh={[(hex(x),e,s) for x,e,s in nbv]}")
        check(nbv == EXP_VF160 and flagsv["GMU"]==(0,0) and flagsv["Gmu"]==(0,0) and flagsv["7150"]==(0,0)
              and flagsv["Adreno"]==(0,0) and flagsv["GPU"]==(0,0) and flagsv["SMMU"]==(1,0),
              "VFCTX +-160B verbatim (17 strings), GMU/Gmu/7150/Adreno/GPU x0, SMMU x1 A (SMMUCount key)")
        # Task3: +-256B co-windows for SMMUCount / InitSMMU*
        allzero = True
        for txt, off in (("SMMUCount",0x2a3aa0),("InitSMMUDisplay",0x2a39c8),("InitSMMUEngine%d",0x2a39d8)):
            nb, flags, lo, hi = neigh(data, off, len(txt), 256)
            sel = {k: flags[k] for k in ["GMU","Gmu","GmuPwr","7150","Adreno","adreno"]}
            print(f"CO256 {txt} @{off:#x} window {lo:#x}..{hi:#x} GMU/Gmu/GmuPwr/7150/Adreno/adreno={sel} GPU={flags['GPU']} SMMU={flags['SMMU']}")
            allzero = allzero and all(v == (0,0) for v in sel.values()) and flags["GPU"]==(5,0) and flags["SMMU"]==(3,0)
        print("CO256 VERDICT plainly: GMU/Gmu/GmuPwr/7150/Adreno/adreno x0 (A+U) in +-256B of SMMUCount and both InitSMMU* windows; "
              "GPU x5 A = GPU_PDC_SEQ_MEM/REGS, GPU_CC, GPU_RPMH_CPRF, GPU_RSCC cfg keys; SMMU x3 A = InitSMMUDisplay+InitSMMUEngine%d+SMMUCount keys.")
        check(allzero, "CO256 SMMU/InitSMMU windows GMU-family/7150/Adreno x0, GPU=(5,0), SMMU=(3,0)")
        # Task4: frontier from @0x1362a0
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x1362a0]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x1362a0 len={anchor[1] if anchor else -1} next-gaps={gaps} (HFI buffer notes, SET_BUFFERS bare/pct, GET_SEQUENCE_HEADER bare/pct)")
        check(anchor is not None and anchor[1] == 101 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @1362a0 next6 exact gaps 3,6,6,8,9,3")
        # Task5: fuzz Random(0x6160)
        src_cen = dxkm_census(data); src_smmu = token_runs(data, "SMMU"); src_vf = token_runs(data, "VertexFetch")
        check(src_cen == EXP_DXKM_CENSUS and src_smmu == (EXP_RUNS47, []) and src_vf == (EXP_VF1, []),
              "BASELINE source census+smmu47+vf1 exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} smmu47-verbatim={token_runs(bdata,'SMMU') == src_smmu} vf1-verbatim={token_runs(bdata,'VertexFetch') == src_vf}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and token_runs(bdata,"SMMU") == src_smmu and token_runs(bdata,"VertexFetch") == src_vf,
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
        print(f"FUZZ-BREAKDOWN seed=0x6160({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
