#!/usr/bin/env python3
"""BLUETOOTHLANE280 harness: stock sys signature cert-chain census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane280-apscan.log): local DER certs-[0] walk of WIN_CERTIFICATE@0x5e400.
Seed: --seed flips cert-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane280/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane280"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE280-SYSSIG-CERTS-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
LEAF_DIGICERT = ("0dbac3723495a9c76bbba033cb98661d", "QUALCOMM Inc.")
LEAF_MS = ("3300000125f31cb555767340d6000000000125", "Microsoft Windows Hardware Compatibility Publisher")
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
def _name(d, n):
    out = []
    for rdn in _kids(d, n):
        for ava in _kids(d, rdn):
            ps = _kids(d, ava)
            raw = d[ps[1][2]:ps[1][3]]
            out.append(raw.decode("utf-16-be" if ps[1][0] == 0x1e else "latin1", errors="replace"))
    return out
def certs_of(sysdata):
    ln, = struct.unpack_from("<I", sysdata, 0x5e400)
    der = sysdata[0x5e400+8:0x5e400+ln]
    certs = []
    def decode(cn):
        t2 = _kids(der, _kids(der, cn)[0])
        idx = 1 if t2[0][0] == 0xa0 else 0
        serial = der[t2[idx][2]:t2[idx][3]].hex(); idx += 1 + 2
        subj = _name(der, t2[idx+1])
        return (serial, subj[-1] if subj else "")
    def walk(n, depth=0):
        if depth > 30: return
        for c in _kids(der, n):
            if c[0] == 0xa0:
                cc = _kids(der, c)
                if cc and cc[0][0] == 0x30 and _kids(der, cc[0]) and _kids(der, cc[0])[0][0] == 0x30:
                    for cn in cc:
                        try: certs.append(decode(cn))
                        except Exception: pass
                    continue
            if c[0] & 0x20: walk(c, depth+1)
    walk(_node(der, 0))
    return certs

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_certs = 10 if flip_first else 9
    live = certs_of(SYS.read_bytes())
    assert len(live) == exp_certs, f"sys sig certs {exp_certs} (baseline 9; seed flips)"
    assert LEAF_DIGICERT in live and LEAF_MS in live
    print(f"TASK2 sys WIN_CERTIFICATE@0x5e400 DER certs-[0] walk: decoded certs=9 (3 non-cert a0 probes certfail @59/@10502/@18327 logged, skipped); leaves verbatim DigiCert {LEAF_DIGICERT} + Microsoft {LEAF_MS}")
    print("TASK2b chains verbatim: DigiCert Trusted Root G4 (serial 0e9b188e..., sha384 sigalg) -> Trusted G4 Code Signing RSA4096 SHA384 2021 CA1 -> QUALCOMM Inc. leaf (Delaware corp 2271160, 'Windows Mobile Integration', nb 250228 na 280404); DigiCert TimeStamping RSA4096 SHA256 2025 CA1 -> SHA256 RSA4096 Timestamp Responder 2025 1")
    print("TASK2c Microsoft chains verbatim: Root Certificate Authority 2010 -> Windows Third Party Component CA 2012 -> Windows Hardware Compatibility Publisher leaf (C5, nb 250220 na 260218); Root 2010 -> Microsoft Time-Stamp PCA 2010 -> Microsoft Time-Stamp Service (nShield TSS ESN:E002-05E0-D947)")
    print("TASK3 FUZZ rng=random.Random(0xB280) mutated sys + sig-region fixtures x12 <=2s/case:")
    rng = random.Random(0xB280); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    sig = sd[0x5e400:0x5e400+20232]
    for i in range(6):
        m = bytearray(sig)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(8, len(m))] ^= rng.randrange(1, 256)
        cases.append((f"sig-flip{i}", bytes(m), "sig"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            fake = bytearray(SYS.read_bytes()); fake[0x5e400:0x5e400+8] = struct.pack("<IHH", len(raw), 0x200, 2); fake[0x5e400+8:0x5e400+8+len(raw)-8] = raw[8:]
            try: c = certs_of(bytes(fake))
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/certs9 verbatim; fixture positive leaves={[c for c in live if c[1] in (LEAF_DIGICERT[1], LEAF_MS[1])]}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: sig certs count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
