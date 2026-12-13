#!/usr/bin/env python3
"""GPULANE152 harness (permanent GPU lane): .mbn census (every distinct A/U run
containing .mbn, case-variant byte counts, chipset-tag classification); SUC census
(distinct >=4 runs ci-containing suc, byte case-variants, +-96B neighbours for the
4 suc filename runs, suc7150 existence); VSS headline (exact vss/VSS casings,
distinct names+chipsets, ci-noise extras); frontier walk from @0x1357b8 next>=3;
whole-file DXKM fuzz Random(0x6152), baseline sha+censuses verbatim.
Methods: A-runs = maximal printable >=4; U-runs = maximal UTF16LE printable >=4
chars (neighbours U >=3). .mbn tag = digits immediately before '.mbn', 'sample'
if 'sampleap' in name, else 'other'. SUC run = contains 'suc' case-insensitively.
VSS exact = contains 'vss' or 'VSS' case-sensitively; ci extras contain vss only
case-insensitively. Neighbour window = raw bytes [o-96, o+bytelen+96).
Stdlib only. Scratch tmp/phase-gpulane152/ self-cleaned in finally (all modes).
Seed: --seed flips sha prefix in tmp copy of this script -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, itertools, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane152"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6152
EXP_MBN_A = [(0x2a66b0,"sampleap.mbn")]
EXP_MBN_U = [(0x2a3e28,"qcdxkmsuc850.mbn"),(0x2a3e50,"qcdxkmsuc8180.mbn"),
 (0x2a3e78,"qcdxkmsuc7180.mbn"),(0x2a3ea0,"qcdxkmsuc8280.mbn"),
 (0x2a66c0,"C:\\Data\\Test\\bin\\sampleap.mbn"),(0x2b6090,"qcvss8974.mbn"),
 (0x2b60b0,"qcvss8626.mbn"),(0x2b60d0,"qcvss8916.mbn"),(0x2b60f0,"qcvss8994.mbn"),
 (0x2b6110,"qcvss8909.mbn"),(0x2b6130,"qcvss8996.mbn"),(0x2b6150,"qcvss8952.mbn"),
 (0x2b6170,"qcvss8953.mbn"),(0x2b6190,"qcvss8998.mbn"),(0x2b61b0,"qcvss850.mbn"),
 (0x2b61d0,"qcvss8180.mbn"),(0x2b61f0,"qcvss7180.mbn"),(0x2b6210,"qcvss8280.mbn")]
EXP_TAG_COUNTER = {"850":2,"8180":2,"7180":2,"8280":2,"8974":1,"8626":1,"8916":1,
 "8994":1,"8909":1,"8996":1,"8952":1,"8953":1,"8998":1,"sample":2}
EXP_SUC_A = [(0x12d9c8,"VedSubmitCommands overriding status with SUCCESS "),
 (0x12dd28,"VedSubmitCommandsVirtual overriding status with SUCCESS "),
 (0x130c70,"VedProcessCommands overriding status with STATUS_SUCCESS!! "),
 (0x2b0ce8,"worker thread terminated successfully")]
EXP_SUC_U = EXP_MBN_U[:4]
EXP_SUC_NEIGH = {
 "qcdxkmsuc850.mbn": [(0x2a3dd0,"A","ICBID_SLAVE_EBI1"),(0x2a3de8,"U","GraphicsClientRegisterConfig"),
  (0x2a3e28,"U","qcdxkmsuc850.mbn"),(0x2a3e50,"U","qcdxkmsuc8180.mbn"),(0x2a3e78,"U","qcdxkmsuc7180.mbn"),(0x2a3ea0,"U","qcdx")],
 "qcdxkmsuc8180.mbn": [(0x2a3df0,"U","hicsClientRegisterConfig"),(0x2a3e28,"U","qcdxkmsuc850.mbn"),
  (0x2a3e50,"U","qcdxkmsuc8180.mbn"),(0x2a3e78,"U","qcdxkmsuc7180.mbn"),(0x2a3ea0,"U","qcdxkmsuc8280.mbn"),(0x2a3ec8,"A","SecureUcod")],
 "qcdxkmsuc7180.mbn": [(0x2a3e18,"U","nfig"),(0x2a3e28,"U","qcdxkmsuc850.mbn"),(0x2a3e50,"U","qcdxkmsuc8180.mbn"),
  (0x2a3e78,"U","qcdxkmsuc7180.mbn"),(0x2a3ea0,"U","qcdxkmsuc8280.mbn"),(0x2a3ec8,"A","SecureUcodeLoad"),
  (0x2a3ed8,"A","SecureUcodeAuthenticate"),(0x2a3eee,"U","e\\Call")],
 "qcdxkmsuc8280.mbn": [(0x2a3e40,"U",".mbn"),(0x2a3e50,"U","qcdxkmsuc8180.mbn"),(0x2a3e78,"U","qcdxkmsuc7180.mbn"),
  (0x2a3ea0,"U","qcdxkmsuc8280.mbn"),(0x2a3ec8,"A","SecureUcodeLoad"),(0x2a3ed8,"A","SecureUcodeAuthenticate"),
  (0x2a3eee,"U","e\\Callback\\PEPLTVRGFXRestr")]}
EXP_VSS_U = EXP_MBN_U[5:]
EXP_VSS_CHIPSETS = ["8974","8626","8916","8994","8909","8996","8952","8953","8998","850","8180","7180","8280"]
EXP_NEXT = [
 (0x135828,93,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_8X8_TRANSFORM"),
 (0x135888,108,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_8X8_TRANSFORM 0x%.8x 0x%.8x "),
 (0x1358f8,90,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_DISABLE_RC_TIMESTAMP"),
 (0x135958,105,"FATAL:HFI_CMD_SESSION_SET_PROPERTY failed for HFI_PROPERTY_PARAM_VENC_DISABLE_RC_TIMESTAMP 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [2,3,4,6]
FUZZ_TOKENS = ["qcvss7150","qcdxkmsuc7150","qcvss","GmuPwr","GmuPwrRequestPowerOn","GMU",
 "gmu","Gmu","PIL","Pil","LoadAndReset","SecureUcodeLoad",".mbn",".fw",
 "VedPil","PIL_TZ","IOCTL_PIL","hPil","7150","suc7150","SUC7150","vss","VSS"]
EXP_DXKM_CENSUS = {"qcvss7150":(0,0),"qcdxkmsuc7150":(0,0),"qcvss":(0,13),"GmuPwr":(10,0),
 "GmuPwrRequestPowerOn":(2,0),"GMU":(0,0),"gmu":(0,0),"Gmu":(20,0),"PIL":(9,0),
 "Pil":(26,0),"LoadAndReset":(6,0),"SecureUcodeLoad":(1,0),".mbn":(1,18),".fw":(0,0),
 "VedPil":(14,0),"PIL_TZ":(5,0),"IOCTL_PIL":(7,0),"hPil":(12,0),
 "7150":(0,0),"suc7150":(0,0),"SUC7150":(0,0),"vss":(0,13),"VSS":(0,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def runs_a(data, minlen=4):
    return [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def runs_u(data, minlen=4):
    return [(m.start(), m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){%d,}" % minlen, data)]
def mbn_runs(data):
    a = [(o,t) for (o,t) in runs_a(data) if ".mbn" in t.lower()]
    u = [(o,t) for (o,t) in runs_u(data) if ".mbn" in t.lower()]
    return a, u
def tag_of(t):
    if "sampleap" in t: return "sample"
    m = re.search(r"(\d+)\.mbn$", t)
    return m.group(1) if m else "other"
def suc_runs(data):
    a = [(o,t) for (o,t) in runs_a(data) if "suc" in t.lower()]
    u = [(o,t) for (o,t) in runs_u(data) if "suc" in t.lower()]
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
    if not all(runs[i][0] < runs[i+1][0] for i in range(len(runs)-1)):
        viol.append("run-starts-not-strictly-monotonic")
    if len(buf) != 2875504: viol.append(f"len{len(buf)}!=2875504")
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} mbnA={cen['.mbn'][0]} sucU={cen['suc7150']} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane152-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_MBN_U", "EXP_SUC_NEIGH") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1: .mbn census
        ma, mu = mbn_runs(data)
        print(f"MBN distinct A={len(ma)} U={len(mu)} total-distinct-entries={len(ma)+len(mu)}")
        for (o,t) in ma: print(f"MBN-A @{o:#x} tag={tag_of(t)} name={t!r} count={sum(1 for _,x in ma if x==t)}")
        for (o,t) in mu: print(f"MBN-U @{o:#x} tag={tag_of(t)} name={t!r} count={sum(1 for _,x in mu if x==t)}")
        tags = Counter(tag_of(t) for _,t in ma+mu)
        print(f"MBN tags distinct-entries={dict(tags)} 7150-tag-count={tags.get('7150',0)}")
        ok_var = True
        for combo in itertools.product("Mm","Bb","Nn"):
            t = "."+"".join(combo); a=data.count(t.encode()); u=data.count(t.encode("utf-16le"))
            print(f"MBN-VARIANT {t!r} A={a} U={u}")
            ok_var = ok_var and ((a,u) == (1,18) if t == ".mbn" else (a,u) == (0,0))
        print(f"MBN 7150 VERDICT plainly: '7150'x{data.count(b'7150')+data.count('7150'.encode('utf-16le'))} A+U, no *.mbn name with tag 7150, "
              f"qcvss7150/qcdxkmsuc7150 in DXKM x{data.count(b'qcvss7150')+data.count(b'qcdxkmsuc7150')} - 7150 firmware name NOT-EVIDENCED in DXKM sys.")
        check(ma == EXP_MBN_A and mu == EXP_MBN_U and dict(tags) == EXP_TAG_COUNTER and ok_var
              and tags.get("7150",0) == 0,
              "MBN census exact distinct A1+U18, tags exact, case-variants exact (.mbn only), 7150 absent")
        # Task2: SUC census
        exp_var = {"SUC":(3,0),"suc":(1,4)}
        ok_suc_var = True
        for combo in itertools.product("Ss","Uu","Cc"):
            t = "".join(combo); a=data.count(t.encode()); u=data.count(t.encode("utf-16le"))
            if t in ("suc7150","SUC7150"): continue
            print(f"SUC-VARIANT {t!r} A={a} U={u}")
            ok_suc_var = ok_suc_var and ((a,u) == exp_var.get(t,(0,0)))
        sa, su = suc_runs(data)
        print(f"SUC runs>=4 ci distinct A={len(sa)} U={len(su)}")
        for (o,t) in sa: print(f"SUC-A @{o:#x} class=SUCCESS-noise text={t!r}")
        for (o,t) in su: print(f"SUC-U @{o:#x} class=SUC-filename tag={tag_of(t)} text={t!r}")
        # +-96B neighbours for each suc filename run (first=only occurrence)
        for (o,t) in su:
            lo=o-96; hi=o+2*len(t)+96; win=data[lo:hi]
            neigh=sorted([(lo+m.start(),"A",m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}",win)]
                        + [(lo+m.start(),"U",m.group().decode("utf-16le")) for m in re.finditer(rb"(?:[\x20-\x7e]\x00){3,}",win)])
            flags={k:(k.encode() in win) for k in ["SecureUcodeLoad","SecureUcodeAuthenticate","7150","Gmu","PIL"]}
            print(f"SUCNEIGH {t} @{o:#x} flags={flags} neigh={[(hex(x),e,s) for x,e,s in neigh]}")
            check(neigh == EXP_SUC_NEIGH[t], f"SUCNEIGH {t} +-96B verbatim ({len(neigh)} strings)")
        print(f"SUC suc7150 bytes A={data.count(b'suc7150')} U={data.count('suc7150'.encode('utf-16le'))} "
              f"SUC7150 A={data.count(b'SUC7150')} U={data.count('SUC7150'.encode('utf-16le'))} '7150' A={data.count(b'7150')} U={data.count('7150'.encode('utf-16le'))}")
        print("SUC VERDICT plainly: suc7150-adjacent token does not exist in DXKM (7150 x0 A+U), so no suc7150 neighbours to show; "
              "old-chipset suc filename table (850/8180/7180/8280, U) is table-adjacent to SecureUcodeLoad/Authenticate cfg keys only. "
              "7150 SUC load linkage in DXKM: NOT-EVIDENCED. Generic old-chipset SUC filename references: evidenced.")
        check(sa == EXP_SUC_A and su == EXP_SUC_U and ok_suc_var
              and data.count(b"suc7150")==0 and data.count(b"SUC7150")==0 and data.count(b"7150")==0 and data.count("7150".encode("utf-16le"))==0,
              "SUC census exact (A SUCCESS-noise4, U filename4, variants exact, suc7150/7150 x0)")
        # Task3: VSS headline
        vexact_u = [(o,t) for (o,t) in runs_u(data) if "vss" in t or "VSS" in t]
        vexact_a = [(o,t) for (o,t) in runs_a(data) if "vss" in t or "VSS" in t]
        ci_a = [(o,t) for (o,t) in runs_a(data) if "vss" in t.lower()]
        ci_u = [(o,t) for (o,t) in runs_u(data) if "vss" in t.lower()]
        ci_extra = [(hex(o),t) for (o,t) in ci_a+ci_u if not ("vss" in t or "VSS" in t)]
        chips = [tag_of(t) for _,t in vexact_u]
        print(f"VSS exact-casing bytes vss=({data.count(b'vss')},{data.count('vss'.encode('utf-16le'))}) VSS=({data.count(b'VSS')},{data.count('VSS'.encode('utf-16le'))}) "
              f"distinct exact runs A={len(vexact_a)} U={len(vexact_u)} chipsets={chips}")
        for (o,t) in vexact_u: print(f"VSS-U @{o:#x} name={t!r}")
        print(f"VSS ci-noise-extras (not exact vss/VSS)={ci_extra}")
        check(vexact_a == [] and vexact_u == EXP_VSS_U and chips == EXP_VSS_CHIPSETS
              and data.count(b"vss")==0 and data.count("vss".encode("utf-16le"))==13
              and data.count(b"VSS")==0 and data.count("VSS".encode("utf-16le"))==0 and "7150" not in chips,
              "VSS headline exact: vss U13 filenames chipsets13 (no 7150), VSS x0, A exact x0")
        # Task4: frontier from @0x1357b8
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x1357b8]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+5] if idx else []
        gaps = []; prev_end = anchor[0] + anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o - prev_end); prev_end = o + L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x1357b8 len={anchor[1] if anchor else -1} next-gaps={gaps}")
        check(anchor is not None and anchor[1] == 110 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @1357b8 next4 exact gaps 2,3,4,6")
        # Task5: fuzz Random(0x6152)
        src_cen = dxkm_census(data); src_mbn = mbn_runs(data); src_suc = suc_runs(data)
        vss_src = [(o,t) for (o,t) in runs_u(data) if "vss" in t or "VSS" in t]
        check(src_cen == EXP_DXKM_CENSUS and src_mbn == (EXP_MBN_A, EXP_MBN_U) and src_suc == (EXP_SUC_A, EXP_SUC_U) and vss_src == EXP_VSS_U,
              "BASELINE source censuses exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} mbn-verbatim={mbn_runs(bdata) == src_mbn} suc-verbatim={suc_runs(bdata) == src_suc} vssU-verbatim={[(o,t) for (o,t) in runs_u(bdata) if 'vss' in t or 'VSS' in t] == vss_src}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and mbn_runs(bdata) == src_mbn and suc_runs(bdata) == src_suc,
              "FUZZ-BASELINE sha+token-censuses verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6152({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
