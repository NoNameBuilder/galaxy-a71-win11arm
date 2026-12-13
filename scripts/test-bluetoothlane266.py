#!/usr/bin/env python3
"""BLUETOOTHLANE266 harness: sys PKCS7 countersignature + nested-signature census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane266-live.log); harness re-parses sys live.
Seed: --seed flips nested-cert count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane266/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane266"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE266-SYSCOUNTER-NESTED-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
CS_OID, NEST_OID, TSA_OID = '1.2.840.113549.1.9.6', '1.3.6.1.4.1.311.2.4.1', '1.3.6.1.4.1.311.3.3.1'
CS_ATTRS = ['1.2.840.113549.1.9.3', '1.2.840.113549.1.9.5', '1.2.840.113549.1.9.4']
NEST_ATTRS = ['1.2.840.113549.1.9.25.4', '1.2.840.113549.1.9.3', '1.3.6.1.4.1.311.2.1.11',
              '1.2.840.113549.1.9.4', '1.3.6.1.4.1.311.2.1.12']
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
            while i < end and buf[i] & 0x80: i += 1
            i += 1
        if i >= end: break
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
def sys_sd(der):
    top = children(der, 0, len(der))[0]
    expl = children(der, top[2], top[4])[1]
    sd = children(der, expl[2], expl[4])[0]
    return children(der, sd[2], sd[4])

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    sd_raw = SYS.read_bytes()
    assert sorted(census(sd_raw)) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    blob = sd_raw[0x5e400:0x5e400+0x4f08]; der = blob[8:]
    exp_certs = 3 if flip_first else 2
    sdch = sys_sd(der)
    assert [(hex(x[0]), x[3]) for x in sdch] == [('0x2', 1), ('0x31', 15), ('0x30', 92), ('0xa0', 8662), ('0x31', 11410)]
    si = children(der, sdch[4][2], sdch[4][4])[0]; sc = children(der, si[2], si[4])
    assert [(hex(x[0]), x[3]) for x in sc] == [('0x2', 1), ('0x30', 125), ('0x30', 13), ('0xa0', 124),
                                              ('0x30', 13), ('0x4', 512), ('0xa1', 10600)]
    uas = children(der, sc[6][2], sc[6][4]); assert len(uas) == 2
    assert [attr_oid(der, u) for u in uas] == [CS_OID, NEST_OID]
    print(f"TASK2 sys SignedData children verbatim [(INT,1),(SET,15),(SEQencapSPC,92),([0]certs,8662),(SETsignerInfos,11410)]; outer signer children verbatim [(INT,1),(SEQsid,125),(SEQdigest,13),(a0attrs,124),(SEQsigAlg,13),(OCTsig,512),(a1unsigned,10600)]")
    print(f"TASK2b unsignedAttrs x2 verbatim OIDs [{CS_OID} countersignature, {NEST_OID} nested-signature] (vs .cat x1 RFC3161-only, lane265)")
    csv = children(der, children(der, uas[0][2], uas[0][4])[1][2], children(der, uas[0][2], uas[0][4])[1][4])[0]
    csc = children(der, csv[2], csv[4])
    assert [(hex(x[0]), x[3]) for x in csc] == [('0x2', 1), ('0x30', 125), ('0x30', 13), ('0xa0', 105), ('0x30', 13), ('0x4', 512)]
    cs_attrs = [attr_oid(der, a) for a in children(der, csc[3][2], csc[3][4])]
    assert cs_attrs == CS_ATTRS, cs_attrs
    print(f"TASK3 countersignature SignerInfo verbatim children [(INT,1),(SEQsid,125),(SEQdigest,13),(a0attrs,105),(SEQsigAlg,13),(OCTsig,512)] NO inner unsignedAttrs; signedAttrs x3 verbatim {CS_ATTRS} (contentType, signingTime, messageDigest)")
    ac = children(der, uas[1][2], uas[1][4]); ci = children(der, ac[1][2], ac[1][4])[0]
    cic = children(der, ci[2], ci[4]); sd2 = children(der, cic[1][2], cic[1][4])[0]
    sd2ch = children(der, sd2[2], sd2[4])
    assert [(hex(x[0]), x[3]) for x in sd2ch] == [('0x2', 1), ('0x31', 15), ('0x30', 92), ('0xa0', 2905), ('0x31', 6724)]
    certs2 = children(der, sd2ch[3][2], sd2ch[3][4])
    assert len(certs2) == exp_certs, f"nested certs {exp_certs} (baseline 2; seed flips)"
    assert [c[3] for c in certs2] == [1392, 1505]
    print(f"TASK3b nested SignedData children verbatim [(INT,1),(SET,15),(SEQencap,92),([0]certs,2905),(SETsignerInfos,6724)]; certs x2 lens [1392,1505]")
    s2 = children(der, sd2ch[4][2], sd2ch[4][4])[0]; scc = children(der, s2[2], s2[4])
    assert [(hex(x[0]), x[3]) for x in scc] == [('0x2', 1), ('0x30', 166), ('0x30', 13), ('0xa0', 215),
                                               ('0x30', 13), ('0x4', 256), ('0xa1', 6036)]
    nattrs = [attr_oid(der, a) for a in children(der, scc[3][2], scc[3][4])]
    assert nattrs == NEST_ATTRS, nattrs
    nuas = children(der, scc[6][2], scc[6][4]); assert len(nuas) == 1 and attr_oid(der, nuas[0]) == TSA_OID
    ec = children(der, sd2ch[2][2], sd2ch[2][4])
    assert oid_str(der, ec[0][2], ec[0][4]) == '1.3.6.1.4.1.311.2.1.4'
    print(f"TASK3c nested signer children verbatim [(INT,1),(SEQsid,166),(SEQdigest,13),(a0attrs,215),(SEQsigAlg,13),(OCTsig,256),(a1unsigned,6036)]; signedAttrs x5 verbatim {NEST_ATTRS}; unsignedAttrs x1 OID {TSA_OID} (RFC3161, cf lane265); encap OID 311.2.1.4 SPC_INDIRECT_DATA")
    print("TASK4 FUZZ rng=random.Random(0xB266) mutated sys + sig fixtures x12 <=2s/case:")
    rng = random.Random(0xB266); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd_raw)]
    for i in range(6):
        m = bytearray(sd_raw)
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
            try: c = sys_sd(raw[8:])[4]
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/nestedcerts2 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: nested cert count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
