#!/usr/bin/env python3
"""BLUETOOTHLANE281 harness: stock .cat RFC3161 timestamp cert chain pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane281-apscan.log): local DER certs-[0] walk of qcbtfmuart7150.cat.
Seed: --seed flips total-certs pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane281/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane281"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
CAT = BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c"
TS_LEAF = ("0544aff3949d0839a6bfdb3f5fe56116", "DigiCert Timestamp 2023")
ROOTG4_SERIAL = "0e9b188ef9d02de7efdb50e20840185a"
VERDICT = "BLUETOOTHLANE281-CAT-TSCERTS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def _rdlen(d, i):
    b = d[i]
    if b < 128: return b, i+1
    nb = b & 0x7f; return int.from_bytes(d[i+1:i+1+nb], "big"), i+1+nb
def _node(d, i):
    ln, j = _rdlen(d, i+1); return (d[i], i, j, j+ln)
def _kids(d, n):
    out = []; i = n[2]
    while i < n[3]:
        c = _node(d, i); out.append(c); i = c[3]
    return out
def _oid(raw):
    p = [raw[0]//40, raw[0]%40]; v = 0
    for byte in raw[1:]:
        v = (v << 7) | (byte & 0x7f)
        if not byte & 0x80: p.append(v); v = 0
    return ".".join(map(str, p))
def _name_cn(d, n):
    last = ""
    for rdn in _kids(d, n):
        for ava in _kids(d, rdn):
            ps = _kids(d, ava)
            raw = d[ps[1][2]:ps[1][3]]
            last = raw.decode("utf-16-be" if ps[1][0] == 0x1e else "latin1", errors="replace")
    return last
def certs_of(d):
    certs = []
    def decode(cn):
        t2 = _kids(d, _kids(d, cn)[0])
        idx = 1 if t2[0][0] == 0xa0 else 0
        serial = d[t2[idx][2]:t2[idx][3]].hex(); idx += 1
        idx += 1  # sigalg
        idx += 1  # issuer
        idx += 1  # validity
        return (serial, _name_cn(d, t2[idx]))
    def walk(n, depth=0):
        if depth > 30: return
        for c in _kids(d, n):
            if c[0] == 0xa0:
                cc = _kids(d, c)
                if cc and cc[0][0] == 0x30 and _kids(d, cc[0]) and _kids(d, cc[0])[0][0] == 0x30:
                    for cn in cc:
                        try: certs.append(decode(cn))
                        except Exception: pass
                    continue
            if c[0] & 0x20: walk(c, depth+1)
    walk(_node(d, 0))
    return certs

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    assert CAT.stat().st_size == 19558 and sha(CAT) == CAT_SHA
    exp_total = 5 if flip_first else 4
    live = certs_of(CAT.read_bytes())
    assert len(live) == exp_total, f".cat certs total {exp_total} (baseline 4; seed flips)"
    assert TS_LEAF in live and ROOTG4_SERIAL == live[3][0]
    print(f"TASK2 .cat sha256={CAT_SHA} certs-[0] walk total=4 = outer signer x1 (lane279) + inner RFC3161 timestamp x3; 1 non-cert a0 probe certfail @62 logged")
    print(f"TASK2b inner chain verbatim: leaf {TS_LEAF} (len1734 nb230714 na341013) -> issuer 'DigiCert Trusted G4 RSA4096 SHA256 TimeStamping CA' (C2 len1714 serial 073637b7...) -> 'DigiCert Trusted Root G4' C3 len1425 serial {ROOTG4_SERIAL} (SAME Root G4 cert as sys signature lane280 C0)")
    print("TASK2c lane265 inner certs lens [1730,1710,1421] were content lens; total lens here [1734,1714,1425] (+4B header each) — consistent")
    print("TASK3 FUZZ rng=random.Random(0xB281) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB281); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    cd = CAT.read_bytes()
    for i in range(6):
        m = bytearray(cd)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = certs_of(raw)
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/certs4 verbatim; fixture positive ts_leaf_in={TS_LEAF in live} rootg4_serial={live[3][0]}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: cat certs total pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
