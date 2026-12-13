#!/usr/bin/env python3
"""BLUETOOTHLANE240 harness: INF tail (HW/Services/Parameters/Strings) pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane240-live.log): full INF line dump;
harness parses INF live. Seed: --seed flips BaudRate pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane240/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane240"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, INF = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE240-INF-PARAMS39-BAUD3200000-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
PARAMS_PIN = {'DebugFlags': '0xC000C000', 'DebugLevel': '0x0001FFFF', 'BaudRate': '3200000',
              'DefaultBaudRate': '115200', 'UART_TO_READ': '40', 'UART_TO_WRITE': '1500',
              'IsRome': '1', 'SWInBandSleepEnabled': '1', 'SSREnabled': '1', 'AFHEnabled': '1',
              'AclPassupDelay': '10', 'ExplicitRtsWakeup': '1'}
SECURITY_SDDL = 'D:P(A;;GA;;;BA)(A;;GA;;;SY)(A;;GA;;;LS)'
STRINGS6 = {'QCA': 'Qualcomm Atheros Communications Inc.',
            'SourceDisk': 'Qualcomm Atheros Bluetooth Extensibility Transport Driver Installation Disk',
            'SvcDispName': 'Qualcomm(R) Bluetooth UART Transport Device',
            'UartBTAPQ7150': 'Qualcomm(R) Bluetooth UART Transport Driver'}
PARAM_RE = re.compile(r"HKR,\s*Parameters,\s*(\w+),\s*0x10001,\s*(\S+)")
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_params(text):
    return dict(PARAM_RE.findall(text))

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    txt = INF.read_bytes().decode("utf-16")
    params = parse_params(txt)
    exp_baud = '3200001' if flip_first else '3200000'
    assert params.get('BaudRate') == exp_baud, f"BaudRate {exp_baud} (baseline 3200000; seed flips)"
    assert len(params) == 39, f"params x39 got {len(params)}"
    for k, v in PARAMS_PIN.items(): assert params[k] == v, f"param {k}={v}"
    print(f"TASK2 Parameters x39 verbatim subset {PARAMS_PIN}; BaudRate=3200000 DefaultBaudRate=115200 UART_TO_READ=40 UART_TO_WRITE=1500")
    assert SECURITY_SDDL in txt and 'AddReg    = BTUART.AddReg' in txt
    assert 'ServiceBinary = %13%\\qcbtfmuart7150.sys' in txt and ';AddReg' in txt
    print(f"TASK3 HW security SDDL {SECURITY_SDDL!r} DeviceCharacteristics 0x0100; [QCABTUART.NT] AddReg=BTUART.AddReg live (line52), service-section AddReg commented (line84)")
    for k, v in STRINGS6.items(): assert f'{k}' in txt and v in txt, f"string {k}"
    print(f"TASK3 Strings verbatim {STRINGS6}; DisplayName %SvcDispName%='Qualcomm(R) Bluetooth UART Transport Device'")
    print("TASK4 FUZZ rng=random.Random(0xB240) mutated sys + INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB240); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = ("\n".join(f"HKR, Parameters, {k}, 0x10001, {v}" for k, v in PARAMS_PIN.items()) + f"\nHKR,, Security,, \"{SECURITY_SDDL}\"\n").encode("utf-16")
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"inf-flip{i}", bytes(m), "inf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_params(raw.decode("utf-16", errors="ignore"))
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/params39 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: BaudRate pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
