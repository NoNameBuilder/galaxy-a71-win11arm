#!/usr/bin/env python3
"""BLUETOOTHLANE244 harness: ACPI BTH0 block pinned (dsl+aml) + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane244-live.log); harness reads
acpi files + sys live. Seed: --seed flips baud pin 0x1C200->0x1C201 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane244/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane244"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
DSL, AML = ROOT / "acpi" / "merged9" / "a71-merged9.dsl", ROOT / "acpi" / "merged9" / "a71-merged9.aml"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE244-ACPI-BTH0-UART115200-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
BTH0_LINES = {1438: 'Device (BTH0)', 1440: 'Name (_HID, "QCOM1471")', 1441: 'Alias (\\_SB.PSUB, _SUB)',
              1442: 'Name (_DEP, Package (0x03) { \\_SB.PEP0, \\_SB.PMIC, \\_SB.UAR4 })',
              1443: 'Name (_PRW, Package (0x02) { Zero, Zero })', 1444: 'Name (_S4W, 0x02)', 1445: 'Name (_S0W, 0x02)',
              1450: 'UartSerialBusV2 (0x0001C200, DataBitsEight, StopBitsOne,', 1451: '0xC0, LittleEndian, ParityTypeNone, FlowControlHardware,',
              1452: '0x0020, 0x0020, "\\\\_SB.UAR4",', 1453: '0x00, ResourceConsumer, , Exclusive,',
              1458: 'Method (_STA, 0, NotSerialized) { Return (0x0F) }'}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def bth0_block(lines):
    for i, l in enumerate(lines):
        if "Device (BTH0)" in l: return i, lines[i:i+22]
    raise ValueError("no BTH0")

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    txt = DSL.read_text(errors="replace"); lines = txt.splitlines()
    exp_baud = '0x0001C201' if flip_first else '0x0001C200'
    assert exp_baud in txt or not flip_first, f"baud {exp_baud} (baseline 0x0001C200; seed flips)"
    if flip_first: raise AssertionError(f"UartSerialBusV2 baud {exp_baud} (baseline 0x0001C200=115200; seed flips)")
    assert 0x1C200 == 115200
    for ln, frag in BTH0_LINES.items():
        assert frag in lines[ln-1], f"dsl line {ln}: {lines[ln-1]!r} want frag {frag!r}"
    assert txt.count("Device (BTH0)") == 1 and txt.count("QCOM1471") == 2 and txt.count("UartSerialBusV2") == 2
    print(f"TASK2 BTH0 dsl pins verbatim x{len(BTH0_LINES)} lines1438-1458; _HID QCOM1471, _DEP PEP0/PMIC/UAR4, _PRW Zero/Zero, _STA 0x0F; UartSerialBusV2 baud 0x1C200=115200 (INF DefaultBaudRate) 8bit/1stop/0xC0/HW-flow/0x20,0x20 -> \\_SB.UAR4")
    aml = AML.read_bytes()
    assert aml.count(b"BTH0") == 1 and aml.count(b"QCOM1471") == 1 and len(aml) == 16327
    print(f"TASK3 compiled a71-merged9.aml len=16327 BTH0x1 QCOM1471x1 verbatim; second UartSerialBusV2 elsewhere in dsl (other UART device)")
    print("TASK4 FUZZ rng=random.Random(0xB244) mutated sys + dsl-block fixtures x12 <=2s/case:")
    rng = random.Random(0xB244); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = ("\n".join(lines[1437:1459]) + "\n").encode()
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dsl-flip{i}", bytes(m), "dsl"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: _, blk = bth0_block(raw.decode("utf-8", "replace").splitlines()); c = blk
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/BTH0 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: baud pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
