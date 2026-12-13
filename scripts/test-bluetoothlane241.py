#!/usr/bin/env python3
"""BLUETOOTHLANE241 harness: qcbtfmuart7150.cat PKCS7 census pinned + fuzz (stdlib).

Live explore run once outside fuzz (logs/phase-bluetoothlane241-live.log); harness reads
.cat live. Seed: --seed flips cat size pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane241/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane241"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS, CAT = BTDIR / "qcbtfmuart7150.sys", BTDIR / "qcbtfmuart7150.cat"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
CAT_SHA, CAT_SIZE = "36b2d13cfd5847180f065c6213dbb2ac89b297f9443e8a2583aabae5eba4d00c", 19558
VERDICT = "BLUETOOTHLANE241-CAT-PKCS7-19558-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
OID_SIGNEDDATA = bytes.fromhex('06092a864886f70d010702')  # 1.2.840.113549.1.7.2
PINS = ['240823144032Z', '(Windows On Andromeda Production PCA 2023', '230115215020Z',
        'gustave.monce@outlook.com', '%Windows On Andromeda KMCI Codesigning',
        'Windows On Andromeda CA', '20240823144031Z', 'DigiCert, Inc.',
        'DigiCert Trusted G4 RSA4096 SHA256 TimeStamping CA', 'DigiCert Timestamp 2023',
        'DigiCert Trusted Root G4', 'DigiCert Assured ID Root CA', '240823144031Z',
        'http://ocsp.digicert.com']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
STR_RE = re.compile(rb"[\x20-\x7e]{6,}")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def cat_strings(d):
    return [m.group().decode() for m in STR_RE.finditer(d) if any(c.isalpha() for c in m.group().decode())]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    cat = CAT.read_bytes()
    exp_sz = CAT_SIZE + 1 if flip_first else CAT_SIZE
    assert len(cat) == exp_sz and sha(CAT) == CAT_SHA, f"cat size/sha {exp_sz} (baseline {CAT_SIZE}; seed flips)"
    assert cat[:2] == b"\x30\x82" and int.from_bytes(cat[2:4], "big") == CAT_SIZE - 4
    assert cat[4:15] == OID_SIGNEDDATA
    print(f"TASK2 cat len={CAT_SIZE} sha256={CAT_SHA}; DER SEQ len={CAT_SIZE-4} totals file; OID 1.2.840.113549.1.7.2 signedData verbatim")
    strs = cat_strings(cat)
    for p in PINS: assert any(p in s for s in strs), f"cat pin {p!r}"
    print(f"TASK3 cat string pins x{len(PINS)} verbatim incl signer 'Windows On Andromeda KMCI Codesigning', email gustave.monce@outlook.com, dates 240823144032Z/20240823144031Z, DigiCert G4 chain; printable-runs total={len(strs)}")
    for nm in ("qcbtfmuart7150.inf", "qcbtfmuart7150.sys"):
        d = (BTDIR / nm).read_bytes()
        assert cat.find(hashlib.sha256(d).digest()) < 0 and cat.find(hashlib.sha1(d).digest()) < 0, f"{nm} raw digest not plain-embedded"
    print("TASK3b raw sha1/sha256 of inf/sys NOT plain-embedded in cat (catalog member hashes use catalog encoding, not contiguous file digests)")
    print("TASK4 FUZZ rng=random.Random(0xB241) mutated sys + cat fixtures x12 <=2s/case:")
    rng = random.Random(0xB241); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = cat[:4096] + b"Windows On Andromeda KMCI Codesigning DigiCert Trusted Root G4" + cat[4096:8192]
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cat-flip{i}", bytes(m), "cat"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else cat_strings(raw)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 200
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/cat verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: cat size pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
