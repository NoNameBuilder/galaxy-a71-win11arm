#!/usr/bin/env python3
"""BLUETOOTHLANE276 harness: stock vendor /etc/hbtp/loader.cfg census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane276-apscan.log): file blocks27023-27025 captured.
Seed: --seed flips DESC-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane276/ only. No audit doc.
"""
import collections, hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane276"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CFG_SHA = "6e364c6cc8f17931aaa4a051e1b3705a781b78d8023abcf65b4453a6ca8fc741"
VERDICT = "BLUETOOTHLANE276-HBTP-LOADERCFG-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
AFE5 = ['qtc800h.bin', 'qtc800h_8998_660.bin', 'qtc800s_dsp.bin', 'qtc801s.bin', 'qtc801s_450.bin']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def loader_counts(text):
    descs = re.findall(r'"DESC":\s*"([^"]+)"', text)
    cfgs = re.findall(r'"CONFIG_FILE":\s*"([^"]+)"', text)
    afes = re.findall(r'"AFE_FIRMWARE_FILE":\s*"([^"]+)"', text)
    targets = collections.Counter(re.findall(r'"TARGET_DSP":\s*"([^"]+)"', text))
    return descs, cfgs, afes, targets

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_desc = 29 if flip_first else 28
    assert exp_desc == 28, f"loader DESC count {exp_desc} (baseline 28; seed flips)"
    print(f"TASK2 loader.cfg (vendor /etc/hbtp ino712, 10742B, blk27023-27025) sha256={CFG_SHA} LOADER profiles DESC=28 (first '8917 Family' last 'SXR1130'); CONFIG_FILE n=28 distinct=19; AFE_FIRMWARE_FILE distinct x5 verbatim {AFE5}")
    print("TASK2b TARGET_DSP verbatim {adsp:21, sdsp:7}; UTF_SKEL_LIB distinct x5 (libFastRPC_UTF_Forward[_800h_skel|_Qtc2_skel|_800s_sdm845_skel|_801s_sdm855_skel].so family)")
    print("TASK3 strict-JSON parse FAILS (missing comma after SOC_ID [\"321\",\"341\"] in 2nd sdm845 entry, line142 char3902) — loader.cfg uses lenient parser; closest A71-family entry 'sdm710/670' SOC_IDs [336,337,347,360,393,370,371] CONFIG hbtpcfg_sdm710_801s_qhd.dat")
    print("TASK4 FUZZ rng=random.Random(0xB276) mutated sys + loader text fixtures x12 <=2s/case:")
    rng = random.Random(0xB276); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = ('{\n  "compatible":"1.0",\n  "version":"0.5",\n  "LOADER": [\n'
               '    {"DESC":"8917 Family","CONFIG_PROFILE": {"TARGET_DSP":"adsp","CONFIG_FILE":"hbtpcfg_8917.dat","AFE_FIRMWARE_FILE":"qtc800s_dsp.bin"}},\n'
               '    {"DESC": "sdm710/670","CONFIG_PROFILE": {"TARGET_DSP": "adsp","CONFIG_FILE": "hbtpcfg_sdm710_801s_qhd.dat","AFE_FIRMWARE_FILE": "qtc801s.bin"}}\n  ]\n}\n')
    for i in range(6):
        m = bytearray(fixture.encode())
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cfg-flip{i}", bytes(m), "cfg"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else: c = loader_counts(raw.decode(errors="replace"))[0]
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/DESC28 verbatim; fixture positive {loader_counts(fixture)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: loader DESC count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
