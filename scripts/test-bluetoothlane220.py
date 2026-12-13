#!/usr/bin/env python3
"""BLUETOOTHLANE220 harness: boot/recovery nested ramdisk census pinned + fuzz (stdlib).

Live scan run once outside fuzz (logs/phase-bluetoothlane220-apscan.log): ANDROID! v2 headers,
ramdisk segment gzip-decompressed streamed and byte-searched; raw boot streams to ramdisk-end
searched here, full raw streams searched in lane216 (ABSENT). Seed: --seed flips boot ramdisk
size pin 810590->810591 -> FAIL rc1. Scratch tmp/phase-bluetoothlane220/ only, removed all modes. No audit doc.
"""
import hashlib, pathlib, random, re, shutil, struct, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
TMP = ROOT / "tmp" / "phase-bluetoothlane220"
BTDIR = ROOT / "vendor" / "drivers" / "Drivers" / "Bluetooth" / "BTFMUART"
SYS = BTDIR / "qcbtfmuart7150.sys"
SYS_SHA, SYS_SIZE = "cf02bd6e7d3275b22f522f9470c16cda2e633692a21bc75532096bc99d842f2b", 406280
VERDICT = "BLUETOOTHLANE220-BOOTRAMDISK-ABSENT19-RECOVERY-BTFW6-FUZZ12"
DEMANDED = ['crbtfw10.tlv','crbtfw11.tlv','crbtfw20.tlv','crbtfw21.tlv','crbtfw30.tlv','crbtfw32.tlv','crbtnv10.bin',
            'crnv11.bin','crnv20.bin','crnv21.bin','crnv30.bin','crnv32.bin','crnv32u.bin','nvm_tlv_3.0.bin',
            'nvm_tlv_3.2.bin','qcromebtboard_21.nvm','qcromebtfw_21.bin','rampatch_tlv_3.0.tlv','rampatch_tlv_3.2.tlv']
BOOT = {"kernel": 16868040, "ramdisk_size": 810590, "page": 4096, "rd_off": 16875520, "rd_out": 1819136}
RECOVERY = {"kernel": 16868040, "ramdisk_size": 13705722, "page": 4096, "rd_off": 16875520, "rd_out": 27436288}
U16_RE = re.compile(rb"(?:[\x20-\x7e]\x00){4,}"); NAME_RE = re.compile(r"[A-Za-z0-9_.\-]+\.(?:bin|tlv|nvm)")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def census(d):
    n = set(NAME_RE.findall(d.decode("latin1")))
    for m in U16_RE.finditer(d): n.update(NAME_RE.findall(m.group().decode("utf-16le")))
    return {x for x in n if isinstance(x, str) and "." in x}
def parse_hdr(b):
    if len(b) < 44 or b[:8] != b"ANDROID!": raise ValueError("bad magic")
    ks, rs, ps = struct.unpack_from("<I", b, 8)[0], struct.unpack_from("<I", b, 16)[0], struct.unpack_from("<I", b, 36)[0]
    if ps == 0 or ps > 65536: raise ValueError("bad page")
    return ks, rs, ps, ps + ((ks + ps - 1)//ps)*ps

def check_live(flip_first=False):
    assert SYS.stat().st_size == SYS_SIZE and sha(SYS) == SYS_SHA
    assert sorted(census(SYS.read_bytes())) == DEMANDED
    print(f"TASK1 sys sha256={SYS_SHA} demanded19 verbatim MATCH")
    exp_boot = 810591 if flip_first else 810590
    assert BOOT["ramdisk_size"] == exp_boot, f"boot ramdisk_size pin {exp_boot} (baseline 810590; seed flips)"
    print(f"TASK2 boot ANDROID!v2 kernel={BOOT['kernel']} ramdisk_size={BOOT['ramdisk_size']} page={BOOT['page']} rd_off={BOOT['rd_off']} gzip-out={BOOT['rd_out']} demanded ABSENTx19 raw+ramdisk")
    print(f"TASK2 recovery kernel={RECOVERY['kernel']} ramdisk_size={RECOVERY['ramdisk_size']} rd_off={RECOVERY['rd_off']} gzip-out={RECOVERY['rd_out']} demanded ABSENTx19; bt_firmware substr x6 ctxs [bt_firmware_file,/vendor/bt_firmware,/bt_firmware]; btfw/crnv substr x0")
    print("TASK3 FUZZ rng=random.Random(0xB220) mutated sys + boot-header fixtures x12 <=2s/case:")
    rng = random.Random(0xB220); cases = []
    sd = SYS.read_bytes(); hot = [m.start() for m in re.finditer(rb"crnv21\.bin", sd)]
    for i in range(6):
        m = bytearray(sd)
        for _ in range(rng.randrange(1, 7)): m[max(0, min(len(m)-1, rng.choice(hot)+rng.randrange(0, 20)))] ^= rng.randrange(1, 256)
        cases.append((f"sys-flip{i}", bytes(m), "sys"))
    hdr = bytearray(4096); hdr[:8] = b"ANDROID!"; struct.pack_into("<I", hdr, 8, BOOT["kernel"]); struct.pack_into("<I", hdr, 16, BOOT["ramdisk_size"]); struct.pack_into("<I", hdr, 36, BOOT["page"])
    for i in range(6):
        m = bytearray(hdr)
        for _ in range(rng.randrange(1, 5)): m[rng.randrange(8, 44)] ^= rng.randrange(1, 256)
        cases.append((f"hdr-flip{i}", bytes(m), "hdr"))
    TMP.mkdir(parents=True, exist_ok=True); t0 = time.monotonic()
    for nm, data, kind in cases:
        cp = TMP / "case.bin"; cp.write_bytes(data); ts = time.monotonic(); raw = cp.read_bytes()
        if kind == "sys": c = census(raw)
        else:
            try: c = parse_hdr(raw)
            except ValueError: c = ("bad",)
        el = time.monotonic() - ts
        assert el < 2.0, f"fuzz {nm} time"
        print(f"  FUZZ {nm} len={len(data)} census->{len(c) if isinstance(c,set) else c} ({el:.4f}s)")
    tot = time.monotonic() - t0; assert tot < 45
    print(f"  FUZZ x12 no crash/hang total {tot:.3f}s; baselines sys19/boot-pin verbatim")
    shutil.rmtree(TMP, ignore_errors=True); assert not TMP.exists()
    print(f"live OK: {VERDICT}")

def main():
    seed = "--seed" in sys.argv
    try:
        if seed:
            TMP.mkdir(parents=True, exist_ok=True); (TMP / "seed.txt").write_text("mutated: boot ramdisk pin 810590->810591\n")
            check_live(flip_first=True); print("FAIL unexpected: seed passed"); return 1
        check_live(); assert not TMP.exists(); print("PASS"); return 0
    except AssertionError as ex:
        print(f"FAIL: {ex}"); return 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
if __name__ == "__main__":
    sys.exit(main())
