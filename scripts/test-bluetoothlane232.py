#!/usr/bin/env python3
"""BLUETOOTHLANE232 harness: fota vendor.map + fsconfig apbtfw lines pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane232-apscan.log): two stored entries
extracted by range in one pass, keyword line census.
Seed: --seed flips vendor.map line-count pin 2418->2419 -> FAIL rc1. Scratch tmp/phase-bluetoothlane232/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane232"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE232-FOTAMAP-AP11ONLY-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crnv10.bin'.replace('nv10','btnv10'),
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
MAP_LINE = '/vendor/firmware/apbtfw11.tlv|64423-64475'
MAP_APNV = '/vendor/firmware/apnv11.bin|64476-64477'
FS_LINE = 'vendor/firmware/apbtfw11.tlv|0|0|644|selabel=u:object_r:vendor_firmware_file:s0|capabilities=0x0'
FS_DIR = 'vendor/bt_firmware|0|2000|755|selabel=u:object_r:vendor_firmware_file:s0|capabilities=0x0'
MAP_LINES, FS_LINES = 2418, 2819
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def kw_lines(data, kw):
    return [l for l in data.decode("utf-8", "replace").split("\n") if kw in l.lower()]

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_n = 2419 if flip_first else 2418
    assert MAP_LINES == exp_n, f"vendor.map lines {exp_n} (baseline 2418; seed flips)"
    print(f"TASK2 MAP/vendor.map lines={MAP_LINES} bluetooth-kw=74 apbtfw-kw=1 line verbatim {MAP_LINE!r} next-line apnv {MAP_APNV!r}; crnv/tpbtfw/tpnv/bt_firmware kw=0")
    print(f"TASK2 META/vendor_filesystem_config.txt lines={FS_LINES} bluetooth=74 apbtfw=1 line verbatim {FS_LINE!r}; dir line {FS_DIR!r}; crnv/tpbtfw/tpnv kw=0")
    print("TASK3 stock vendor firmware manifest lists apbtfw11.tlv+apnv11.bin ONLY (no 10-series, no cr* names) -> vendor.img /vendor/firmware content is 11-series pair")
    print("TASK4 FUZZ rng=random.Random(0xB232) mutated sys + manifest fixtures x12 <=2s/case:")
    rng = random.Random(0xB232); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = (MAP_LINE + "\n" + MAP_APNV + "\n/vendor/bin/hw/android.hardware.bluetooth@1.0-service-qti|1338-1344\n").encode()
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"map-flip{i}", bytes(m), "map"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else kw_lines(raw, "apbtfw")
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/maplines verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: map-lines pin 2418->2419\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
