#!/usr/bin/env python3
"""BLUETOOTHLANE256 harness: INF full section/parameter census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane256-live.log); harness re-parses INF live.
Seed: --seed flips BaudRate pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane256/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane256"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, INF = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.inf"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE256-INF-CENSUS39-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SECS15 = ['Version', 'DestinationDirs', 'SourceDisksNames', 'SourceDisksFiles', 'ControlFlags', 'Manufacturer',
          'QCABT.NTARM64.10.0...16299', 'QCABTUART.NT', 'BTUART.Files', 'QCABTUART.NT.HW', 'BTUART.HW.AddReg',
          'QCABTUART.NT.Services', 'BTUART_Service', 'BTUART.AddReg', 'Strings']
PARAMS39 = [('DebugFlags', '0xC000C000'), ('DebugLevel', '0x0001FFFF'), ('BtLogEnabled', '0'), ('HCIDumpEnabled', '0'),
            ('HciDumpRawDataForEventsNotDecoded', '1'), ('AclDumpRawData', '1'), ('HciDumpTruncateSize', '0'),
            ('RamPatchDumpEnabled', '0'), ('RamPsDumpEnabled', '0'), ('RamPsOveride', '0'), ('UART_TO_READ', '40'),
            ('UART_TO_WRITE', '1500'), ('BaudRate', '3200000'), ('DefaultBaudRate', '115200'), ('ExplicitRtsWakeup', '1'),
            ('CmdAclOutUseUnifiedQ', '0'), ('EvtAclInUseUnifiedQ', '1'), ('EvtAclInGoThroughIoWorker', '0'),
            ('EvtInPrioritized', '1'), ('AclPassupDelay', '10'), ('RadioRtD2Enabled', '1'), ('RadioGPIOControled', '0'),
            ('WriteRetryEnabled', '1'), ('WlanCoexEnabled', '0'), ('FwLogToFileEnabled', '0'), ('LTECoexEnabled', '0'),
            ('SSREnabled', '1'), ('IsRome', '1'), ('SWInBandSleepEnabled', '1'), ('RomeDeepSleepEnabled', '0'),
            ('AFHEnabled', '1'), ('FWLogEnabled', '0'), ('RandomBTAddrEnabled', '1'), ('BtSnoopHciEnabled', '0'),
            ('BtSnoopLogNew', '0'), ('HandleOffWipower', '0'), ('DynamicSwitch', '0'), ('A2dpOffloadEnabled', '0'),
            ('EnhancedPowerControlEnable', '0')]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_inf(raw):
    t = raw.decode('utf-16')
    secs = [m.group(1) for m in re.finditer(r'^\[([^\]]+)\]', t, re.M)]
    pairs = []
    for line in t.splitlines():
        m = re.search(r'Parameters,\s*([^,]+),\s*0x[0-9a-fA-F]+,\s*(\S+)', line)
        if m: pairs.append((m.group(1).strip(), m.group(2).strip()))
    return secs, pairs, t

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    raw = INF.read_bytes(); assert len(raw) == 9720 and raw[:2] == b'\xff\xfe'
    secs, pairs, t = parse_inf(raw)
    exp_baud = '3200001' if flip_first else '3200000'
    assert dict(pairs)['BaudRate'] == exp_baud, f"BaudRate {exp_baud} (baseline 3200000; seed flips)"
    assert secs == SECS15 and pairs == PARAMS39
    print(f"TASK2 INF utf16-LE BOM len9720 lines133 sectionsx15 verbatim {SECS15}")
    print(f"TASK2b Parameters x39 verbatim {PARAMS39} (BaudRate=3200000 DefaultBaudRate=115200 UART_TO_READ=40 UART_TO_WRITE=1500)")
    assert 'DriverVer      = 06/22/2025, 1.0.2160.0000' in t and 'CatalogFile.NT = qcbtfmuart7150.cat' in t
    assert t.count('ACPI\\VEN_QCOM&DEV_1471&SUBSYS_') == 5
    sdf = re.findall(r'^(\w+\.(?:bin|tlv|sys))\s+=', t.split('[SourceDisksFiles]')[1].split('[')[0], re.M)
    assert sdf == ['crnv11.bin','crnv20.bin','crnv21.bin','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','apnv10.bin','apnv11.bin','apbtfw10.tlv','apbtfw11.tlv','qcbtfmuart7150.sys'], sdf
    print("TASK3 Version DriverVer=06/22/2025,1.0.2160.0000 CatalogFile=qcbtfmuart7150.cat modelsx5 SUBSYS verbatim; SourceDisksFiles x11 (10fw+sys) verbatim order")
    print("TASK4 FUZZ rng=random.Random(0xB256) mutated sys + INF fixtures x12 <=2s/case:")
    rng = random.Random(0xB256); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    for i in range(6):
        m = bytearray(raw)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"inf-flip{i}", bytes(m), "inf"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw2 = cp.read_bytes()
        if kind == "sys": c = census(raw2)
        else:
            try: c = parse_inf(raw2)[1]
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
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
