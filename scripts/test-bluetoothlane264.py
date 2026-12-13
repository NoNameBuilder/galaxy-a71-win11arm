#!/usr/bin/env python3
"""BLUETOOTHLANE264 harness: .cat SignedData signerInfo census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane264-live.log); harness re-parses .cat live.
Seed: --seed flips signer count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane264/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane264"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, CAT = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA, CAT_SIZE = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c", 19558
VERDICT = "BLUETOOTHLANE264-CATSIGNER1-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
SHA256_OID, RSA_OID = '2.16.840.1.101.3.4.2.1', '1.2.840.113549.1.1.1'
ATTRS4 = ['1.3.6.1.4.1.311.2.1.12', '1.2.840.113549.1.9.3', '1.3.6.1.4.1.311.2.1.11', '1.2.840.113549.1.9.4']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def _rlen(buf, i):
    b = buf[i]
    if b < 0x80: return b, 1
    n = b & 0x7f; return int.from_bytes(buf[i+1:i+1+n], "big"), 1+n
def children(buf, start, end):
    i = start; out = []
    while i < end:
        t0 = i; tag = buf[i]; i += 1
        if tag & 0x1f == 0x1f:
            while buf[i] & 0x80: i += 1
            i += 1
        ln, lnb = _rlen(buf, i); i += lnb
        out.append((tag, t0, i, ln, i+ln)); i += ln
    return out
def oid_str(buf, s, e):
    bs = buf[s:e]; parts = [bs[0]//40, bs[0]%40]; v = 0
    for by in bs[1:]:
        v = (v << 7) | (by & 0x7f)
        if not by & 0x80: parts.append(v); v = 0
    return ".".join(map(str, parts))
def signed_data(cat):
    top = children(cat, 0, len(cat))[0]
    expl = children(cat, top[2], top[4])[1]
    sd = children(cat, expl[2], expl[4])[0]
    return children(cat, sd[2], sd[4])
def alg_oid(buf, seq):
    ch = children(buf, seq[2], seq[4])
    return oid_str(buf, ch[0][2], ch[0][4])

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cat = CAT.read_bytes(); assert len(cat) == CAT_SIZE and sha(CAT) == CAT_SHA
    sdch = signed_data(cat)
    assert [(hex(c[0]), c[3]) for c in sdch] == [('0x2', 1), ('0x31', 15), ('0x30', 11880), ('0xa0', 1173), ('0x31', 6450)]
    exp_signers = 2 if flip_first else 1
    sis = children(cat, sdch[4][2], sdch[4][4])
    assert len(sis) == exp_signers, f"signers {exp_signers} (baseline 1; seed flips)"
    da = children(cat, sdch[1][2], sdch[1][4])
    assert len(da) == 1 and alg_oid(cat, da[0]) == SHA256_OID
    certs = children(cat, sdch[3][2], sdch[3][4])
    assert len(certs) == 1 and certs[0][3] == 1169
    print(f"TASK2 SignedData children verbatim [(INT,1),(SETdigestAlgs,15),(SEQencapContent,11880),([0]certs,1173),(SETsignerInfos,6450)]; digestAlgs x1 OID {SHA256_OID} (SHA-256) NULL-params; certs[0] x1 len1169")
    sc = children(cat, sis[0][2], sis[0][4])
    assert [(hex(x[0]), x[3]) for x in sc] == [('0x2', 1), ('0x30', 71), ('0x30', 13), ('0xa0', 123), ('0x30', 13), ('0x4', 256), ('0xa1', 5951)]
    assert alg_oid(cat, sc[2]) == SHA256_OID and alg_oid(cat, sc[4]) == RSA_OID
    attrs = [oid_str(cat, children(cat, a[2], a[4])[0][2], children(cat, a[2], a[4])[0][4])
             for a in children(cat, sc[3][2], sc[3][4])]
    assert attrs == ATTRS4, attrs
    ua = children(cat, sc[6][2], sc[6][4])
    assert len(ua) == 1 and ua[0][0] == 0x30
    print(f"TASK2b signerInfo x1 verbatim children [(INTver,1),(SEQsid,71),(SEQdigestAlg,13)=SHA256,(a0signedAttrs,123),(SEQsigAlg,13)={RSA_OID} rsaEncryption,(OCTsig,256),(a1unsignedAttrs,5951)]")
    print(f"TASK3 signedAttrs OIDs x4 verbatim {ATTRS4} (311.2.1.12 nested-sig, 1.9.3 contentType, 311.2.1.11 SpcOpus, 1.9.4 messageDigest); unsignedAttrs [1] x1 SEQ (countersig/timestamp, 5951B)")
    print("TASK4 FUZZ rng=random.Random(0xB264) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB264); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    for i in range(6):
        m = bytearray(cat)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = children(raw, signed_data(raw)[4][2], signed_data(raw)[4][4])
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/signer1 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: signer count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
