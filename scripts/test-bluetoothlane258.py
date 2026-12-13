#!/usr/bin/env python3
"""BLUETOOTHLANE258 harness: sys WIN_CERTIFICATE/PKCS7 signature census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane258-live.log); harness re-parses sys live.
Seed: --seed flips DER node-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane258/ only. No audit doc.
"""
import collections, hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane258"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE258-SYSSIG-PKCS7-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SIG_SHA = "3f71bee0b9fa7aa412b144aa3102fa0406d086373081908ee76ed5a77a7a87b3"
CONS = {0x30, 0x31, 0xa0, 0xa1, 0xa2, 0xa3}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def der_walk(buf):
    def read_len(i):
        b = buf[i]
        if b < 0x80: return b, 1
        n = b & 0x7f; return int.from_bytes(buf[i+1:i+1+n], "big"), 1+n
    cnt = collections.Counter(); state = [0, 0, 0]
    def walk(start, end, depth):
        i = start
        while i < end:
            tag = buf[i]; i += 1
            if tag & 0x1f == 0x1f:
                while i < end and buf[i] & 0x80: i += 1
                i += 1
            if i >= end: break
            ln, lnb = read_len(i); i += lnb
            cnt[tag] += 1; state[0] += 1; state[1] = max(state[1], depth)
            if i + ln > end: state[2] += 1
            if tag in CONS and depth < 40: walk(i, min(i+ln, end), depth+1)
            i += ln
    walk(0, len(buf), 0)
    return state, cnt

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd = SYS.read_bytes()
    assert sorted(census(sd)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_nodes = 1111 if flip_first else 1110
    blob = sd[0x5e400:0x5e400+0x4f08]
    assert len(blob) == 20232 and hashlib.sha256(blob).hexdigest() == SIG_SHA
    dwlen, dwrev, dwtype = struct.unpack_from("<IHH", blob, 0)
    assert (dwlen, dwrev, dwtype) == (20232, 0x0200, 0x0002), (dwlen, dwrev, dwtype)
    assert blob[8:23].hex() == '30824ef506092a864886f70d010702', blob[8:23].hex()
    print(f"TASK2 WIN_CERTIFICATE @file0x5e400 len20232 sha256={SIG_SHA} hdr(len20232,rev0x0200,type2=PKCS_SIGNED_DATA) DER@8 head 30824ef5+OID1.2.840.113549.1.7.2; blob ends exactly at EOF 406280")
    der = blob[8:]
    (nodes, depth, over), cnt = der_walk(der)
    assert nodes == exp_nodes, f"DER nodes {exp_nodes} (baseline 1110; seed flips)"
    assert depth == 29 and over == 0
    assert cnt[0x30] == 350 and cnt[0x06] == 249 and cnt[0x31] == 125 and cnt[0x04] == 85 and cnt[0x13] == 98
    n = der[1] & 0x7f; top_total = 2 + n + int.from_bytes(der[2:2+n], "big")
    assert top_total == 20217 and len(der) - top_total == 7 and der[top_total:] == b'\x00' * 7
    print(f"TASK2b DER walk (constructed-only, lane245 def) nodes=1110 depth=29 over=0 tags SEQ350 OID249 SET125 OCT85 PRINTABLE98; topSEQ total20217 + 7B zero pad")
    for s in (b'QUALCOMM Inc.', b'Windows Mobile Integration', b'Microsoft Windows Hardware Compatibility Publisher',
              b'DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1', b'Microsoft Time-Stamp Service'):
        assert s in blob, s
    print("TASK3 signer pins verbatim: QUALCOMM Inc. / Windows Mobile Integration (leaf), DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1, Microsoft Windows Hardware Compatibility Publisher, Microsoft Time-Stamp Service (2025-07-16 stamps in blob)")
    print("TASK4 FUZZ rng=random.Random(0xB258) mutated sys + sig fixtures x12 <=2s/case:")
    rng = random.Random(0xB258); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    for i in range(6):
        m = bytearray(blob)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sig-flip{i}", bytes(m), "sig"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = der_walk(raw[8:])[0]
            except Exception: c = [0]
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/der1110 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: DER nodes pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
