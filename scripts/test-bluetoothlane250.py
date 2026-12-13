#!/usr/bin/env python3
"""BLUETOOTHLANE250 harness: sys .rdata HCI/btspy string census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane250-live.log); harness parses sys live.
Seed: --seed flips btspy count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane250/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane250"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE250-RDATA-BTSPY10-HCI-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
BTSPY10 = ['[btspy]Host-Coex: Inquiry received: %s', '[btspy]Host-Coex: Connect received: %s',
           '[btspy]Host-Coex: Profile received: %s; Link: %s(%s); Role: %s; Handle: 0x%04x',
           '[btspy]Host-Coex: RoleChange received: %s; Handle 0x%04x',
           '[btspy]Host-Coex: SCO packet info received: %s(%s); Pkt type: %d; Slot interval: %d; Retransmit: %d; Handle: 0x%04x',
           '[btspy]Host-Coex: PID received:', '[btspy]Host-Coex: Receive byte rate received:',
           '[btspy]Host-Coex: ProfileEx received: %s(%s); Handle: 0x%04x', '[btspy]Host-Coex: AMP move received:',
           '[btspy]Host-Coex: Unknown %d received:']
CONTEXT6 = ['UART_WRITE_CONTEXT', 'HCI_WRITE_COMPLETE_WORKITEM_CONTEXT', 'RECV_SW_IN_BAND_PACKET_WORKITEM_CONTEXT',
            'UART_WAIT_MASK_CONTEXT', 'REQUEST_CONTEXT', '-INITFIRMWARE_CONTEXT']
COMPLETE15 = ['HCI_WRITE_COMPLETE_WORKITEM_CONTEXT', 'LMeCONNECTION_COMPLETE', 'LMeRMC_INQUIRY_COMPLETE',
              'LMeRMC_PAGE_COMPLETE', 'LMeRMC_ROLE_SWITCH_COMPLETE', 'LMeROLE_SWITCH_COMPLETE', 'CMeAUTHENTICATION_COMPLETE',
              'CMePAIRING_COMPLETE', 'CMeENCRYPTION_COMPLETE', 'CMeLMS_DISCONNECT_COMPLETE', 'CMeROLE_CHANGE_COMPLETE',
              'CMeLMP_SETUP_COMPLETE', 'CMeVS_TEST_COMPLETE', 'LMP_PROCeLMS_PICONET_SWITCH_COMPLETE',
              'LMP_PROCeLMP_ENCAP_PDU_TX_COMPLETE']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def rdata_runs(d):
    pe = struct.unpack_from("<I", d, 0x3c)[0]; opt = pe + 24; optsz = struct.unpack_from("<H", d, pe+20)[0]
    so = opt + optsz; nsec = struct.unpack_from("<H", d, pe+6)[0]
    for i in range(nsec):
        e = d[so+i*40:so+(i+1)*40]
        if e[:6] == b".rdata":
            vsz, va, rsz, rptr = struct.unpack_from("<IIII", e, 8)
            return [m.group().decode() for m in re.finditer(rb"[\x20-\x7e]{6,}", d[rptr:rptr+rsz])]
    raise ValueError("no .rdata")

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    runs = rdata_runs(sd)
    assert len(runs) == 529, f"rdata runs {len(runs)}"
    exp_bt = 11 if flip_first else 10
    btspy = [s for s in runs if s.startswith('[btspy]')]
    assert len(btspy) == exp_bt, f"btspy count {exp_bt} (baseline 10; seed flips)"
    assert btspy == BTSPY10, "btspy10 verbatim"
    print(f"TASK2 .rdata ascii runs=529; btspy x10 verbatim {BTSPY10}")
    assert [s for s in runs if '_CONTEXT' in s] == CONTEXT6
    assert [s for s in runs if '_COMPLETE' in s] == COMPLETE15
    fmts = [s for s in runs if '%' in s]
    assert len(fmts) == 28 and fmts[0] == 'HCI command 0x%04X received' and fmts[-1] == '[btspy]Host-Coex: Unknown %d received:'
    print(f"TASK3 CONTEXT x6 verbatim {CONTEXT6}; _COMPLETE x15 verbatim (LMe/CMe/LMP_PROC* concatenated-name artifacts incl.); format-runs x28 first/last verbatim")
    print("TASK4 FUZZ rng=random.Random(0xB250) mutated sys x12 <=2s/case:")
    rng = random.Random(0xB250); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m)))
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sysrand{i}", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        try: c = rdata_runs(raw)
        except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 600
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/btspy10 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: btspy count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
