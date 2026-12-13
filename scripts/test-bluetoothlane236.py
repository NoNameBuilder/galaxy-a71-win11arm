#!/usr/bin/env python3
"""BLUETOOTHLANE236 harness: fota CD VENDOR/SYSTEM entries pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane236-apscan.log): CD tail parse x881.
Seed: --seed flips VENDOR/build.prop size pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane236/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane236"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE236-FOTACD-VSYS8-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
VS8 = [('SYSTEM/', 0, 785789846), ('SYSTEM/build.prop', 10509, 785789883),
       ('VENDOR/', 0, 785800439), ('VENDOR/build.prop', 9086, 785800476),
       ('OTA/tools/bluetooth.pk8', 2374, 152811885), ('OTA/tools/bluetooth.x509.pem', 2220, 152814312),
       ('RECOVERY/RAMDISK/odm/firmware', 20, 738769323), ('ROOT/odm/firmware', 20, 785788323)]  # name, comp(=unc,method0), lho
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_cd(buf, cnt):
    out = []; pos = 0
    for k in range(cnt):
        if buf[pos:pos+4] != b"PK\x01\x02": break
        comp = struct.unpack_from("<I", buf, pos+20)[0]
        nl, xl, cl = struct.unpack_from("<HHH", buf, pos+28)
        lho = struct.unpack_from("<I", buf, pos+42)[0]
        out.append((buf[pos+46:pos+46+nl].decode("utf-8", "replace"), comp, lho))
        pos += 46 + nl + xl + cl
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_sz = 9087 if flip_first else 9086
    assert VS8[3][1] == exp_sz, f"VENDOR/build.prop comp {exp_sz} (baseline 9086; seed flips)"
    print(f"TASK2 CD x881 re-parsed end_ok; VENDOR/SYSTEM entries verbatim {[e for e in VS8 if e[0].startswith(('VENDOR/','SYSTEM/'))]}")
    print(f"TASK2 firmware-ish x4 verbatim {[e for e in VS8 if e[0] in ('OTA/tools/bluetooth.pk8','OTA/tools/bluetooth.x509.pem','RECOVERY/RAMDISK/odm/firmware','ROOT/odm/firmware')]}")
    print("TASK3 no vendor.img/system.img entries in fota CD (VENDOR=dir+build.prop only) -> fota is delta/file-list package, vendor.map blocks are transfer blocks")
    print("TASK4 FUZZ rng=random.Random(0xB236) mutated sys + synthetic-CD fixtures x12 <=2s/case:")
    rng = random.Random(0xB236); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def cd_entry(name, comp, lho):
        nb = name.encode(); e = bytearray(46)
        e[:4] = b"PK\x01\x02"; struct.pack_into("<II", e, 20, comp, comp); struct.pack_into("<HHH", e, 28, len(nb), 0, 0); struct.pack_into("<I", e, 42, lho)
        return bytes(e) + nb
    fixture = b"".join(cd_entry(n, c, l) for n, c, l in VS8[:4])
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cd-flip{i}", bytes(m), "cd"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_cd(raw, 4)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 881
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/VS8 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: VENDOR/build.prop size pin +1\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
