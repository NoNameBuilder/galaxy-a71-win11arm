#!/usr/bin/env python3
"""BLUETOOTHLANE226 harness: sys BT-string universe per encoding pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane226-live.log): ascii runs +
utf16 runs filtered by bt/nvm/firmware patterns. Seed: --seed flips ascii-distinct pin 93->94.
Scratch tmp/phase-bluetoothlane226/ only, removed all modes. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane226"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE226-SYSSTR-A93-U34-NVMTAG-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
ASCII17 = [n for n in DEMANDED if not n.startswith("qcrome")]
PATS = ("btfw", "crnv", "tpbt", "tpnv", "nvm", "rampatch", "bt_firmware", "firmware", "btboard", "cromebt")
NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); A_RE = re.compile(rb"[\x20-\x7e]{4,}")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def enc_sets(d):
    a, u = set(), set()
    for m in A_RE.finditer(d):
        s = m.group().decode()
        if any(p in s.lower() for p in PATS): a.add(s)
    for m in U16_RE.finditer(d):
        s = m.group().decode("utf-16le")
        if any(p in s.lower() for p in PATS): u.add(s)
    return a, u
def names_of(d, enc):
    out = set()
    src = A_RE.finditer(d) if enc == "ascii" else U16_RE.finditer(d)
    for m in src:
        s = m.group().decode() if enc == "ascii" else m.group().decode("utf-16le")
        out.update(NAME_RE.findall(s))
    return sorted(out)
def tags(s):
    return sorted({t for x in s for t in re.findall(r"NVMTAG(\d+)", x)}, key=int)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    a, u = enc_sets(sd)
    an, un = names_of(sd, "ascii"), names_of(sd, "utf16")
    assert un == DEMANDED and an == ASCII17, "utf16 names==demanded19, ascii==19-qcrome2"
    print(f"TASK1 sys sha256={SYS_SHA} utf16-names19==demanded verbatim; ascii-names17 {ASCII17}")
    exp_a = 94 if flip_first else 93
    assert len(a) == exp_a, f"ascii BT-distinct {exp_a} (baseline 93; seed flips)"
    assert len(u) == 34, "utf16 BT-distinct 34"
    print(f"TASK2 BT-adjacent distinct ascii={len(a)} utf16={len(u)} (full lists in live log)")
    at, ut = tags(a), tags(u)
    assert at == ['6', '36', '64', '83'] and ut == ['6', '36', '64', '83', '192', '200'], "NVMTAG sets"
    assert 'QCOM\\BT_NVMTAG36.PROVISION' in u and 'QCOM\\BT_NVMTAG83.PROVISION' in u
    print(f"TASK3 NVMTAG ascii {at} utf16 {ut}; provision paths QCOM\\BT_NVMTAG36.PROVISION + ..83.. in utf16 set")
    fb = "SoC_INIT. Can't find the board id's nvm file, Open the dafault .bin file"
    assert fb in a and 'NVM file path = %ws' in a
    print(f"TASK3 board fallback verbatim ascii: {fb!r} (explains crnv21.bin default vs .bXX board variants lane218/219)")
    print("TASK4 FUZZ rng=random.Random(0xB226) mutated sys fixtures x12 <=2s/case:")
    rng = random.Random(0xB226); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m)))
    fixture = bytearray()
    for s in (b"NVM file path = %ws\x00", b"NVMTAG36\x00", "crnv21.b71".encode("utf-16le") + b"\x00\x00", "NVMTAG200".encode("utf-16le") + b"\x00\x00"):
        fixture += bytes(s) + b"\x00" * 16
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"fixture-flip{i}", bytes(m)))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        a2, u2 = enc_sets(raw); el = time.monotonic() - ts
        assert el < 2.0 and len(a2) <= 200 and len(u2) <= 200
        print(f"  FUZZ {nm} len={len(data)} ascii->{len(a2)} utf16->{len(u2)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines a93/u34/names verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: ascii-distinct pin 93->94\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
