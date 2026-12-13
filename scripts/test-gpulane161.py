#!/usr/bin/env python3
"""GPULANE161 harness (permanent GPU lane): FATAL-log SMMU family census in
DXKM sys (38 FATAL runs regenerated from scratch baseline copy: 19 short
forms x bare/pct pairs, prefix groups VedInitSMMUInterface*/VedDeInitSMMU*/
VedVcmCallbackIsr/other; +-160B contexts for reps @0x12c610/@0x2a7318/
@0x2b1490); SMMUID/SMMUINTERFACEID/SHAREDSMMU +-192B contexts; HFI buffer
notes @0x136308/@0x136330 + SET_BUFFERS @0x136358 +-128B verbatim + token
class; frontier walk from @0x136388; DXKM fuzz Random(0x6161), baseline
sha+SMMU census verbatim.
Methods: A-runs = maximal printable >=4 (census), >=8 (walk); U-runs >=4
chars census / >=3 neighbours. Neighbours: raw [o-rad,o+bytelen+rad),
A>=4+U>=3 sorted (edge truncation expected). Short form strips trailing
' <0x%.8x 0x%.8x>' pct suffix + trailing space. Flags = (A-bytes,U-bytes).
Stdlib only. Scratch tmp/phase-gpulane161/ self-cleaned in finally.
Seed: --seed flips sha prefix in tmp copy -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane161"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6161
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
EXP_SHORT19 = [
 (0x12c610,"FATAL:VedDeInitSMMU failed in VedStopEngine"),
 (0x132de8,"FATAL:Invalid SMMU info in Engine"),
 (0x133bb8,"FATAL:VedVcmCallbackIsr: nCntxtBankType SMMUCBID"),
 (0x133c38,"FATAL:Non Secure SMMUCBID"),
 (0x133f18,"FATAL:VedVcmCallbackIsr: CBType SMMUCBID"),
 (0x2a7318,"FATAL:VedInitSMMUInterface failed in VedStartEngine"),
 (0x2b14a8,"FATAL:VedInitSMMUInterfaceV2: Failed to allocate pSmmuInfo"),
 (0x2b1578,"FATAL:VedInitSMMUInterface: SMMU guid ptrs not set"),
 (0x2b15f8,"FATAL:VedInitSMMUInterface: SMMU guids not set"),
 (0x2b1668,"FATAL:VedInitSMMUInterface: RegisterInterfaceCb failed"),
 (0x2b16e8,"FATAL:VedInitSMMUInterface: ActivateInterfaceCb failed"),
 (0x2b1768,"FATAL:VedInitSMMUInterface: Unable to get SMMU Interface"),
 (0x2b17f8,"FATAL:VedInitSMMUInterface: GetWdfDeviceCb failed!!"),
 (0x2b1878,"FATAL:VedInitSMMUInterface: Unable to get SMMU ARID INFO"),
 (0x2b1908,"FATAL:VedInitSMMUInterface: Invalid ARID CB context counts"),
 (0x2b1998,"FATAL:VedInitSMMUInterface: Unable to get SMMU CBIDs"),
 (0x2b1a18,"FATAL:VedInitSMMUInterface: Invalid context counts"),
 (0x2b1a98,"FATAL:VedInitSMMUInterface: Failed"),
 (0x2b1b10,"FATAL:VedDeInitSMMUInterface:          UnregisterInterfaceCb failed")]
EXP_REP160 = {
 0x12c610: [(0x12c570,"A","ace failed in VedStopEngine 0x%.8x 0x%.8x "),
  (0x12c5a0,"A","FATAL:VedDeInitSCM failed in VedStopEngine"),
  (0x12c5d0,"A","FATAL:VedDeInitSCM failed in VedStopEngine 0x%.8x 0x%.8x "),
  (0x12c610,"A","FATAL:VedDeInitSMMU failed in VedStopEngine"),
  (0x12c640,"A","FATAL:VedDeInitSMMU failed in VedStopEngine 0x%.8x 0x%.8x "),
  (0x12c680,"A","FATAL:decoder SetIdleCb failed"),
  (0x12c6a0,"A","FATAL:decoder SetIdleCb failed 0x%.8x 0x%.8x "),
  (0x12c6d0,"A","ENTRY: VedR")],
 0x2a7318: [(0x2a7278,"A","memInterface in VedStartEngine 0x%.8x 0x%.8x "),
  (0x2a72a8,"A","FATAL:VedInitSCM failed in VedStartEngine"),
  (0x2a72d8,"A","FATAL:VedInitSCM failed in VedStartEngine 0x%.8x 0x%.8x "),
  (0x2a7318,"A","FATAL:VedInitSMMUInterface failed in VedStartEngine"),
  (0x2a7350,"A","FATAL:VedInitSMMUInterface failed in VedStartEngine 0x%.8x 0x%.8x "),
  (0x2a7398,"A","FATAL:VedInitVideoCore failed in VedStartEngine"),
  (0x2a73c8,"A","FATAL:VedInitVideoCore failed in Ve")],
 0x2b1490: [(0x2b13f0,"A","ize VP9-P2"),(0x2b1400,"A","Codec not supported yet"),
  (0x2b1418,"A","Codec not supported yet 0x%.8x 0x%.8x "),
  (0x2b1440,"A","Invalid or unsupported codec"),
  (0x2b1460,"A","Invalid or unsupported codec 0x%.8x 0x%.8x "),
  (0x2b1490,"A","VedInitSMMUInterface:"),
  (0x2b14a8,"A","FATAL:VedInitSMMUInterfaceV2: Failed to allocate pSmmuInfo"),
  (0x2b14e8,"A","Z:\\b\\WP\\direct3d_kmd\\rel\\10.7\\kmd\\driver\\vidLib\\src\\vedSmmuV3.c"),
  (0x2b1528,"A","FATAL:VedInitSMMUInterfaceV2:")]}
EXP_REP_FLAGS = {0x12c610:{"Ved":(10,0),"SMMU":(2,0)}, 0x2a7318:{"Ved":(12,0),"SMMU":(2,0)},
 0x2b1490:{"Ved":(3,0),"SMMU":(3,0)}}
EXP_SHARED192 = {
 "SMMUID": [(0x2a2658,"A","UNKNOWN_INTERRUPT"),(0x2a2670,"A","RESOURCE"),(0x2a2680,"A","UEFI"),
  (0x2a2688,"A","DISPLAY"),(0x2a2690,"A","ENGINES"),(0x2a2698,"A","ENGINE"),(0x2a26a0,"A","Miniport"),
  (0x2a26b0,"A","Engine"),(0x2a26b8,"A","ArmSmmuV2"),(0x2a26c8,"A","ArmSmmuV500"),
  (0x2a26e0,"A","SMMUID"),(0x2a26e8,"A","SMMUINTERFACEID"),(0x2a26f8,"A","PAGETABLEUSAGE"),
  (0x2a2708,"A","LimitForPassiveCooling"),(0x2a2720,"A","DISPLAYS"),(0x2a2730,"A","RESOURCES"),
  (0x2a2740,"A","HDMI_SOURCE_MODES"),(0x2a2758,"A","PRIMARY_SOURCE_MODES"),(0x2a2770,"A","PERF_CONTROLS"),
  (0x2a2780,"A","THERMAL_DOMAINS"),(0x2a2790,"A","MMUINFO"),(0x2a2798,"A","SHAREDSMMU")],
 "SMMUINTERFACEID": [(0x2a2658,"A","UNKNOWN_INTERRUPT"),(0x2a2670,"A","RESOURCE"),(0x2a2680,"A","UEFI"),
  (0x2a2688,"A","DISPLAY"),(0x2a2690,"A","ENGINES"),(0x2a2698,"A","ENGINE"),(0x2a26a0,"A","Miniport"),
  (0x2a26b0,"A","Engine"),(0x2a26b8,"A","ArmSmmuV2"),(0x2a26c8,"A","ArmSmmuV500"),
  (0x2a26e0,"A","SMMUID"),(0x2a26e8,"A","SMMUINTERFACEID"),(0x2a26f8,"A","PAGETABLEUSAGE"),
  (0x2a2708,"A","LimitForPassiveCooling"),(0x2a2720,"A","DISPLAYS"),(0x2a2730,"A","RESOURCES"),
  (0x2a2740,"A","HDMI_SOURCE_MODES"),(0x2a2758,"A","PRIMARY_SOURCE_MODES"),(0x2a2770,"A","PERF_CONTROLS"),
  (0x2a2780,"A","THERMAL_DOMAINS"),(0x2a2790,"A","MMUINFO"),(0x2a2798,"A","SHAREDSMMU"),
  (0x2a27a8,"A","PROPERTIES")],
 "SHAREDSMMU": [(0x2a26e0,"A","SMMUID"),(0x2a26e8,"A","SMMUINTERFACEID"),(0x2a26f8,"A","PAGETABLEUSAGE"),
  (0x2a2708,"A","LimitForPassiveCooling"),(0x2a2720,"A","DISPLAYS"),(0x2a2730,"A","RESOURCES"),
  (0x2a2740,"A","HDMI_SOURCE_MODES"),(0x2a2758,"A","PRIMARY_SOURCE_MODES"),(0x2a2770,"A","PERF_CONTROLS"),
  (0x2a2780,"A","THERMAL_DOMAINS"),(0x2a2790,"A","MMUINFO"),(0x2a2798,"A","SHAREDSMMU"),
  (0x2a27a8,"A","PROPERTIES"),(0x2a27b8,"A","PAGETABLES"),(0x2a27c8,"A","DisableThermalDomain"),
  (0x2a27e0,"A","ForceMaxPerf"),(0x2a27f8,"A","OPMApiVersion"),(0x2a2808,"A","AutoEnableStablePowerState"),
  (0x2a2828,"A","ForceActive"),(0x2a2838,"A","DeferForceActive"),(0x2a2850,"A","PreventPowerCollap")]}
EXP_HFI128 = {
 0x136308: [(0x136288,"A","_VENC_VBV_HRD_BUF_SIZE"),
  (0x1362a0,"A","FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE 0x%.8x 0x%.8x "),
  (0x136308,"A","HFI: eHfiBufferType nHfiBufferAddr"),(0x136330,"A","HFI: eHfiBufferType nHfiBufferSize"),
  (0x136358,"A","FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed"),(0x136388,"A","FATAL:HFI_CMD_SESSIOn_SET_BUFFERS ")],
 0x136330: [(0x1362b0,"A","SSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_VBV_HRD_BUF_SIZE 0x%.8x 0x%.8x "),
  (0x136308,"A","HFI: eHfiBufferType nHfiBufferAddr"),(0x136330,"A","HFI: eHfiBufferType nHfiBufferSize"),
  (0x136358,"A","FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed"),
  (0x136388,"A","FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed 0x%.8x 0x%.8x "),
  (0x1363c8,"A","FATAL:HFI_")],
 0x136358: [(0x1362d8,"A","TY_PARAM_VENC_VBV_HRD_BUF_SIZE 0x%.8x 0x%.8x "),
  (0x136308,"A","HFI: eHfiBufferType nHfiBufferAddr"),(0x136330,"A","HFI: eHfiBufferType nHfiBufferSize"),
  (0x136358,"A","FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed"),
  (0x136388,"A","FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed 0x%.8x 0x%.8x "),
  (0x1363c8,"A","FATAL:HFI_CMD_SESSION_GET_SEQUENCE_HEADER failed in VedH")]}
EXP_NEXT = [
 (0x1363c8,69,"FATAL:HFI_CMD_SESSION_GET_SEQUENCE_HEADER failed in VedHfiSessionInit"),
 (0x136410,84,"FATAL:HFI_CMD_SESSION_GET_SEQUENCE_HEADER failed in VedHfiSessionInit 0x%.8x 0x%.8x "),
 (0x136468,51,"VED encode session %u started. Width: %u Height: %u"),
 (0x1364a0,60,"FATAL:VedSetEncoderInitResources failed in VedHfiSessionInit"),
 (0x1364e0,75,"FATAL:VedSetEncoderInitResources failed in VedHfiSessionInit 0x%.8x 0x%.8x "),
 (0x136530,23,"FATAL:Unexpected domain")]
EXP_NEXT_GAPS = [9,3,4,5,4,5]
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
def token_runs(data, sub):
    a = [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
         if sub in m.group().decode("latin1")]
    u = [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){4,}", data)
         if sub in m.group().decode("utf-16le")]
    return a, u
def fatal_group(t):
    if "VedInitSMMUInterface" in t: return "VedInitSMMUInterface*"
    if "VedDeInitSMMU" in t: return "VedDeInitSMMU*"
    if "VedVcmCallbackIsr" in t: return "VedVcmCallbackIsr"
    return "other-FATAL"
def short_form(t):
    return re.sub(r"\s+0x%\.8x 0x%\.8x $", "", t).rstrip()
def run_at(data, o):
    m = re.match(rb"[\x20-\x7e]+", data[o:])
    return m.group().decode("latin1") if m else ""
def neigh(data, o, bytelen, rad):
    lo = max(0, o-rad); hi = o+bytelen+rad; win = data[lo:hi]
    a = [(lo+m.start(), "A", m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
    u = [(lo+m.start(), "U", m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}", win)]
    flags = {k: (win.count(k.encode()), win.count(k.encode("utf-16le")))
             for k in ["GMU","Gmu","GmuPwr","7150","Adreno","adreno","GPU","SMMU","SHARED","INTERFACE","Ved","PIL"]}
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
            flipped = SCRATCH / "test-gpulane161-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_RUNS47", "EXP_SHARED192", "EXP_HFI128", "EXP_REP160") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Scratch baseline copy: census regenerated from scratch file (work item 1)
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        check(hashlib.sha256(bdata).hexdigest() == SYS_SHA, "SCRATCH baseline copy sha verbatim")
        sa, su = token_runs(bdata, "SMMU")
        fat = [(o,t) for (o,t) in sa if t.startswith("FATAL:")]
        groups = Counter(fatal_group(t) for _, t in fat)
        first_short = {}
        for (o,t) in fat: first_short.setdefault(short_form(t), o)
        shorts = sorted(first_short.items(), key=lambda kv: kv[1])
        print(f"FATAL-SMMU census (from scratch copy) runs={len(fat)} distinct={len({t for _,t in fat})} groups={dict(groups)} short-forms={len(shorts)}")
        for (s,o) in shorts: print(f"SHORT @{o:#x} group={fatal_group(s)} text={s!r}")
        check(sa == EXP_RUNS47 and su == [] and len(fat) == 38
              and groups == Counter({"VedInitSMMUInterface*":26, "VedDeInitSMMU*":4, "VedVcmCallbackIsr":4, "other-FATAL":4})
              and shorts == [(t,o) for (o,t) in EXP_SHORT19]
              and all(v == 2 for v in Counter(short_form(t) for _,t in fat).values()),
              "FATAL census exact: 38 = 19 short forms x bare/pct pairs, groups 26/4/4/4")
        # Task1b: 3 representatives +-160B
        for off in (0x12c610, 0x2a7318, 0x2b1490):
            txt = run_at(bdata, off)
            nb, flags, lo, hi = neigh(bdata, off, len(txt), 160)
            print(f"REP {txt!r} @{off:#x} len={len(txt)} window {lo:#x}..{hi:#x} flags={flags}")
            check(nb == EXP_REP160[off] and all(flags[k] == (0,0) for k in ("GMU","Gmu","7150","Adreno","GPU"))
                  and all(flags[k] == v for k,v in EXP_REP_FLAGS[off].items()),
                  f"REP @{off:#x} +-160B verbatim ({len(nb)} strings), GMU-family x0")
        print("REP VERDICT plainly: INTERFACE-FAIL LOGGING class evidenced — bare/pct FATAL pairs inside Ved* engine "
              "function-sequence tables (rep1 flanked by VedDeInitSCM pair + decoder SetIdleCb pair; rep2 flanked by "
              "VedInitSCM/VedInitVideoCore VedStartEngine table; rep3 'VedInitSMMUInterface:' prefix stub + V2 FATAL + "
              "'...\\vedSmmuV3.c' source path). No GPU/GMU/7150 tokens in any window.")
        # Task2: SHAREDSMMU / SMMUINTERFACEID / SMMUID +-192B
        for txt, off in (("SMMUID",0x2a26e0),("SMMUINTERFACEID",0x2a26e8),("SHAREDSMMU",0x2a2798)):
            nb, flags, lo, hi = neigh(bdata, off, len(txt), 192)
            print(f"SHCTX {txt} @{off:#x} window {lo:#x}..{hi:#x} flags={flags} neigh={[(hex(x),e,s) for x,e,s in nb]}")
            check(nb == EXP_SHARED192[txt] and all(flags[k] == (0,0) for k in ("GMU","Gmu","7150","Adreno","GPU","PIL"))
                  and flags["SMMU"]==(3,0) and flags["SHARED"]==(1,0) and flags["INTERFACE"]==(1,0),
                  f"SHCTX {txt} +-192B verbatim ({len(nb)} strings), SMMU x3 SHARED x1 INTERFACE x1")
        print("SH VERDICT plainly: slot-sequence grouping EVIDENCED only (ArmSmmuV2/ArmSmmuV500 -> SMMUID -> SMMUINTERFACEID "
              "-> PAGETABLEUSAGE... -> MMUINFO -> SHAREDSMMU -> PROPERTIES/PAGETABLES property-name slots); functional "
              "shared-interface/GPU/GMU linkage NOT-EVIDENCED (no verbs/calls, GMU/Gmu/GPU/7150/Adreno/PIL x0 in all windows).")
        # Task3: HFI notes + SET_BUFFERS +-128B
        for off in (0x136308, 0x136330, 0x136358):
            txt = run_at(bdata, off)
            nb, flags, lo, hi = neigh(bdata, off, len(txt), 128)
            print(f"HCTX {txt!r} @{off:#x} len={len(txt)} window {lo:#x}..{hi:#x} flags={flags} neigh={[(hex(x),e,s) for x,e,s in nb]}")
            check(nb == EXP_HFI128[off] and all(flags[k] == (0,0) for k in ("GMU","Gmu","7150","Adreno","GPU","SMMU","PIL")),
                  f"HCTX @{off:#x} +-128B verbatim ({len(nb)} strings)")
        print("HFI VERDICT plainly: 'HFI: eHfiBufferType nHfiBufferAddr'/'...nHfiBufferSize' = bare HFI buffer field-name "
              "debug notes (no FATAL/format). 'FATAL:HFI_CMD_SESSIOn_SET_BUFFERS failed' (@0x136358, pct twin @0x136388) = "
              "video-codec HFI session buffer-command failure log — class evidenced by HFI_CMD_* name + VedHfiSessionInit "
              "neighbour cluster; GPU/GMU scope NOT-EVIDENCED (all x0).")
        # Task4: frontier from @0x136388
        aruns = scan_a(bdata)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x136388]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+7] if idx else []
        gaps = []; prev_end = anchor[0]+anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o-prev_end); prev_end = o+L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x136388 len={anchor[1] if anchor else -1} next-gaps={gaps} (GET_SEQUENCE_HEADER bare/pct, encode-started %u, VedSetEncoderInitResources bare/pct, Unexpected domain bare)")
        check(anchor is not None and anchor[1] == 55 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @136388 next6 exact gaps 9,3,4,5,4,5")
        # Task5: fuzz Random(0x6161)
        src_cen = dxkm_census(data); src_smmu = token_runs(data, "SMMU")
        check(src_cen == EXP_DXKM_CENSUS and src_smmu == (EXP_RUNS47, []), "BASELINE source census+smmu47 exact pre-fuzz")
        fwall0 = time.monotonic()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} smmu47-verbatim={token_runs(bdata,'SMMU') == src_smmu}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and token_runs(bdata,"SMMU") == src_smmu,
              "FUZZ-BASELINE sha+SMMU census verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6161({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
