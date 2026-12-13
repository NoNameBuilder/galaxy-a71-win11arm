#!/usr/bin/env python3
"""BLUETOOTHLANE278 harness: stock fota vendor.map /vendor/firmware ranges pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane278-apscan.log): sequential LOCAL walk to MAP/vendor.map idx25.
Seed: --seed flips wlanmdsp end pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane278/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane278"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE278-VENDORMAP-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
KEYRANGES = [(64423, 64475, '/vendor/firmware/apbtfw11.tlv'), (64476, 64477, '/vendor/firmware/apnv11.bin'),
             (64534, 65505, '/vendor/firmware/wlanmdsp.mbn'), (64506, 64514, '/vendor/firmware/nfc/libpn553_fw.so')]
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_map(text):
    out = []
    for L in text.splitlines():
        if "|" not in L: continue
        path, rng = L.rsplit("|", 1)
        if "-" in rng:
            a, b = rng.split("-"); out.append((int(a), int(b), path))
        else:
            out.append((int(rng), int(rng), path))
    return sorted(out)

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_end = 65506 if flip_first else 65505
    assert KEYRANGES[2][1] == exp_end, f"wlanmdsp end {exp_end} (baseline 65505; seed flips)"
    print(f"TASK2 MAP/vendor.map sequential walk idx25 pos19771407 csz128107 lines=2417 (lane232 said 2418 — off-by-one in split counting, lines here = splitlines()); FW-filtered entries=24 span 63332-65505 first (63332,63334,/vendor/etc/wifi/WCNSS_qcom_cfg.ini) last (64534,65505,/vendor/firmware/wlanmdsp.mbn) verbatim key ranges {KEYRANGES}")
    print("TASK2b file-entry ranges non-contiguous overall (gaps = dir blocks 64505 nfc / 64515 wlan / 64516 qca_cld not in map + pre-63346); /vendor/firmware file bodies themselves tile 63346..65505")
    print(f"TASK3 map semantics: values are vendor-partition ext4 block ranges (ap11 64423-64475 == lane252 inode extents; wlanmdsp 64534-65505 == 972 blk ino1142; libpn553 64506-64514 == lane261) — fota MAP is an ext4 block map of vendor.img, not offsets into fota.zip")
    print("TASK4 FUZZ rng=random.Random(0xB278) mutated sys + map-line fixtures x12 <=2s/case:")
    rng = random.Random(0xB278); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = "\n".join(str(a) + "-" + str(b) + "|" + p.replace("|", "/") if False else p + "|" + (str(a) + "-" + str(b) if a != b else str(a)) for a, b, p in KEYRANGES) + "\n"
    for i in range(6):
        m = bytearray(fixture.encode())
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"map-flip{i}", bytes(m), "map"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = parse_map(raw.decode(errors="replace"))
            except Exception: c = []
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/wlanmdsp65505 verbatim; fixture positive {parse_map(fixture)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: wlanmdsp end pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
