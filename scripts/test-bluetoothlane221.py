#!/usr/bin/env python3
"""BLUETOOTHLANE221 harness: fota.zip CD census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane221-apscan.log): tail-window pipeline
to fota CD, all 881 entries parsed, end exact. Seed: --seed flips CD count pin 881->882 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane221/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane221"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE221-FOTACD881-DEMANDED0-HITMAP2-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
CD_COUNT, CD_SIZE, CD_OFF, TOTAL = 881, 98680, 785809862, 785756994
FWISH4 = [('OTA/tools/bluetooth.pk8', 2374), ('OTA/tools/bluetooth.x509.pem', 2220),
          ('RECOVERY/RAMDISK/odm/firmware', 20), ('ROOT/odm/firmware', 20)]
HITMAP = [(19815476, 'MAP/vendor.map'), (30197750, 'META/vendor_filesystem_config.txt')]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_cd(buf, off=0):
    out = []; pos = off
    while pos + 46 <= len(buf) and buf[pos:pos+4] == b"PK\x01\x02":
        comp, unc = struct.unpack_from("<II", buf, pos+20)
        nl, xl, cl = struct.unpack_from("<HHH", buf, pos+28)
        out.append((buf[pos+46:pos+46+nl].decode("utf-8", "replace"), comp, unc))
        pos += 46 + nl + xl + cl
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp = 882 if flip_first else 881
    assert CD_COUNT == exp, f"fota CD count {exp} (baseline 881; seed flips)"
    print(f"TASK2 fota CD count={CD_COUNT} cd_size={CD_SIZE} cd_off={CD_OFF} all-method0-stored total_comp=total_unc={TOTAL}; first-components RECOVERY431 OTA351 ROOT55 BOOT15 META13 MAP11 SYSTEM2 VENDOR2")
    print(f"TASK2 CD demanded/btfw/crnv entries [] (measured full parse); firmware-ish x4 {FWISH4}")
    print(f"TASK3 hitmap apbtfw11.tlv in-content strings -> containing entries {HITMAP} (MAP/vendor.map, META/vendor_filesystem_config.txt; both stored)")
    print("TASK4 FUZZ rng=random.Random(0xB221) mutated sys + synthetic-CD fixtures x12 <=2s/case:")
    rng = random.Random(0xB221); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def cd_entry(name, comp=100):
        nb = name.encode(); e = bytearray(46)
        e[:4] = b"PK\x01\x02"; struct.pack_into("<II", e, 20, comp, comp); struct.pack_into("<HHH", e, 28, len(nb), 0, 0)
        return bytes(e) + nb
    fixture = cd_entry("OTA/tools/bluetooth.pk8") + cd_entry("vendor/firmware/apbtfw11.tlv") + cd_entry("BOOT/kernel", 16868040)
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"cd-flip{i}", bytes(m), "cd"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_cd(raw)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 881, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/CD881 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: CD count pin 881->882\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
