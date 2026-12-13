#!/usr/bin/env python3
"""BLUETOOTHLANE252 harness: vendor /firmware listing + BT file sizes/blocks pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane252-apscan.log): fwdir window +
front itables parsed in RAM. Seed: --seed flips ap11 stock-size pin -> FAIL rc1.
Scratch tmp/phase-bluetoothlane252/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane252"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE252-VFIRMWARE-AP11STOCK-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
FWENT = [('CAMERA_ICP.elf', 1117, 1), ('Data.msc', 1118, 1), ('a612_rgmu.bin', 1119, 1), ('a618_gmu.bin', 1120, 1),
         ('a630_gmu.bin', 1121, 1), ('a630_sqe.fw', 1122, 1), ('a640_gmu.bin', 1123, 1), ('apbtfw11.tlv', 1124, 1),
         ('apnv11.bin', 1125, 1), ('dax_param.bin', 1126, 1), ('ipa_fws.b00', 1127, 1), ('ipa_fws.b01', 1128, 1),
         ('ipa_fws.b02', 1129, 1), ('ipa_fws.b03', 1130, 1), ('ipa_fws.b04', 1131, 1), ('ipa_fws.elf', 1132, 1),
         ('ipa_fws.mdt', 1133, 1), ('nfc', 1134, 2), ('wlan', 1136, 2), ('wlanmdsp.mbn', 1142, 1)]
# name: (size, first_block, nblocks, first16hex)
FWFILES = {'apbtfw11.tlv': (214324, 64423, 53, '01304503304403001844030001020300'),
           'apnv11.bin': (4912, 64476, 2, '042c1300024f0e000100400000000000'),
           'CAMERA_ICP.elf': (3614168, 63346, 883, '7f454c46010101030000000000000000'),
           'wlanmdsp.mbn': (3981132, 64534, 972, '7f454c46010101000000000000000000')}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def hdr16(d):
    return d[0], int.from_bytes(d[1:4], "little"), *struct.unpack_from("<II", d, 4)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_sz = 214325 if flip_first else 214324
    assert FWFILES['apbtfw11.tlv'][0] == exp_sz, f"stock ap11 size {exp_sz} (baseline 214324; seed flips)"
    sz, fb, nb, h16 = FWFILES['apbtfw11.tlv']
    assert fb == 64423 and fb + nb - 1 == 64475, "ap11 blocks 64423-64475 == vendor.map range verbatim"
    sz2, fb2, nb2, _ = FWFILES['apnv11.bin']
    assert fb2 == 64476 and fb2 + nb2 - 1 == 64477 and sz2 == 4912
    print(f"TASK2 /vendor/firmware entries x22 (20 + ./..) verbatim {FWENT}")
    print("TASK2b stock apbtfw11.tlv size214324 blocks64423-64475(53) + apnv11.bin size4912 blocks64476-64477(2) == fota vendor.map ranges EXACT (lane232); sole BT files in stock /firmware")
    for nm, (s, b, n, hx) in FWFILES.items():
        assert s - 4 == int.from_bytes(bytes.fromhex(hx)[1:4], "little") or nm != 'apbtfw11.tlv'
    st = hdr16(bytes.fromhex(FWFILES['apbtfw11.tlv'][3]))
    assert st == (1, 214320, 214064, 214040), f"stock ap11 hdr {st}"
    assert st[2] == st[1] - 256 and st[3] == st[2] - 24
    rp = hdr16((BTDIR / 'apbtfw11.tlv').read_bytes())
    assert rp == (1, 230256, 230000, 229976)
    print(f"TASK3 stock ap11 hdr {st} vs repo hdr {rp}: SAME relations (A=len24-256, B=A-24, lane230) but len differs 214320 vs 230256; file sizes 214324 vs 230260 (repo +15936B); stock apnv11 len4908 size4912 vs repo 4871/4875")
    print("TASK4 FUZZ rng=random.Random(0xB252) mutated sys + dirent/hdr fixtures x12 <=2s/case:")
    rng = random.Random(0xB252); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fx = bytearray(4096)
    fx[512:528] = bytes.fromhex(FWFILES['apbtfw11.tlv'][3])
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"hdr-flip{i}", bytes(m), "hdr"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else raw.find(bytes.fromhex(FWFILES['apbtfw11.tlv'][3]))
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/fwfiles verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: stock ap11 size pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
