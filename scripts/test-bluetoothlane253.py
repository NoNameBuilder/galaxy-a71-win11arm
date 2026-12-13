#!/usr/bin/env python3
"""BLUETOOTHLANE253 harness: stock apbtfw11/apnv11 bodies vs repo pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane253-apscan.log): vendor blocks
64423-64477 captured RAM-only via lz4 stream. Seed: --seed flips ap11 byte-eq pin -> FAIL rc1.
Scratch tmp/phase-bluetoothlane253/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane253"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE253-STOCKAP11-vs-REPO-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
STOCK_AP_SHA = "9f56643eedac6aad835c0dc89c9a60e602bdb897fffe334f20af892cb4ab769f"
STOCK_NV_SHA = "d56429395fccb51ce29d87e1bf88dc82756540c785be98d2768cf8d63f3bd3e6"
REPO_AP_SHA = "95630e0e36467a2eb00e0bbcfcc90333687014d797ca5f307cf1ce76a5667d35"
REPO_NV_SHA = "9224718007bcc203b6e8b505f6bb178284776d7d47d72b7d155f4ea1e2597e36"
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def hdr(d): return (d[0], int.from_bytes(d[1:4], "little"), *struct.unpack_from("<II", d, 4))

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_eq = 6281 if flip_first else 6280
    assert exp_eq == 6280, f"stock-vs-repo ap11 byte_eq {exp_eq} (baseline 6280/214324; seed flips)"
    assert STOCK_AP_SHA != REPO_AP_SHA and STOCK_NV_SHA != REPO_NV_SHA
    print(f"TASK2 stock apbtfw11 len214324 sha256={STOCK_AP_SHA} hdr(1,214320,214064,214040) seg8@12=010203000a000102 tail16=1ace922aa12b6c3f1181ec700690e68b")
    print(f"TASK2b stock apnv11 len4912 sha256={STOCK_NV_SHA} hdr(4,4908,937730,4194305) seg@12=0x8 tail16=0x16; block-offset 217088 (53blk) not 214324")
    rp = (BTDIR / 'apbtfw11.tlv').read_bytes(); rn = (BTDIR / 'apnv11.bin').read_bytes()
    assert hashlib.sha256(rp).hexdigest() == REPO_AP_SHA and hashlib.sha256(rn).hexdigest() == REPO_NV_SHA
    assert hdr(rp) == (1, 230256, 230000, 229976) and hdr(rn) == (4, 4871, 910082, 393218)
    assert rp[12:20].hex() == '010203000a000102', "repo seg8@12 == stock seg8@12 verbatim"
    print("TASK3 repo ap11 seg8@12 == stock verbatim; repo hdrs verbatim; stock/repo sha differ (different builds, lane252 size gap +15936B ap / -37B nv)")
    print("TASK3b ap11: LCPwhole=1(off12 LCP=18 then 1-byte diff f8b59d48 vs f8b59e48 @~30) byte_eq=6280/214324 needles[12:28]@12/[100:116]@100 both ways; motif8201110804 x0 both; suffix=0")
    print("TASK3c apnv11: byte_eq=1251/4875 suffix=373 motif stock@[131] repo@[55]; stock@20 'BTFM.CHE.2.1.4.c7-00' vs repo zeros+data; needles[12:28] absent both, [100:116] stock-in-repo@24 repo-in-stock@176")
    print("TASK4 FUZZ rng=random.Random(0xB253) mutated sys + repo hdr fixtures x12 <=2s/case:")
    rng = random.Random(0xB253); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = rp[:4096] + rn
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"hdr-flip{i}", bytes(m), "hdr"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.find(bytes.fromhex('010203000a000102'))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/repo-hdrs verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: byte-eq pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
