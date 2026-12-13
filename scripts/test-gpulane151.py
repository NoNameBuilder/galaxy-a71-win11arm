#!/usr/bin/env python3
"""GPULANE151 harness (permanent GPU lane): VedPil census in DXKM sys - every
distinct >=4 A-run containing VedPil/PIL_TZ/IOCTL_PIL/hPil (name,count,offsets),
+-96B neighbours at each distinct token's first occurrence; extracted substring
levels VedPil*/hPilInterface/IOCTL_PIL* with absolute offsets; IOCTL_PIL*
variants verbatim + non-Venus (GPU/GMU/modem) check; frontier walk from
@0x135618 next>=3; whole-file DXKM fuzz Random(0x6151), baseline sha+counts.
Methods: runs = maximal A-runs >=4; selection = run contains any of the 4 needles
(case-sensitive as listed); case-variant census = data.count for listed variants
in A and UTF16LE. Neighbour window = raw bytes [o-96, o+len+96), A-runs>=4 inside.
Classify run: hPilInterface -> Venus-PIL-interface; VedPilUnload/IOCTL_PIL_UNLOAD
-> Venus-PIL-unload; else (VedPilLoad*/IOCTL_PIL_TZ_*) -> Venus-PIL-load.
Config/registry noise = selected run whose +-96B window has no 'Ved' substring
(expect 0; note 'Calling IOCTL_PIL_TZ_LOAD_IMAGE' @0x2ad498 has no Ved in its own
text, Ved is in its +-96B neighbours - still Ved-subsystem context).
Stdlib only. Scratch tmp/phase-gpulane151/ self-cleaned in finally (all modes).
Seed: --seed flips sha prefix in tmp copy of this script -> FAIL rc1 (expected).
NO audit doc. No device/flash/network/QEMU/git."""
import hashlib, pathlib, random, re, shutil, sys, time
from collections import Counter
ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-gpulane151"
SYS = ROOT / "vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys"
SYS_SHA = "02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c"
FUZZ_SEED = 0x6151
NEEDLES = ["VedPil","PIL_TZ","IOCTL_PIL","hPil"]
EXP_SUBSTR_A = {"VedPil":14,"PIL_TZ":5,"IOCTL_PIL":7,"hPil":12}
EXP_VARIANTS_ZERO = ["VEDPIL","vedpil","VedPIL","vedPil","pil_tz","ioctl_pil","hpil","HPIL","hPIL","HpIl"]
EXP_VEDPIL25 = [
 (0x12c460,"FATAL:UnregisterInterfaceCb hPilInterface failed in VedStopEngine"),
 (0x12c4a8,"FATAL:UnregisterInterfaceCb hPilInterface failed in VedStopEngine 0x%.8x 0x%.8x "),
 (0x130d98,"FATAL:RegisterInterfaceCb failed for hPilInterface in VedInitHibernation"),
 (0x130de8,"FATAL:RegisterInterfaceCb failed for hPilInterface in VedInitHibernation 0x%.8x 0x%.8x "),
 (0x130e48,"FATAL:ActivateInterfaceCb failed for hPilInterface in VedInitHibernation"),
 (0x130e98,"FATAL:ActivateInterfaceCb failed for hPilInterface in VedInitHibernation 0x%.8x 0x%.8x "),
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
EXP_NEIGH_COUNTS = [4,5,5,5,3,5,5,5,5,5,6,6,5,5,6,5,5,5,6,5,5,5,5,5,5]
EXP_SUBTOKENS = {
 "VedPilLoad": [0x2ad1ce,0x2ad1fe,0x2ad590,0x2ad5c8],
 "VedPilLoadAndReset": [0x2ad1e3,0x2ad213,0x2ad26a,0x2ad2b2,0x2adeee,0x2adf26],
 "VedPilUnload": [0x2ad60f,0x2ad647,0x2ae70e,0x2ae73e],
 "hPilInterface": [0x12c47c,0x12c4c4,0x130dbd,0x130e0d,0x130e6d,0x130ebd,0x2a704d,0x2a7095,0x2a70ed,0x2a7135,0x2aedb1,0x2aedf1],
 "IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET": [0x2ad23e,0x2ad286],
 "IOCTL_PIL_TZ_LOAD_IMAGE": [0x2ad4a0,0x2ad56e,0x2ad5a6],
 "IOCTL_PIL_UNLOAD_IMAGE": [0x2ad5ee,0x2ad626]}
EXP_NEXT = [
 (0x135688,95,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_VUI_TIMING_INFO"),
 (0x1356e8,110,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_VUI_TIMING_INFO 0x%.8x 0x%.8x "),
 (0x135758,95,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_DEBLOCK_CONTROL"),
 (0x1357b8,110,"FATAL:HFI_CMD_SESSION_SET_PROPERTY H264 failed for HFI_PROPERTY_PARAM_VENC_H264_DEBLOCK_CONTROL 0x%.8x 0x%.8x ")]
EXP_NEXT_GAPS = [6,1,2,1]
FUZZ_TOKENS = ["qcvss7150","qcdxkmsuc7150","qcvss","GmuPwr","GmuPwrRequestPowerOn","GMU",
 "gmu","Gmu","PIL","Pil","LoadAndReset","SecureUcodeLoad",".mbn",".fw"] + NEEDLES
EXP_DXKM_CENSUS = {"qcvss7150":(0,0),"qcdxkmsuc7150":(0,0),"qcvss":(0,13),"GmuPwr":(10,0),
 "GmuPwrRequestPowerOn":(2,0),"GMU":(0,0),"gmu":(0,0),"Gmu":(20,0),"PIL":(9,0),
 "Pil":(26,0),"LoadAndReset":(6,0),"SecureUcodeLoad":(1,0),".mbn":(1,18),".fw":(0,0),
 "VedPil":(14,0),"PIL_TZ":(5,0),"IOCTL_PIL":(7,0),"hPil":(12,0)}
FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond: FAILURES.append(label)
    return cond
def scan_a(data, minlen=8):
    return [(m.start(), m.end()-m.start(), m.group().decode("latin1"))
            for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data)]
def vedpil_runs(data):
    return [(m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", data)
            if any(n in m.group().decode("latin1") for n in NEEDLES)]
def dxkm_census(data):
    return {t: (data.count(t.encode()), data.count(t.encode("utf-16le"))) for t in FUZZ_TOKENS}
def subclass(t):
    if "hPilInterface" in t: return "Venus-PIL-interface"
    if "UNLOAD" in t or "VedPilUnload" in t: return "Venus-PIL-unload"
    return "Venus-PIL-load"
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
    print(f"FUZZCASE {idx:02d} {kind} {detail} runs={len(runs)} VedPilBytes={cen['VedPil'][0]} dt={dt:.3f}s {'OK' if not viol else 'VIOLATION '+';'.join(viol)}")
    return {"kind": kind, "viol": 1 if viol else 0, "exc": 0, "dt": dt, "runs": len(runs)}
def main():
    seed = "--seed" in sys.argv
    SCRATCH.mkdir(parents=True, exist_ok=True)
    try:
        if seed:
            flipped = SCRATCH / "test-gpulane151-seedbad.py"
            flipped.write_text(pathlib.Path(__file__).read_text(errors="ignore").replace(SYS_SHA[:8], "00000000"))
            miss = [t for t in (SYS_SHA, "EXP_VEDPIL25", "EXP_SUBTOKENS") if t not in flipped.read_text(errors="ignore")]
            print(f"SEED FLIP {SYS_SHA[:8]}->00000000 in tmp copy of harness: missing={miss}")
            print("SEED-ONLY RESULT: " + ("FAIL (expected, flip detected)" if SYS_SHA in miss else "PASS (UNEXPECTED, flip missed)"))
            return 1 if SYS_SHA in miss else 0
        data = SYS.read_bytes() if SYS.is_file() else b""
        sha = hashlib.sha256(data).hexdigest() if data else ""
        check(len(data) == 2875504 and sha == SYS_SHA, f"DXKM 2875504 sha={sha} MATCH {'YES' if sha==SYS_SHA else 'NO'}")
        # Task1a: substring byte census A+U incl case variants
        for t in NEEDLES:
            print(f"SUBSTR {t!r} A={data.count(t.encode())} U={data.count(t.encode('utf-16le'))} expA={EXP_SUBSTR_A[t]}")
        zvars = {t: (data.count(t.encode()), data.count(t.encode("utf-16le"))) for t in EXP_VARIANTS_ZERO}
        print(f"SUBSTR case-variants-zero {zvars}")
        check(all(data.count(t.encode()) == EXP_SUBSTR_A[t] and data.count(t.encode("utf-16le")) == 0 for t in NEEDLES)
              and all(v == (0,0) for v in zvars.values()),
              "SUBSTR A+U exact (VedPil14 PIL_TZ5 IOCTL_PIL7 hPil12; variants/U x0)")
        # Task1b: distinct run texts, counts, offsets, +-96B neighbours (first=only occurrence each)
        sel = vedpil_runs(data)
        cnt = Counter(t for _, t in sel)
        print(f"VEDPIL-RUNS count={len(sel)} distinct={len(cnt)} counts-per-text={sorted(set(cnt.values()))}")
        got_counts = []; noise = []; win_ved = {}
        for (o, t) in sel:
            lo = max(0, o-96); hi = o+len(t)+96; win = data[lo:hi]
            neigh = [(lo+m.start(), m.group().decode("latin1")) for m in re.finditer(rb"[\x20-\x7e]{4,}", win)]
            got_counts.append(len(neigh))
            flags = {k: (k.encode() in win) for k in ["Ved","Gmu","GMU","GPU","modem","Modem",".mbn","PILRegistration","PILActivation"]}
            win_ved[o] = flags["Ved"]
            if not flags["Ved"]: noise.append((hex(o), t))
            print(f"VEDPILTOK @{o:#x} count={cnt[t]} class={subclass(t)} vedInText={'Ved' in t} flags={flags} neigh96={[(hex(x),s[:52]) for x,s in neigh]}")
            print(f"  TEXT {t!r}")
        classes = Counter(subclass(t) for _, t in sel)
        print(f"VEDPIL classes={dict(classes)} config/registry-noise(no-Ved-in-+-96B-window)={noise}")
        check(sel == EXP_VEDPIL25 and len(cnt) == 25 and all(v == 1 for v in cnt.values()),
              "VEDPIL distinct run texts exact 25, each count1 (bare/pct pairs are distinct texts)")
        check(got_counts == EXP_NEIGH_COUNTS, f"VEDPIL +-96B neighbour counts exact {got_counts}")
        check(classes == Counter({"Venus-PIL-interface":12, "Venus-PIL-load":9, "Venus-PIL-unload":4}) and noise == [],
              "VEDPIL classification exact LOAD9 UNLOAD4 IFACE12, cfg/registry noise 0 (Ved in every +-96B window)")
        # Task1c/2: extracted subtokens absolute offsets + IOCTL variants
        sub_got = {}
        for (o, t) in sel:
            for pat in (r"VedPil[A-Za-z]*", r"hPil[A-Za-z]*", r"IOCTL_PIL[A-Z_]*"):
                for m in re.finditer(pat, t):
                    sub_got.setdefault(m.group(), []).append(o + m.start())
        for name in sorted(sub_got):
            print(f"SUBTOK {name!r} count={len(sub_got[name])} offsets={[hex(x) for x in sub_got[name]]}")
        check(sub_got == EXP_SUBTOKENS, "SUBTOKENS exact (VedPilLoad4 LoadAndReset6 Unload4 hPilInterface12 IOCTL 2+3+2)")
        ioctl_runs = [(o,t) for (o,t) in sel if "IOCTL_PIL" in t]
        nonvenus = [(hex(o), t) for (o,t) in ioctl_runs if any(k in t for k in ["Gmu","GMU","GPU","modem","Modem","Mdm","QMI"])]
        print(f"IOCTL-RUNS n={len(ioctl_runs)} variants={sorted({m.group() for _,t in ioctl_runs for m in re.finditer(r'IOCTL_PIL[A-Z_]*', t)})} nonvenus-in-text={nonvenus}")
        n_vedpil_text = sum(1 for _, t in ioctl_runs if "VedPil" in t)
        print("IOCTL VERDICT plainly: IOCTL_PIL variants = IOCTL_PIL_TZ_LOAD_IMAGE, IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET, "
              "IOCTL_PIL_UNLOAD_IMAGE only (7 byte occurrences in 7 runs; 6 contain VedPil in same text, "
              "'Calling IOCTL_PIL_TZ_LOAD_IMAGE' has Ved only in +-96B neighbours). "
              "No IOCTL_PIL referencing GPU/GMU/modem subsystem: NOT-EVIDENCED/absent.")
        check(len(ioctl_runs) == 7 and n_vedpil_text == 6 and all(win_ved[o] for o, _ in ioctl_runs) and nonvenus == [],
              "IOCTL_PIL exact 3 variants/7 occ, Ved-context all (6 same-text VedPil + Calling-window-Ved), non-Venus absent")
        # Task3: frontier from @0x135618
        aruns = scan_a(data)
        idx = [i for i, (o, _, _) in enumerate(aruns) if o == 0x135618]
        anchor = aruns[idx[0]] if idx else None
        nxt = aruns[idx[0]+1:idx[0]+5] if idx else []
        gaps = []; prev_end = anchor[0] + anchor[1] if anchor else 0
        for (o, L, s) in nxt:
            gaps.append(o - prev_end); prev_end = o + L
            print(f"WALK @{o:#x} len={L} gapPrev={gaps[-1]} text={s!r}")
        print(f"WALK anchor @0x135618 len={anchor[1] if anchor else -1} next-gaps={gaps} (bare/pct pairs VUI_TIMING_INFO, DEBLOCK_CONTROL)")
        check(anchor is not None and anchor[1] == 106 and nxt == EXP_NEXT and gaps == EXP_NEXT_GAPS,
              "WALK from @135618 next4 exact bare/pct pairs gaps 6,1,2,1")
        # Task4: fuzz Random(0x6151)
        src_cen = dxkm_census(data); src_sel = vedpil_runs(data)
        check(src_cen == EXP_DXKM_CENSUS and src_sel == EXP_VEDPIL25, "BASELINE source census+vedpil25 exact pre-fuzz")
        fwall0 = time.monotonic()
        base_path = SCRATCH / "fz-baseline.bin"; base_path.write_bytes(data)
        bdata = base_path.read_bytes()
        bsha = hashlib.sha256(bdata).hexdigest(); bcen = dxkm_census(bdata); bsel = vedpil_runs(bdata)
        print(f"FUZZ-BASELINE sha={bsha} census-verbatim={bcen == src_cen} vedpil25-verbatim={bsel == src_sel}")
        check(bsha == SYS_SHA and bcen == src_cen == EXP_DXKM_CENSUS and bsel == EXP_VEDPIL25,
              "FUZZ-BASELINE sha+token-counts verbatim")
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
        print(f"FUZZ-BREAKDOWN seed=0x6151({FUZZ_SEED}) mutated={len(mut)} total={len(results)} violations={tot_viol} exceptions={tot_exc} hangs=0 max-case-dt={maxdt:.3f}s fuzz-wall={fwall:.3f}s")
        check(len(mut) == 12 and tot_viol == 0 and tot_exc == 0, "FUZZ mutated12 violations0 exceptions0")
        check(maxdt <= 2.0 and fwall <= 45.0, f"FUZZ per-case<=2s wall<=45s (got maxdt={maxdt:.3f} wall={fwall:.3f})")
        if FAILURES:
            print(f"HARNESS_FAIL ({len(FAILURES)} failures)"); return 1
        print("HARNESS_PASS"); return 0
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
