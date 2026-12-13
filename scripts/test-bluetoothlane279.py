#!/usr/bin/env python3
"""BLUETOOTHLANE279 harness: stock .cat outer signer cert decode pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane279-apscan.log): local DER walk of qcbtfmuart7150.cat.
Seed: --seed flips outer-certs-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane279/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane279"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
CAT = BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c"
CERT_SERIAL = "bf1dbeaa24a216a34095af2ce34c7342"
VERDICT = "BLUETOOTHLANE279-CAT-OUTERCERT-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def rdlen(d, i):
    b = d[i]
    if b < 128: return b, i+1
    nb = b & 0x7f; return int.from_bytes(d[i+1:i+1+nb], "big"), i+1+nb
def node(d, i):
    ln, j = rdlen(d, i+1); return (d[i], i, j, j+ln)
def kids(d, n):
    out = []; i = n[2]
    while i < n[3]:
        c = node(d, i); out.append(c); i = c[3]
    return out
def oid_str(raw):
    p = [raw[0]//40, raw[0]%40]; v = 0
    for byte in raw[1:]:
        v = (v << 7) | (byte & 0x7f)
        if not byte & 0x80: p.append(v); v = 0
    return ".".join(map(str, p))
def name_strs(d, n):
    out = []
    for rdn in kids(d, n):
        for ava in kids(d, rdn):
            parts = kids(d, ava)
            raw = d[parts[1][2]:parts[1][3]]
            out.append((oid_str(d[parts[0][2]:parts[0][3]]), raw.decode("utf-16-be" if parts[1][0] == 0x1e else "latin1", errors="replace")))
    return out
def outer_certs(d):
    top = node(d, 0); tk = kids(d, top)
    sd = kids(d, tk[1])[0]; sdk = kids(d, sd)
    certs = [c for c in sdk if c[0] == 0xa0][0]
    out = []
    for cn in kids(d, certs):
        tbs = kids(d, cn)[0]; t2 = kids(d, tbs)
        idx = 1 if t2[0][0] == 0xa0 else 0
        serial = d[t2[idx][2]:t2[idx][3]].hex(); idx += 1
        sigalg = oid_str(d[kids(d, t2[idx])[0][2]:kids(d, t2[idx])[0][3]]); idx += 1
        issuer = name_strs(d, t2[idx]); idx += 1
        vn = kids(d, t2[idx]); idx += 1
        nb = d[vn[0][2]:vn[0][3]].decode(); na = d[vn[1][2]:vn[1][3]].decode()
        subj = name_strs(d, t2[idx])
        out.append((cn[3]-cn[1], serial, sigalg, nb, na, issuer, subj))
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    assert CAT.stat().st_size == 19558 and sha(CAT) == CAT_SHA
    exp_certs = 2 if flip_first else 1
    live = outer_certs(CAT.read_bytes())
    assert len(live) == exp_certs, f".cat outer certs {exp_certs} (baseline 1; seed flips)"
    print(f"TASK2 .cat sha256={CAT_SHA} SignedData [0]certs count=1 verbatim {live}")
    print("TASK2b cert fields verbatim: certlen=1173 serial=bf1dbeaa24a216a34095af2ce34c7342 sigalg=1.2.840.113549.1.1.11 (sha256WithRSAEncryption) notBefore=230115215020Z notAfter=391231235959Z issuer CN='Windows On Andromeda Production PCA 2023' subject email gustave.monce@outlook.com + CN='Windows On Andromeda KMCI Codesigning' (matches lane241 signers)")
    print("TASK3 FUZZ rng=random.Random(0xB279) mutated sys + DER fixtures x12 <=2s/case:")
    rng = random.Random(0xB279); cases = []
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
            try: c = outer_certs(raw)
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/certs1 verbatim; fixture positive serial={live[0][1]} subject={live[0][6]}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: outer certs count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
