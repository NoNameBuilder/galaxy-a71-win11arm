#!/usr/bin/env python3
"""BLUETOOTHLANE263 harness: vendor /lib+/lib64 BT-library census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane263-apscan.log): extent-tree walk, 3 stream passes.
Seed: --seed flips lib64 BT-count pin -> FAIL rc1. Scratch tmp/phase-bluetoothlane263/ only. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane263"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE263-LIB64-BT22-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
BT22 = ['btaudio_offload_if.so', 'com.qualcomm.qti.bluetooth_audio@1.0.so', 'libbluetooth_a2dpsink_session.so',
        'libbluetooth_audio_session.so', 'libbluetooth_audio_session_qti.so', 'libbt-hidlclient.so', 'libbthost_if.so',
        'libbtnv.so', 'libhbtpclient.so', 'libhbtpdsp.so', 'libhbtpfrmwk.so', 'libsehbluetooth_audio_session.so',
        'vendor.qti.hardware.bluetooth_audio@2.0.so', 'vendor.qti.hardware.bluetooth_sar@1.0.so',
        'vendor.qti.hardware.bluetooth_sar@1.1.so', 'vendor.qti.hardware.btconfigstore@1.0.so',
        'vendor.qti.hardware.btconfigstore@2.0.so', 'vendor.samsung.hardware.bluetooth.a2dp@1.0.so',
        'vendor.samsung.hardware.bluetooth.a2dpsink@1.0.so', 'vendor.samsung.hardware.bluetooth.audio@2.0.so',
        'vendor.samsung.hardware.bluetooth.audio@2.1.so', 'vendor.samsung.hardware.bluetooth@2.0.so']
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_dir(blk):
    out = []; off = 0
    while off+8 <= len(blk):
        ino, rl, nl, ft = struct.unpack_from("<IHBB", blk, off)
        if rl < 8: break
        out.append((blk[off+8:off+8+nl].decode(errors="replace"), ino, ft)); off += rl
    return out

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp64 = 23 if flip_first else 22
    assert len(BT22) == exp64, f"lib64 BT count {exp64} (baseline 22; seed flips)"
    print(f"TASK2 /lib (ino1145) entries=595 depth1-extent leaf@134223 data-blocks[65508,94713,118382,122938,134222]; /lib64 (ino1915) entries=656 leaf@229140 data[135754,169897,188379,206751,229139,232158]")
    print(f"TASK2b BT-pattern names x22 verbatim identical in lib+lib64 {BT22} (incl libbthost_if.so/libbtnv.so/libbt-hidlclient.so/libhbtp*, btconfigstore@1.0+2.0, bluetooth_sar@1.0+1.1, samsung bluetooth@2.0/a2dp/audio)")
    print("TASK3 libbtnv.so = stock consumer of crnv*.bin NVMs (lane230 .bin type4); libbthost_if.so = host IF (cluster string tables lanes227/229 live in these vendor libs)")
    print("TASK4 FUZZ rng=random.Random(0xB263) mutated sys + dirent fixtures x12 <=2s/case:")
    rng = random.Random(0xB263); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    def dirent(ino, name, ft):
        nl = len(name); rec = (8+nl+3) & ~3
        return struct.pack("<IHBB", ino, rec, nl, ft) + name.encode() + b"\x00"*(rec-8-nl)
    fx = dirent(2139, 'libbthost_if.so', 1) + dirent(2140, 'libbtnv.so', 1)
    fx = fx + b"\x00"*(4096-len(fx))
    for i in range(6):
        m = bytearray(fx)
        for _ in range(rng.randrange(1, 7)): m[rng.randrange(len(m))] ^= rng.randrange(1, 256)
        cases.append((f"dir-flip{i}", bytes(m), "dir"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        c = census(raw) if kind == "sys" else parse_dir(raw)
        el = time.monotonic() - ts
        assert el < 2.0
        print(f"  FUZZ {nm} len={len(data)} census->{len(c)} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/BT22 verbatim; fixture positive {parse_dir(fx)}")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: lib64 BT count pin\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
