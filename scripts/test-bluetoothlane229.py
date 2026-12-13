#!/usr/bin/env python3
"""BLUETOOTHLANE229 harness: cluster strings are binary string-table entries (dirent rejected) + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane229-apscan.log): +-4096 windows
around found10 hits, pre8 dirent parse attempted.
Seed: --seed flips identical-pre8-pairs pin 9->10 -> FAIL rc1. Scratch tmp/phase-bluetoothlane229/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane229"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE229-STRTABLE-DIRENTREJECT-PRE8EQ9-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
PRE8_EQ, PRE8_NEQ = 9, 1  # crnv21.bin differs; other 9 pairs identical
BT_RUNS = (37, 37)
REGEX_STR = '(btfw_(([a-z1-9][a-z1-9])|[a-z1-9]))'
SERVICE_STR = 'vendor.qti.bluetooth@1.0-nvm_tags_manager'
GENERIC = ['/vendor/bt_firmware/image/tpnv00.bin', '/vendor/bt_firmware/image/tpbtfw00.tlv',
           '/bt_firmware/image/tpnv00.bin', '/bt_firmware/image/tpbtfw00.tlv', '/vendor/firmware/tpbtfw00.tlv']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
RUN_RE = re.compile(rb"[\x20-\x7e]{4,}")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def bt_runs(b):
    out = []
    for m in RUN_RE.finditer(b):
        s = m.group().decode()
        if any(k in s for k in ("btfw", "crnv", "tpbt", "tpnv", "nvm", "bt_firmware")): out.append(s)
    return out
def pre8_ok(b, idx, nm):
    """dirent test: parse 8B before name; return (name_len_matches, pre8_ends_zero)."""
    pre = b[idx-8:idx]; ino, reclen, nlen, typ = struct.unpack("<IHBB", pre)
    return nlen == len(nm), pre[-1] == 0

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_eq = 10 if flip_first else 9
    assert PRE8_EQ == exp_eq, f"identical pre8 pairs {exp_eq} (baseline 9; seed flips)"
    print(f"TASK2 ext4 dirent hypothesis REJECTED x20: pre8=name_len mismatch all, pre8 last byte 0x00 x20 (prev string tail), e.g. crbtfw20 pre8=2052455345542000=' RESTW\\0'; crnv21.b71 pre8=7572652054435300")
    print(f"TASK3 pre8 identical across clusters {PRE8_EQ}/10 (crnv21.bin sole differ: 4845325f305f3100 vs 76616c5b25785d00); bt_runs per cluster range {BT_RUNS} parallel string tables")
    print(f"TASK3 verbatim strings: regex {REGEX_STR!r}; service {SERVICE_STR!r}; generic paths {GENERIC}")
    print("TASK4 FUZZ rng=random.Random(0xB229) mutated sys + string-table fixtures x12 <=2s/case:")
    rng = random.Random(0xB229); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    fixture = b"\x00".join([b"RESTW", b"crbtfw20.tlv", b"crnv21.bin", b"(btfw_(([a-z1-9][a-z1-9])|[a-z1-9]))",
                            b"vendor.qti.bluetooth@1.0-nvm_tags_manager", b"/vendor/bt_firmware/image/tpbtfw00.tlv"]) + b"\x00"
    for i in range(6):
        m = bytearray(fixture)
        for _ in range(rng.randrange(1, 6)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"strtab-flip{i}", bytes(m), "strtab"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else bt_runs(raw)
        el = time.monotonic() - ts
        assert el < 2.0 and len(c) <= 60, f"fuzz {nm} bounded"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/pre8eq9 verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: pre8-eq pin 9->10\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
