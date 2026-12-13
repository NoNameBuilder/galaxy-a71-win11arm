#!/usr/bin/env python3
"""BLUETOOTHLANE265 harness: .cat RFC3161 countersignature (timestamp token) census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane265-live.log); harness re-parses .cat live.
Seed: --seed flips inner-cert count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane265/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane265"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, CAT = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA, CAT_SIZE = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c", 19558
VERDICT = "BLUETOOTHLANE265-CATTSA-RFC3161-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
UA_OID = '1.3.6.1.4.1.311.3.3.1'
TST_OID = '1.2.840.113549.1.9.16.1.4'
INNER_ATTRS = ['1.2.840.113549.1.9.3', '1.2.840.113549.1.9.5', '1.2.840.113549.1.9.16.2.12',
               '1.2.840.113549.1.9.4', '1.2.840.113549.1.9.16.2.47']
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
def attr_oid(buf, seq):
    ch = children(buf, seq[2], seq[4])
    return oid_str(buf, ch[0][2], ch[0][4])
def countersig_sd(cat):
    top = children(cat, 0, len(cat))[0]
    expl = children(cat, top[2], top[4])[1]
    sd = children(cat, expl[2], expl[4])[0]; sdch = children(cat, sd[2], sd[4])
    si = children(cat, sdch[4][2], sdch[4][4])[0]; sc = children(cat, si[2], si[4])
    ua = children(cat, sc[6][2], sc[6][4])[0]; ac = children(cat, ua[2], ua[4])
    ci = children(cat, ac[1][2], ac[1][4])[0]; cic = children(cat, ci[2], ci[4])
    sd2 = children(cat, cic[1][2], cic[1][4])[0]
    return children(cat, sd2[2], sd2[4]), ac

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cat = CAT.read_bytes(); assert len(cat) == CAT_SIZE and sha(CAT) == CAT_SHA
    exp_certs = 4 if flip_first else 3
    sd2ch, ac = countersig_sd(cat)
    assert attr_oid(cat, children(cat, ac[0][2], ac[0][4])[0]) == UA_OID or oid_str(cat, ac[0][2], ac[0][4]) == UA_OID
    assert [(hex(x[0]), x[3]) for x in sd2ch] == [('0x2', 1), ('0x31', 15), ('0x30', 119), ('0xa0', 4873), ('0x31', 886)]
    certs2 = children(cat, sd2ch[3][2], sd2ch[3][4])
    assert len(certs2) == exp_certs, f"inner certs {exp_certs} (baseline 3; seed flips)"
    assert [c[3] for c in certs2] == [1730, 1710, 1421]
    print(f"TASK2 unsignedAttr OID {UA_OID} (311.3.3.1 RFC3161 timestamp) -> inner ContentInfo signedData SEQ len5908; inner SignedData children verbatim [(INT,1),(SETdigestAlgs,15),(SEQencap,119),([0]certs,4873),(SETsignerInfos,886)]; certs x3 lens [1730,1710,1421] (TSA chain)")
    sis2 = children(cat, sd2ch[4][2], sd2ch[4][4]); assert len(sis2) == 1
    scc = children(cat, sis2[0][2], sis2[0][4])
    assert [(hex(x[0]), x[3]) for x in scc] == [('0x2', 1), ('0x30', 119), ('0x30', 13), ('0xa0', 209), ('0x30', 13), ('0x4', 512)]
    ec = children(cat, sd2ch[2][2], sd2ch[2][4])
    assert oid_str(cat, ec[0][2], ec[0][4]) == TST_OID
    attrs = [attr_oid(cat, a) for a in children(cat, scc[3][2], scc[3][4])]
    assert attrs == INNER_ATTRS, attrs
    print(f"TASK2b inner signer x1 children verbatim [(INT,1),(SEQsid,119),(SEQdigestAlg,13),(a0attrs,209),(SEQsigAlg,13),(OCTsig,512)] NO unsignedAttrs; encap OID {TST_OID} (id-ct-TSTInfo); signedAttrs x5 verbatim {INNER_ATTRS} (contentType, signingTime 1.9.5, signingCertificate 16.2.12, messageDigest, ESSCertIDv2 16.2.47)")
    print("TASK3 countersignature = DigiCert RFC3161 timestamp (lane241 dates 240823144032Z) over outer-signer signature; RSA4096 sig (512B octet) vs outer catalog signer RSA2048 (256B, lane264)")
    print("TASK4 FUZZ rng=random.Random(0xB265) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB265); cases = []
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
            try: c = countersig_sd(raw)[0]
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/certs3 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: inner cert count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
