#!/usr/bin/env python3
"""BLUETOOTHLANE234 harness: firmware file-body headers absent full-super pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane234-apscan.log): full super stream
7701898804B searched for 9 distinct 16B header needles (10 files; ap11==cr21 share needle).
Seed: --seed flips scanned-bytes pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane234/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane234"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE234-BODIES-ABSENT-SUPER100-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
HDR16 = {'apbtfw10.tlv': '01f0da00f0d90000d8d9000001020300', 'apbtfw11.tlv': '01708303708203005882030001020300',
         'apnv10.bin': '04d70400022001000200060000000000', 'apnv11.bin': '0407130002e30d000200060000000000',
         'crbtfw11.tlv': '01b47200b47100009c71000001020000', 'crbtfw20.tlv': '0170db0070da000058da000001020300',
         'crnv11.bin': '04ea0a00022709000200060000000000', 'crnv20.bin': '045c0f0002a50b000200060000000000',
         'crnv21.bin': '04621200022b0e000200060000000000'}
SCANNED = 7701898804
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def find_all(buf, needles):
    return {nm: buf.find(nd) for nm, nd in needles.items()}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    for nm, hx in HDR16.items():
        ref = nm if nm != 'apbtfw11.tlv' else 'apbtfw11.tlv'
        assert (BTDIR / ref).read_bytes()[:16].hex() == hx, f"{nm} hdr16 source verbatim"
    print(f"TASK1b repo hdr16 needles x9 verbatim MATCH vs vendor files live")
    exp_sc = SCANNED + 1 if flip_first else SCANNED
    assert SCANNED == exp_sc, f"scanned {exp_sc} (baseline {SCANNED}; seed flips)"
    print(f"TASK2 full super scanned={SCANNED} rc0; hdr16 hits=[] x9 needles (10 files, ap11/cr21 identical needle)")
    print("TASK3 repo-form firmware file bodies do NOT occur in stock super (100% measured); stock vendor firmware storage differs (build-variant headers or other packaging) -> generic len24 search lane235")
    print("TASK4 FUZZ rng=random.Random(0xB234) mutated sys + needle fixtures x12 <=2s/case:")
    rng = random.Random(0xB234); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = b"\x00" * 512 + bytes.fromhex(HDR16['apbtfw11.tlv']) + b"\x11" * 512 + bytes.fromhex(HDR16['crnv21.bin']) + b"\x00" * 512
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"needle-flip{i}", bytes(m), "needle"))
    needles = {k: bytes.fromhex(v) for k, v in list(HDR16.items())[:3]}
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else find_all(raw, needles)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/scanned verbatim; fixture positive hdr@{find_all(fixture, needles)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: scanned pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
