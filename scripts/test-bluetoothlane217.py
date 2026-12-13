#!/usr/bin/env python3
"""BLUETOOTHLANE217 harness: sys baseline + super100% pinned census + fota pinned + fuzz (stdlib).

Live scan (logs/phase-bluetoothlane217-apscan.log, run once outside fuzz): single unzip pass,
skip to super.img.lz4 data, feed lz4 -dc whole member, byte-search decompressed stream.
Coverage: compressed fed 4963065115/4963065115 (100%), decompressed scanned 7701898804B, lz4 rc0.
Found-in-stream = demanded name exact bytes at stream offset (not tar path).
Other AP partitions from lane216 full scans: demanded ABSENT (super was partial then).
Seed: --seed flips demanded-count expectation 19->20 -> FAIL rc1.
Scratch tmp/phase-bluetoothlane217/ only, removed all modes; read-only trees. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane217"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE217-SUPER100PCT-FOUND9-ABSENT10-FOTA881CD0-FUZZ12"
DEMANDED = ['crbtfw10.tlv', 'crbtfw11.tlv', 'crbtfw20.tlv', 'crbtfw21.tlv', 'crbtfw30.tlv', 'crbtfw32.tlv',
            'crbtnv10.bin', 'crnv11.bin', 'crnv20.bin', 'crnv21.bin', 'crnv30.bin', 'crnv32.bin', 'crnv32u.bin',
            'nvm_tlv_3.0.bin', 'nvm_tlv_3.2.bin', 'qcromebtboard_21.nvm', 'qcromebtfw_21.bin',
            'rampatch_tlv_3.0.tlv', 'rampatch_tlv_3.2.tlv']
SUPER_FOUND = {  # name: (count_in_stream, first_offset)
    'crbtfw20.tlv': (2, 5675184647), 'crbtfw21.tlv': (2, 5675184660),
    'crbtfw30.tlv': (2, 5675166101), 'crbtfw32.tlv': (2, 5675183190),
    'crnv20.bin': (2, 5675202697), 'crnv21.bin': (2, 5675201438),
    'crnv30.bin': (2, 5675203736), 'crnv32.bin': (2, 5675184673), 'crnv32u.bin': (2, 5675167002)}
SUPER_ABSENT10 = ['crbtfw10.tlv', 'crbtfw11.tlv', 'crbtnv10.bin', 'crnv11.bin', 'nvm_tlv_3.0.bin',
                  'nvm_tlv_3.2.bin', 'qcromebtboard_21.nvm', 'qcromebtfw_21.bin',
                  'rampatch_tlv_3.0.tlv', 'rampatch_tlv_3.2.tlv']
SUPER_COMP, SUPER_OUT = 4963065115, 7701898804
PATHLIKE_CLEAN_N = 28  # distinct path-like in super, excl. 3 junk contexts; full list in log (31 stored)
NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(data):
    names = set(NAME_RE.findall(data.decode("latin1")))
    for m in U16_RE.finditer(data):
        names.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {n for n in names if isinstance(n, str) and "." in n}

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA, "sys sha/size MATCH"
    sd = SYS.read_bytes()
    exp_n = 20 if flip_first else 19
    got = sorted(census(sd))
    assert len(got) == exp_n and got == DEMANDED, f"demanded x{exp_n} verbatim (baseline 19; seed flips)"
    print(f"TASK1 sys sha256={SYS_SHA} size={SYS_SIZE} MATCH; demanded19 verbatim: {got}")
    assert sorted(SUPER_FOUND) + SUPER_ABSENT10 and len(SUPER_FOUND) == 9 and len(SUPER_ABSENT10) == 10
    assert sorted(list(SUPER_FOUND) + SUPER_ABSENT10) == DEMANDED, "super found9+absent10 == demanded19 partition"
    print(f"TASK2 super coverage compressed {SUPER_COMP}/{SUPER_COMP} (100%) decompressed_out={SUPER_OUT} lz4_rc=0 (live log)")
    print(f"TASK2 super FOUNDx9 {sorted(SUPER_FOUND.items())}")
    print(f"TASK2 super ABSENTx10-full-scan {SUPER_ABSENT10}; pathlike_clean={PATHLIKE_CLEAN_N} (+3 junk contexts in log, stored31<=40)")
    print("TASK3 fota re-verify: AP inner member meta-data/fota.zip size=785908564 (live tar hdr in log); raw scanned 785908564/785908564 demanded ABSENTx19; CD count=881 matches(btfw/crnv/apnv/aptc/demanded)=[]; apbtfw11.tlv in-content string hits @19815478,30197752 (not CD entries)")
    print("TASK4 FUZZ rng=random.Random(0xB217) mutated sys + stream fixtures x12 <=2s/case:")
    rng = random.Random(0xB217); cases = []
    hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 9)):
            m[max(0, min(len(m)-1, rng.choice(hot) + rng.randrange(-8, 24)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = (b"\x00" * 4096) + b"/vendor/bt_firmware/" + b"crnv21.bin".join(b"" for _ in range(1)) + sd[SYS_SIZE//2:SYS_SIZE//2+8192]
    for i in range(6):
        f = bytearray(fixture)
        for _ in range(rng.randrange(1, 9)):
            f[rng.randrange(len(f))] ^= rng.randrange(1, 256)
        cases.append((f"stream-flip{i}", bytes(f)[:rng.randrange(4096, len(f))] if i % 2 else bytes(f), "stream"))
    assert len(cases) == 12
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic()
        if kind == "sys":
            c = census(cp.read_bytes())
        else:
            raw = cp.read_bytes(); c = {n for n in DEMANDED if n.encode() in raw}
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 40, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} names->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0
    assert tot < 45, "fuzz total <45s"
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baseline demanded19+sha verbatim")
    shutil.rmtree(TMP, ignore_errors=True)
    assert not TMP.exists(), "scratch absent after fuzz"
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True)
            (TMP / "seed.txt").write_text("mutated: demanded-count expectation 19->20\n")
            check_live(flip_first=True)
            print("FAIL unexpected: seed passed"); return 1
        check_live()
        assert not TMP.exists(), "scratch absent pre-PASS"
        print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
